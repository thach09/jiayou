package com.heyganba.service;

import com.fasterxml.jackson.core.StreamReadFeature;
import com.fasterxml.jackson.databind.JsonNode;
import com.fasterxml.jackson.databind.ObjectMapper;
import com.fasterxml.jackson.databind.json.JsonMapper;
import com.heyganba.common.exception.BadRequestException;
import com.heyganba.common.exception.ResourceNotFoundException;
import com.heyganba.common.security.ContentAccess;
import com.heyganba.model.entity.Vocabulary;
import com.heyganba.model.enums.ReviewStatus;
import com.heyganba.repository.AuditLogRepository;
import com.heyganba.service.evidence.EvidenceVerificationContext.*;
import com.heyganba.service.evidence.VocabularyEvidenceReceipt;
import com.heyganba.service.evidence.VocabularyEvidenceReceipt.*;
import com.heyganba.service.evidence.VocabularyEvidenceReceiptVerifier;
import org.springframework.beans.factory.annotation.Value;
import org.springframework.stereotype.Service;
import org.springframework.web.context.request.RequestAttributes;
import org.springframework.web.context.request.RequestContextHolder;

import java.nio.file.Files;
import java.nio.file.Path;
import java.nio.file.LinkOption;
import java.nio.file.attribute.BasicFileAttributes;
import java.nio.file.attribute.FileTime;
import java.security.KeyFactory;
import java.security.MessageDigest;
import java.security.spec.X509EncodedKeySpec;
import java.time.Instant;
import java.util.*;
import java.util.concurrent.ConcurrentHashMap;

/** Server-owned, offline publication authority. No URL fetch, admin registration or signing.
 * Missing/malformed catalog, revoked evidence or missing reuse rights always deny publication.
 * Catalog and content-addressed objects must be mounted read-only outside release resources.
 * A request observes one catalog snapshot; the next request observes revocations immediately.
 */
@Service
public final class VocabularyPublicationAuthority {
    private static final ObjectMapper JSON = JsonMapper.builder()
            .enable(StreamReadFeature.STRICT_DUPLICATE_DETECTION).build();
    private final AuditLogRepository audit;
    private final String catalogPath;
    private final VocabularyEvidenceReceiptVerifier verifier = new VocabularyEvidenceReceiptVerifier();

    public VocabularyPublicationAuthority(AuditLogRepository audit,
            @Value("${app.vocabulary.publication.catalog:}") String catalogPath) {
        this.audit = audit;
        this.catalogPath = catalogPath;
    }

    private static final long MAX_CATALOG_BYTES = 33_554_432L;

    private record VerifiedObject(long size, FileTime lastModifiedTime, Object fileKey) {}
    private record VerifiedReceipt(Proof proof, Instant validNotBefore, Instant validNotAfter, List<String> objectDigests) {}
    private record CatalogSnapshot(String sha256, Path file, String instance,
                                   Map<KeyIdentity, TrustedKey> keys, Set<String> inactiveIssuers,
                                   Set<ReceiptIdentity> revoked, Policy policy,
                                   JsonNode rights, JsonNode envelopes, Path objects,
                                   Map<String, VerifiedObject> checkedObjects,
                                   Map<String, VerifiedReceipt> verifiedReceipts) {}
    private record Catalog(String instance, Trust trust, Policy policy, JsonNode rights,
                           JsonNode envelopes, Path objects,
                           Map<String, VerifiedObject> checkedObjects,
                           Map<String, VerifiedReceipt> verifiedReceipts) {}
    public record Proof(String verificationId, String contentDigest) {}

    private volatile CatalogSnapshot cachedSnapshot;

    public boolean canRead(Vocabulary vocabulary) {
        return vocabulary != null && (ContentAccess.canSeePendingReview() || (vocabulary.getReviewStatus() == ReviewStatus.APPROVED
                && proof(vocabulary).isPresent()));
    }

    public void requireVisible(Vocabulary vocabulary) {
        if (!canRead(vocabulary)) throw new ResourceNotFoundException("Vocabulary", "id", vocabulary == null ? null : vocabulary.getId());
    }

    public Proof requireEligible(Vocabulary vocabulary) {
        return proof(vocabulary).orElseThrow(() -> new BadRequestException(
                "Chưa có bằng chứng tin cậy và quyền sử dụng phù hợp để xuất bản mục từ."));
    }

