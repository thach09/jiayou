# Local master security audit — 2026-12-02

Scope: source, resolved dependencies, authentication/ownership regressions,
resource exhaustion controls, isolated PostgreSQL and disposable HTTPS acceptance.
Candidate starts at `091f7d975d3c6315d82a63d5b5f5b164807e961b`, the locally tested
UX/content checkout. It includes local work beyond the cached `origin/main`.
This audit does not authorize Git publishing or a public release.

## Findings and fixes

| Finding | Change | Regression evidence |
| --- | --- | --- |
| Three npm High package findings | `react-router-dom` and `react-router` 7.18.4 → 7.18.5; Puppeteer transitive `ws` 8.22.0 → 8.23.1 | Clean Node 24 install, complete npm audit and production-only audit exit 0 |
| Rate-limiter identity tracking could grow without a hard bound; saturated cleanup could scan on every request | 10,000 atomic admission permits, fail-closed admission/checking at capacity, bounded saturation cleanup frequency | Existing window-duration/concurrency regressions plus capacity, reclamation, concurrent distinct identity and 30-request admin budget checks |
| No ingress request/concurrency budget | Nginx API per-IP 20 requests/s, burst 80; shared 100 requests/s, burst 100; selected auth endpoints 2 requests/s, burst 20; concurrent API requests 20/IP, 64 total | Actual pinned Nginx, synthetic backend, private network, no published ports; 429 from auth/per-IP/shared concurrency budgets |
| Nginx location-level Cache-Control prevented inheritance of server security headers | Server-level mapped Cache-Control; Retry-After on 429; JSON 413/429 responses that inherit security headers | Real Nginx assertions on successful responses, 413 and 429; untrusted forwarded identity rejected |
| Unbounded/default servlet resource budgets on the independent production profile | Tomcat 32 max threads, 4 spare, 256 connections, queue 64, 10-second connect, 15-second keepalive, 100 keepalive requests; Nginx body/header/send timeouts and 64 KiB payload ceiling | All property names verified against resolved Boot 3.5.16 metadata; production-mode acceptance required |
| Generated authentication DTO diagnostic strings exposed credentials and personal data | Omit all fields from authentication DTO `toString()`, including passwords, OTPs, tokens and setup secrets; remove duplicated validation annotations | Eight DTO redaction/JSON-contract regressions; JSON serialization remains unchanged |
| Historical dictionary test assumed two admin-visible course IDs would collapse into one | Assert anonymous and normal users see zero draft/archived matches; admins retain both IDs under the existing ContentAccess policy | Historical fixture suite rerun, 24 pass and one explicit PostgreSQL pilot skip |

The admin mutation quota remains **30/minute/admin**. Admission saturation never
evicts active limits or shortens their original windows. New identities can be
denied until expired capacity is reclaimed (at most one on-demand scan/second,
plus the existing scheduled purge). Existing keys keep their own limits.
`reset()` remains a test-only operation requiring quiescent callers.

## Validation and limitations

External private evidence is retained outside this checkout in the dated
`jiayou-master-audit-20261202` directory. Do not publish raw Maven logs, private
fixture logs, account fixtures, dumps, keys or the disposable acceptance directory.

- Frontend: Node 24.21.0; clean install, lint, build, 19 Node tests and 330 Vitest
  tests PASS; full and production-only npm audits report zero vulnerabilities.
- H2 and PostgreSQL application suites: 581 discovered, 573 passed, 8 opt-in
  PostgreSQL tests skipped in each default invocation. Three schema/Flyway cases
  run separately against empty disposable PostgreSQL databases PASS.
- Nginx/deployment regressions: 14 PASS with the explicit local Docker context.
  Tooling/preflight tests: 19 PASS. Compose static validation PASS.
- Historical fixture suite initially exposed the obsolete admin count assertion
  above; its corrected run PASS (24 executed, one opt-in Japanese dictionary
  PostgreSQL pilot NOT RUN). That legacy pilot is outside the Chinese runtime.
- Initial optional schema rehearsal rejected fixture names that lacked its
  required historical prefix before touching them. Corrected fixture names PASS;
  the guard was retained unchanged.
- OSV checks 104 resolved backend runtime dependencies with no unexcepted
  advisory. Two **existing** Spring MVC 6.2.19 exceptions remain:
  GHSA-j9f9-w8pj-32f8 (SSE view fragments) and GHSA-pc63-qcmh-9cmg (XsltView).
  `MvcViewSurfaceTest` passes; re-evaluate before adding these features. This is
  not a zero-advisory claim and no new exception was added.
- Redacted Gitleaks current-source scan exits 1 with three triaged matches:
  empty environment template spanning adjacent variable names; a deliberate unit
  test secret; prose in an old engineering report. No verified live secret was
  identified. No ignore rule or baseline suppression was introduced. Full Git
  history and external operator secret directories were not scanned.
- Dedicated PostgreSQL bootstrap guards PASS with opt-in execution on nine fresh
  fixture databases. The full disposable HTTPS browser/API, persistence, restore
  and rollback results are recorded separately in the final external report after
  execution. Do not infer HTTPS acceptance from this source checklist.

## Public-release boundary

These are initial single-instance resource budgets, not measured host capacity or
a guarantee against distributed network flooding. Shared classroom/NAT usage and
legitimate load need capacity measurements before public release. Per-instance
application counters and Nginx zones do not coordinate multiple replicas.

Production remains unverified: upstream DDoS filtering, origin bypass protection,
trusted immediate ingress, public TLS/DNS, provider Git triggers, host isolation,
resource headroom, disk/log retention, off-host restore and monitoring/alerts.
Keep body/credential logging disabled in production. DTO diagnostic redaction
does not redact arbitrary operator-added HTTP tracing or validation logs.
Do not change Ganbarou, production providers or the host as part of this audit.

## References

- [React Router DoS advisory](https://github.com/remix-run/react-router/security/advisories/GHSA-2rq8-3rm6-2w8f)
- [React Router deserialization advisory](https://github.com/remix-run/react-router/security/advisories/GHSA-qhgm-jj2j-75wj)
- [ws memory-exhaustion advisory](https://github.com/websockets/ws/security/advisories/GHSA-37g9-w4hg-h9qr)
- [Nginx request limiting](https://nginx.org/en/docs/http/ngx_http_limit_req_module.html)
- [Nginx header inheritance](https://nginx.org/en/docs/http/ngx_http_headers_module.html)
- [OWASP denial-of-service guidance](https://cheatsheetseries.owasp.org/cheatsheets/Denial_of_Service_Cheat_Sheet.html)
