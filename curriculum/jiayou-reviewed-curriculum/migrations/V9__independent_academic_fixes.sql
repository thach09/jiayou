-- Independent academic double-check fixes (vocabulary, grammar_rules, grammar_exercises, radicals).
-- Applied on top of immutable V8 (V8__master_content_audit_fixes.sql).
-- Verified via AGENT_VERIFIED_WITH_SOURCES / WEB_CROSS_CHECKED (CTI H_DG_1110, CC-CEDICT, Unihan 16.0, Wiktionary, Thieu Chuu / Thi Vien Han Nom).
DO $$
DECLARE tid uuid;
BEGIN
  BEGIN
    SELECT d.target_id INTO STRICT tid FROM public.jiayou_database_identity d;
  EXCEPTION
    WHEN NO_DATA_FOUND OR TOO_MANY_ROWS THEN
      RAISE EXCEPTION 'Refusing local reviewed curriculum migration: expected exactly one database identity';
  END;
  IF current_database() IS DISTINCT FROM 'jiayou_local' OR current_user IS DISTINCT FROM 'jiayou_migrator' OR tid IS DISTINCT FROM '766bda6f-10ad-4b4c-824f-b565af289196'::uuid THEN
    RAISE EXCEPTION 'Refusing local reviewed curriculum migration outside local jiayou_local target';
  END IF;
END $$;

UPDATE public.radicals AS r
SET name = u.name
FROM (VALUES
(870019, 'Xích / Song nhân (双人旁 shuāngrénpáng)'),
(870028, 'Tẩu (走字旁 zǒuzìpáng)')
) AS u(id, name)
WHERE r.id = u.id;

UPDATE public.grammar_rules AS gr
SET notes = COALESCE(u.notes, gr.notes),
    examples_json = COALESCE(u.examples_json, gr.examples_json)
FROM (VALUES
(830012, 'Lỗi thường gặp của người Việt: Đảo đại từ nghi vấn lên đầu câu theo thói quen tiếng Anh (VD: hỏi "What do you want?" dịch nhầm thành 什么你想喝？ -> Đúng phải là 你想喝什么？).', NULL::text),
(830013, 'Lỗi thường gặp: Nhầm giữa 3 chữ "de": 的 (định ngữ cho danh từ), 得 (bổ ngữ sau động từ), 地 (phó từ trước động từ).', NULL::text),
(830025, NULL::text, '[{"zh": "这样做岂不是更好吗？", "pinyin": "Zhèyàng zuò qǐ bú shì gèng hǎo ma?", "vi": "Làm thế này há chẳng tốt hơn sao?"}, {"zh": "这岂不是一个机会吗？", "pinyin": "Zhè qǐ bú shì yí gè jīhuì ma?", "vi": "Đây há chẳng phải một cơ hội sao?"}]')
) AS u(id, notes, examples_json)
WHERE gr.id = u.id;

UPDATE public.grammar_exercises
SET question_text = 'Dịch câu "Hôm nay trời không lạnh":'
WHERE id = 840021;

UPDATE public.vocabulary AS v
SET han_viet = CASE WHEN u.clear_hv THEN NULL ELSE COALESCE(u.han_viet, v.han_viet) END,
    example_zh = COALESCE(u.example_zh, v.example_zh),
    example_pinyin = COALESCE(u.example_pinyin, v.example_pinyin),
    example_vi = COALESCE(u.example_vi, v.example_vi)
FROM (VALUES
(820379, FALSE, NULL::text, NULL::text, 'Zhàn zài xuéxiào ménkǒu nàbiān de nàge nánrén shì wǒ bàba de péngyou.', NULL::text),
(820444, FALSE, NULL::text, NULL::text, NULL::text, 'Khi đi máy bay, mỗi người chỉ được mang theo hai mươi ki-lô-gam (kg) hành lý.'),
(820466, FALSE, 'Tằng xuất bất cùng', NULL::text, NULL::text, NULL::text),
(820478, FALSE, 'Uẩn nhưỡng', NULL::text, NULL::text, NULL::text),
(821112, FALSE, NULL::text, '我的房间里有一张大床，还有一个小桌子。', 'Wǒ de fángjiān lǐ yǒu yì zhāng dà chuáng, hái yǒu yí gè xiǎo zhuōzi.', NULL::text),
(821119, FALSE, NULL::text, NULL::text, NULL::text, 'Em trai vui vẻ vừa hát vừa bước vào lớp học.'),
(821131, FALSE, NULL::text, NULL::text, 'Péngyou zài ménkǒu nàbiān děng wǒ, wǒ xiànzài jiù zǒu guòqù zhǎo tā.', NULL::text),
(821225, FALSE, NULL::text, NULL::text, 'Māma zuò de niúròumiàn fēicháng hǎochī, wǒ chī le yí dà wǎn jiù bǎo le.', NULL::text),
(821567, TRUE, NULL::text, NULL::text, NULL::text, NULL::text),
(821594, TRUE, NULL::text, NULL::text, NULL::text, NULL::text)
) AS u(id, clear_hv, han_viet, example_zh, example_pinyin, example_vi)
WHERE v.id = u.id;