    public Optional<Proof> proof(Vocabulary vocabulary) {
        try {
            if (vocabulary == null || vocabulary.getId() == null || vocabulary.getId() <= 0) return Optional.empty();
            Catalog catalog = catalog();
            if (catalog == null) return Optional.empty();
            String identity = catalog.instance() + ":vocabulary:" + vocabulary.getId();
            String envelope = catalog.envelopes().path(identity).textValue();
            if (envelope == null) return Optional.empty();
            var content = new VocabularyContentDigest.Content(vocabulary.getWord(), vocabulary.getTraditional(),
                    vocabulary.getReading(), vocabulary.getMeaning(), vocabulary.getPartOfSpeech(),
                    vocabulary.getSinoVietnamese(), vocabulary.getExampleSentence(),
                    vocabulary.getExampleReading(), vocabulary.getExampleMeaning());
            String digest = VocabularyContentDigest.digest(VocabularyContentDigest.VERSION, content);
            Set<Field> present = EnumSet.noneOf(Field.class);
            String[] fields = {content.word(), content.traditional(), content.reading(), content.meaning(),
                    content.partOfSpeech(), content.hanViet(), content.exampleZh(), content.examplePinyin(), content.exampleVi()};
            for (Field field : Field.values()) if (fields[field.ordinal()] != null && !fields[field.ordinal()].isBlank()) present.add(field);
            long revision = vocabularyRevision(vocabulary.getId());
            String cacheKey = identity + "|" + revision + "|" + digest;
            Instant now = catalog.trust().now();
            VerifiedReceipt cached = catalog.verifiedReceipts().get(cacheKey);
            if (cached != null) {
                if (now.isBefore(cached.validNotBefore()) || !now.isBefore(cached.validNotAfter())) return Optional.empty();
                for (String objectDigest : cached.objectDigests()) {
                    if (!objectExists(catalog, objectDigest)) return Optional.empty();
                }
                return Optional.of(cached.proof());
            }
            var binding = new ExpectedBinding(identity, revision, VocabularyContentDigest.VERSION, digest, present);
            var result = verifier.verify(Base64.getDecoder().decode(envelope), catalog.trust(), binding, catalog.policy());
            if (result.receipt().isEmpty()) return Optional.empty();
            var receipt = result.receipt().get();
            // Until capability-aware projections are released, never expose retained optional drafts.
            if ((!receipt.capabilities().hanViet() && present.contains(Field.HAN_VIET))
                    || (!receipt.capabilities().examples() && present.stream().anyMatch(f -> f.name().startsWith("EXAMPLE_")))) return Optional.empty();
            if (!objectExists(catalog, receipt.evidenceBundleSha256())) return Optional.empty();
            List<String> objectDigests = new ArrayList<>();
            objectDigests.add(receipt.evidenceBundleSha256());
            TrustedKey signingKey = catalog.trust().keys().get(new KeyIdentity(receipt.issuerId(), receipt.keyId()));
            Instant validNotBefore = signingKey != null ? signingKey.notBefore() : now;
            Instant validNotAfter = signingKey != null ? signingKey.notAfter() : now;
            for (SourceEvidence source : receipt.sources()) {
                JsonNode rights = catalog.rights().path(source.sourceId());
                if (!"CLEARED".equals(text(rights, "status")) || text(rights, "decisionRef").isBlank()
                        || text(rights, "licenseId").isBlank()) return Optional.empty();
                Instant rightsNotAfter = Instant.parse(text(rights, "notAfter"));
                if (!rightsNotAfter.isAfter(now)) return Optional.empty();
                if (rightsNotAfter.isBefore(validNotAfter)) validNotAfter = rightsNotAfter;
                Set<String> scopes = strings(rights.path("scopes"));
                var registration = catalog.policy().sources().get(source.sourceId());
                if (registration.kind() == SourceKind.SYLLABUS) {
                    if (!scopes.contains("SYLLABUS_IDS")) return Optional.empty();
                } else {
                    if (!scopes.contains("CORE_FIELDS")) return Optional.empty();
                    boolean optional = receipt.fieldResults().entrySet().stream()
                            .anyMatch(e -> (e.getKey() == Field.HAN_VIET || e.getKey().name().startsWith("EXAMPLE_"))
                                    && e.getValue().result() == Result.VERIFIED && e.getValue().evidenceIds().contains(source.evidenceId()));
                    if (optional && !scopes.contains("OPTIONAL_FIELDS")) return Optional.empty();
                }
                if (!objectExists(catalog, source.snapshotSha256()) || !objectExists(catalog, source.extractionSha256())) return Optional.empty();
                objectDigests.add(source.snapshotSha256());
                objectDigests.add(source.extractionSha256());
            }
            Proof proof = new Proof(receipt.issuerId() + ":" + receipt.verificationId(), digest);
            catalog.verifiedReceipts().put(cacheKey, new VerifiedReceipt(proof, validNotBefore, validNotAfter, List.copyOf(objectDigests)));
            return Optional.of(proof);
        } catch (Exception ignored) {
            // Do not expose parser paths, private evidence, trust configuration or crypto errors.
            return Optional.empty();
        }
    }

    private Catalog catalog() {
        if (catalogPath == null || catalogPath.isBlank()) return null;
        RequestAttributes request = RequestContextHolder.getRequestAttributes();
        String key = getClass().getName() + ":" + catalogPath;
        if (request != null) {
            Object cached = request.getAttribute(key, RequestAttributes.SCOPE_REQUEST);
            if (cached instanceof Catalog snapshot) return snapshot;
            if (Boolean.FALSE.equals(cached)) return null;
        }
        Catalog loaded = loadCatalog();
        if (request != null) request.setAttribute(key, loaded == null ? Boolean.FALSE : loaded, RequestAttributes.SCOPE_REQUEST);
        return loaded;
    }

    private Catalog loadCatalog() {
        try {
            Path file = Path.of(catalogPath).toRealPath();
            if (!Files.isRegularFile(file) || Files.size(file) > MAX_CATALOG_BYTES) {
                this.cachedSnapshot = null;
                return null;
            }
            byte[] bytes = Files.readAllBytes(file);
            String sha256 = HexFormat.of().formatHex(MessageDigest.getInstance("SHA-256").digest(bytes));
            CatalogSnapshot cached = this.cachedSnapshot;
            if (cached != null && cached.sha256().equals(sha256) && cached.file().equals(file)) {
                return new Catalog(cached.instance(),
                        new Trust(cached.keys(), cached.inactiveIssuers(), cached.revoked(), Instant.now()),
                        cached.policy(), cached.rights(), cached.envelopes(), cached.objects(),
                        cached.checkedObjects(), cached.verifiedReceipts());
            }
            JsonNode root = JSON.readTree(bytes);
            if (!"VOCAB_PUBLICATION_CATALOG_V1".equals(text(root, "version"))) return null;
            String instance = text(root, "instanceId");
            if (!instance.matches("[A-Za-z0-9][A-Za-z0-9._-]{0,63}")) return null;
            Map<KeyIdentity, TrustedKey> keys = new HashMap<>();
            for (JsonNode key : array(root, "keys")) {
                var identity = new KeyIdentity(text(key, "issuerId"), text(key, "keyId"));
                var publicKey = KeyFactory.getInstance("Ed25519").generatePublic(new X509EncodedKeySpec(Base64.getDecoder().decode(text(key, "publicKeyX509"))));
                if (!key.path("active").isBoolean()) return null;
                var value = new TrustedKey(publicKey, Instant.parse(text(key, "notBefore")), Instant.parse(text(key, "notAfter")), key.path("active").booleanValue());
                if (keys.put(identity, value) != null) return null;
            }
            Set<ReceiptIdentity> revoked = new HashSet<>();
            for (JsonNode item : array(root, "revokedReceipts")) revoked.add(new ReceiptIdentity(text(item, "issuerId"), text(item, "verificationId")));
            JsonNode policy = root.path("policy");
            Map<String, SourceRegistration> sources = new HashMap<>();
            var iterator = policy.path("sources").fields();
            while (iterator.hasNext()) {
                var entry = iterator.next(); var value = entry.getValue();
                Set<Field> fields = EnumSet.noneOf(Field.class);
                for (String field : strings(value.path("allowedFields"))) fields.add(Field.valueOf(field));
                sources.put(entry.getKey(), new SourceRegistration(text(value, "family"), SourceKind.valueOf(text(value, "kind")), fields, strings(value.path("syllabusVersions"))));
            }
            if (!policy.path("allowHanViet").isBoolean() || !policy.path("allowExamples").isBoolean()
                    || !root.path("rights").isObject() || !root.path("receipts").isObject()) return null;
            Policy parsedPolicy = new Policy(text(policy, "verificationMethod"), text(policy, "policyVersion"), text(policy, "decisionVersion"),
                    Map.copyOf(sources), policy.path("allowHanViet").booleanValue(), policy.path("allowExamples").booleanValue());
            Set<String> inactive = strings(root.path("inactiveIssuers"));
            CatalogSnapshot snapshot = new CatalogSnapshot(
                    sha256, file, instance, Map.copyOf(keys), Set.copyOf(inactive), Set.copyOf(revoked),
                    parsedPolicy, root.path("rights"), root.path("receipts"),
                    file.getParent().resolve("objects"), new ConcurrentHashMap<>(), new ConcurrentHashMap<>());
            this.cachedSnapshot = snapshot;
            return new Catalog(instance, new Trust(snapshot.keys(), snapshot.inactiveIssuers(), snapshot.revoked(), Instant.now()),
                    parsedPolicy, snapshot.rights(), snapshot.envelopes(), snapshot.objects(),
                    snapshot.checkedObjects(), snapshot.verifiedReceipts());
        } catch (Exception ignored) {
            this.cachedSnapshot = null;
            return null;
        }
    }

    @SuppressWarnings("unchecked")
    private long vocabularyRevision(Long vocabId) {
        RequestAttributes request = RequestContextHolder.getRequestAttributes();
        if (request == null) return audit.vocabularyEligibilityRevision(vocabId);
        String key = getClass().getName() + ":revisions";
        Object cached = request.getAttribute(key, RequestAttributes.SCOPE_REQUEST);
        Map<Long, Long> map;
        if (cached instanceof Map<?, ?> existing) {
            map = (Map<Long, Long>) existing;
        } else {
            map = new HashMap<>();
            for (Object[] row : audit.findMaxVocabularyEligibilityRevisions()) {
                if (row != null && row.length >= 2 && row[0] instanceof Number idNum && row[1] instanceof Number revNum) {
                    map.put(idNum.longValue(), revNum.longValue());
                }
            }
            request.setAttribute(key, map, RequestAttributes.SCOPE_REQUEST);
        }
        return map.getOrDefault(vocabId, 0L);
    }

    @SuppressWarnings("unchecked")
    private static boolean objectExists(Catalog catalog, String digest) throws Exception {
        if (!digest.matches("[0-9a-f]{64}")) return false;
        RequestAttributes request = RequestContextHolder.getRequestAttributes();
        Set<String> reqChecked = null;
        if (request != null) {
            String key = VocabularyPublicationAuthority.class.getName() + ":reqObjects:" + System.identityHashCode(catalog.checkedObjects());
            Object existing = request.getAttribute(key, RequestAttributes.SCOPE_REQUEST);
            if (existing instanceof Set<?> set) {
                reqChecked = (Set<String>) set;
            } else {
                reqChecked = new HashSet<>();
                request.setAttribute(key, reqChecked, RequestAttributes.SCOPE_REQUEST);
            }
            if (reqChecked.contains(digest)) return true;
        }
        // Shared source objects are checked once within the request's catalog snapshot.
        // NOFOLLOW_LINKS combines type, symlink and metadata checks in one filesystem call.
        if (reqChecked == null || reqChecked.isEmpty()) {
            BasicFileAttributes directory = Files.readAttributes(catalog.objects(), BasicFileAttributes.class, LinkOption.NOFOLLOW_LINKS);
            if (!directory.isDirectory() || directory.isSymbolicLink()) return false;
        }
        Path object = catalog.objects().resolve(digest);
        BasicFileAttributes attrs = Files.readAttributes(object, BasicFileAttributes.class, LinkOption.NOFOLLOW_LINKS);
        if (!attrs.isRegularFile() || attrs.isSymbolicLink() || attrs.size() > MAX_CATALOG_BYTES) return false;
        VerifiedObject cached = catalog.checkedObjects().get(digest);
        if (cached != null && cached.size() == attrs.size() && cached.lastModifiedTime().equals(attrs.lastModifiedTime())
                && Objects.equals(cached.fileKey(), attrs.fileKey())) {
            if (reqChecked != null) reqChecked.add(digest);
            return true;
        }
        String actual = HexFormat.of().formatHex(MessageDigest.getInstance("SHA-256").digest(Files.readAllBytes(object)));
        if (!actual.equals(digest)) return false;
        catalog.checkedObjects().put(digest, new VerifiedObject(attrs.size(), attrs.lastModifiedTime(), attrs.fileKey()));
        if (reqChecked != null) reqChecked.add(digest);
        return true;
    }
    private static String text(JsonNode node, String key) {
        JsonNode value = node.get(key);
        if (value == null || !value.isTextual() || value.textValue().isBlank()) throw new IllegalArgumentException("Incomplete publication catalog");
        return value.textValue();
    }
    private static JsonNode array(JsonNode node, String key) {
        if (!node.path(key).isArray()) throw new IllegalArgumentException("Incomplete publication catalog");
        return node.path(key);
    }
    private static Set<String> strings(JsonNode node) {
        if (!node.isArray()) throw new IllegalArgumentException("Expected metadata array");
        Set<String> values = new HashSet<>();
        for (JsonNode value : node) {
            if (!value.isTextual() || value.textValue().isBlank() || !values.add(value.textValue())) throw new IllegalArgumentException("Invalid metadata set");
        }
        return Set.copyOf(values);
    }
}
