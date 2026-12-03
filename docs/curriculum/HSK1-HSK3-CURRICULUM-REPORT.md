# Báo cáo hoàn thiện học liệu HSK 1–HSK 3 (HSK 3.0 · 11/2025)

- **Branch phát triển**: `content/hsk1-hsk3-complete`
- **Commit SHA nền**: `e92913457456b6719bbcb629b93d3eb81eee1a5f` (`fix/practice-wide-desktop-ui`)
- **Đề cương chính thức**: `HSK 考试大纲` (中外语言交流合作中心 · 11/2025)
- **URL đề cương**: `https://www.chinesetest.cn/syllabus` · `https://download.chinesetest.cn/newhsk-site/Syllabus/H_DG_1110.pdf`
- **SHA-256 `H_DG_1110.pdf`**: `d8b6646599bc9a0c9616a4cb06d4b37461f8792f70a3171016d00fcd8eda09ad`
- **Quy mô đề cương HSK 1–3**: HSK 1 = **300** ID (1–300), HSK 2 = **200** ID mới (301–500, tích lũy 500), HSK 3 = **500** ID mới (501–1000, tích lũy 1.000). Tổng **1.000** ID duy nhất.

## 1. Tổng hợp đối chiếu dữ liệu & Bao phủ

- Dữ liệu nền trước cập nhật: **529** mục từ tiếng Trung.
- Ánh xạ / cập nhật vào chuẩn HSK 1–3 (HSK 3.0): **350** mục.
- Bổ sung mới vào HSK 1–3 (kể cả tách nghĩa/đa âm theo ID chính thức): **650** mục (`821001..821650`).
- Giữ lại & làm giàu ngoài phạm vi HSK 1–3: **179** mục (**15** mục `Từ vựng bổ sung · Nhập môn` gồm các từ giao tiếp cơ bản ngoài danh mục đơn lẻ HSK 3.0 như `白` "màu trắng", và **49** HSK 4 + **55** HSK 5 + **60** HSK 6 = **164** mục nhóm nâng cao).
- Tổng số mục từ phát hành sau hoàn thiện: **1179** mục thuộc **64** bài học.

| Nhóm trình độ | Số bài | Số từ | Có Hán-Việt | Có ví dụ song ngữ |
|---|---:|---:|---:|---:|
| HSK 1 | 18 | 300 | 222 | 300 |
| HSK 2 | 12 | 200 | 162 | 200 |
| HSK 3 | 30 | 500 | 451 | 500 |
| Nhập môn | 1 | 15 | 10 | 15 |
| HSK 4 | 1 | 49 | 47 | 49 |
| HSK 5 | 1 | 55 | 54 | 55 |
| HSK 6 | 1 | 60 | 60 | 60 |

## 2. Nguồn đối chiếu & Quyền sử dụng

- Phương pháp thẩm định: `WEB_CROSS_CHECKED` (>=2 họ từ điển độc lập cho phần từ vựng/nghĩa/chữ phồn thể + gắn `syllabusClaims` tới `HSK_3_0_2025_11` cho toàn bộ 1.000 ID HSK 1–3).
- **Nguồn đã truy cập & đối chiếu**:
  - `cti` (SYLLABUS, `official-public-syllabus-reference-only`): HSK 考试大纲 (2025-11, H_DG_1110.pdf) — https://download.chinesetest.cn/newhsk-site/Syllabus/H_DG_1110.pdf (SHA-256: `d8b6646599bc9a0c9616a4cb06d4b37461f8792f70a3171016d00fcd8eda09ad`)
  - `cedict` (LEXICAL, `CC-BY-SA-4.0`): CC-CEDICT Chinese-English Dictionary — https://www.mdbg.net/chinese/dictionary?page=cedict (SHA-256: `fec041f1eba7ab1b9dbb40b2116c4fe0b6364310a5c3eee78857f817a2bcf03c`)
  - `moe` (LEXICAL, `CC-BY-ND-3.0-TW`): Ministry of Education Revised Mandarin Chinese Dictionary (重編國語辭典修訂本) — https://dict.revised.moe.edu.tw/ (SHA-256: `5cc4ec0efd7e549621edf9b46d261989230c1729d9dc2c8e2056f4b21c8a93da`)
  - `moe-concised` (LEXICAL, `CC-BY-ND-3.0-TW`): Ministry of Education Concised Mandarin Chinese Dictionary (國語辭典簡編本) — https://dict.concised.moe.edu.tw/ (SHA-256: `a93a919f3754fd55845e22442d949c297f22d902e2a32ea9188e17aa9b129f75`)
  - `zdic` (LEXICAL, `factual-reference-only`): Zdic Han Dian (汉典) — https://www.zdic.net/ (SHA-256: `799c9e67a0feceb2b32f9742bd70856bb889490d44b5a3e9d6a4309323ad6f40`)
  - `wiktionary` (LEXICAL, `CC-BY-SA-4.0`): Wiktionary Chinese Entries (Wikimedia API) — https://en.wiktionary.org/ (SHA-256: `726501e0d847d368a1b066c04be1bc619292b8f723ae1bf88854375eb1bbf74c`)
  - `allset` (LEXICAL, `CC-BY-NC-SA-3.0`): AllSet Learning Chinese Grammar Wiki — https://resources.allsetlearning.com/chinese/grammar/ (SHA-256: `d22dc4bf9caad5cafd04cf0d747988d09b64ffb83c9c21b1532e2493c99f548c`)
  - `oxford` (LEXICAL, `factual-reference-only`): Oxford University Centre for Teaching Chinese as a Foreign Language (CTCFL) — https://www.ctcfl.ox.ac.uk/ (SHA-256: `f855ae4f8b0d8512c5354ea3694c23185d32b46a33e2c6a9d2ba9415f52a1a46`)
  - `unihan` (LEXICAL `HAN_VIET` / `WORD` / `TRADITIONAL`, `Unicode-3.0`): Unicode Unihan Database (`Unihan_Readings.txt` / `Unihan_Variants.txt`) — https://www.unicode.org/Public/UCD/latest/ucd/Unihan.zip (SHA-256: `f7a48b2b545acfaa77b2d607ae28747404ce02baefee16396c5d2d7a8ef34b5e`)
  - `wikt-hv` (LEXICAL `HAN_VIET`, `CC-BY-SA-4.0`): Wikimedia Wiktionary Vietnamese Han Characters (`en.wiktionary` + `vi.wiktionary`) — https://en.wiktionary.org/wiki/Category:Vietnamese_Han_characters (SHA-256: `cd1d6e4361d7861ea075dc64790c814fbf0b0892ece2bf882326c3c17c027abb`)
  - `hvdic` (LEXICAL `HAN_VIET`, `factual-reference-only`): Từ điển Hán Nôm / Hán Việt (`hvdic.thivien.net`) — https://hvdic.thivien.net/ (SHA-256: `8d7fc5150cdecb4543bc05ed913e4ddf64144e259daebd30629da554d7be97d9`)
  - `jiayou-editorial` (LEXICAL `EXAMPLE_ZH` / `EXAMPLE_PINYIN` / `EXAMPLE_VI`, `CC0-1.0-original-authored`): Jiayou Original Vietnamese Curriculum Authoring & Automated Level/Phonetic Verification (SHA-256: `ce93d1092afec554d54b2c8f7e1e0847d97d8dff5af263b2d6798991f0921824`)
- **Nguồn bị chặn kỹ thuật**: Collins Chinese Dictionary và Cambridge Chinese-English Dictionary trả HTTP 403 (chống bot); không vượt rào và đã thay thế bằng MOE Concised, Zdic, Wiktionary, Oxford CTCFL, AllSet Grammar Wiki.
- Toàn bộ trường biên soạn tiếng Việt (`meaning_vi`, `part_of_speech`, `han_viet`, `example_zh`, `example_pinyin`, `example_vi`) được viết mới nguyên bản cho người học Việt.

## 3. Danh sách 64 bài học

| ID bài | Trình độ | Thứ tự | Slug | Tiêu đề | Số từ |
|---:|---|---:|---|---|---:|
| 810101 | HSK 1 | 1 | `hsk1-l01-greetings-pronouns` | Bài 1 · Chào hỏi & Đại từ nhân xưng | 18 |
| 810102 | HSK 1 | 2 | `hsk1-l02-people-countries` | Bài 2 · Giới thiệu bản thân & Quốc gia | 16 |
| 810103 | HSK 1 | 3 | `hsk1-l03-family-friends` | Bài 3 · Gia đình & Bạn bè | 16 |
| 810104 | HSK 1 | 4 | `hsk1-l04-numbers-age` | Bài 4 · Số đếm, Tuổi tác & Phân nửa | 17 |
| 810105 | HSK 1 | 5 | `hsk1-l05-classifiers-questions` | Bài 5 · Thứ tự, Lượng từ & Từ để hỏi | 18 |
| 810106 | HSK 1 | 6 | `hsk1-l06-demonstratives-directions` | Bài 6 · Chỉ định & Phương vị cơ bản | 17 |
| 810107 | HSK 1 | 7 | `hsk1-l07-calendar-time` | Bài 7 · Ngày tháng, Năm & Thời gian | 18 |
| 810108 | HSK 1 | 8 | `hsk1-l08-daily-schedule` | Bài 8 · Giờ giấc & Sinh hoạt hằng ngày | 18 |
| 810109 | HSK 1 | 9 | `hsk1-l09-food-drinks` | Bài 9 · Ẩm thực, Đồ uống & Hoa quả | 16 |
| 810110 | HSK 1 | 10 | `hsk1-l10-school-study` | Bài 10 · Trường học & Học tập | 17 |
| 810111 | HSK 1 | 11 | `hsk1-l11-class-activities-work` | Bài 11 · Nghe nói đọc viết & Công việc | 16 |
| 810112 | HSK 1 | 12 | `hsk1-l12-shopping-places` | Bài 12 · Mua sắm, Cửa hàng & Địa điểm | 16 |
| 810113 | HSK 1 | 13 | `hsk1-l13-transport-positions` | Bài 13 · Đi lại, Phương tiện & Vị trí | 18 |
| 810114 | HSK 1 | 14 | `hsk1-l14-weather-health-leisure` | Bài 14 · Thời tiết, Sức khỏe & Giải trí | 17 |
| 810115 | HSK 1 | 15 | `hsk1-l15-adjectives-clothes` | Bài 15 · Miêu tả, Trang phục & Giải trí số | 17 |
| 810116 | HSK 1 | 16 | `hsk1-l16-core-verbs` | Bài 16 · Động từ cốt lõi & Năng nguyện | 15 |
| 810117 | HSK 1 | 17 | `hsk1-l17-daily-phrases-pets` | Bài 17 · Giao tiếp đời sống & Số lượng ước chừng | 13 |
| 810118 | HSK 1 | 18 | `hsk1-l18-adverbs-particles` | Bài 18 · Phó từ, Giới từ & Trợ từ ngữ khí | 17 |
| 810201 | HSK 2 | 19 | `hsk2-l01-family-introductions` | Bài 1 · Gia đình, Xưng hô & Giao tiếp | 16 |
| 810202 | HSK 2 | 20 | `hsk2-l02-study-classroom-exams` | Bài 2 · Học tập, Lớp học & Thi cử | 17 |
| 810203 | HSK 2 | 21 | `hsk2-l03-time-frequency-speed` | Bài 3 · Thời gian, Tần suất & Tốc độ | 16 |
| 810204 | HSK 2 | 22 | `hsk2-l04-positions-buildings` | Bài 4 · Phương hướng, Vị trí & Không gian | 18 |
| 810205 | HSK 2 | 23 | `hsk2-l05-directional-verbs` | Bài 5 · Di chuyển & Động từ xu hướng | 17 |
| 810206 | HSK 2 | 24 | `hsk2-l06-travel-transport` | Bài 6 · Giao thông, Vé xe & Du lịch | 18 |
| 810207 | HSK 2 | 25 | `hsk2-l07-food-shopping-items` | Bài 7 · Quán ăn, Đồ uống & Mua sắm | 17 |
| 810208 | HSK 2 | 26 | `hsk2-l08-health-daily-living` | Bài 8 · Sức khỏe, Sinh hoạt & Nhà cửa | 17 |
| 810209 | HSK 2 | 27 | `hsk2-l09-sports-hobbies-nature` | Bài 9 · Thể thao, Sở thích & Tự nhiên | 17 |
| 810210 | HSK 2 | 28 | `hsk2-l10-colors-quality-emotion` | Bài 10 · Màu sắc, Đánh giá & Tâm lý | 17 |
| 810211 | HSK 2 | 29 | `hsk2-l11-actions-modal-verbs` | Bài 11 · Hành động mở rộng & Cách dùng cơ bản | 16 |
| 810212 | HSK 2 | 30 | `hsk2-l12-conjunctions-particles` | Bài 12 · Liên từ, Phó từ & Trợ từ ngữ pháp | 14 |
| 810301 | HSK 3 | 31 | `hsk3-l01-people-relations` | Bài 1 · Gia đình, Xã hội & Quan hệ | 17 |
| 810302 | HSK 3 | 32 | `hsk3-l02-appearance-body` | Bài 2 · Ngoại hình, Cơ thể & Vệ sinh cá nhân | 18 |
| 810303 | HSK 3 | 33 | `hsk3-l03-school-academics` | Bài 3 · Nhà trường, Môn học & Du học | 17 |
| 810304 | HSK 3 | 34 | `hsk3-l04-study-skills` | Bài 4 · Ghi chép, Luyện tập & Phương pháp học | 17 |
| 810305 | HSK 3 | 35 | `hsk3-l05-clothes-shopping` | Bài 5 · Trang phục, Đôi chiếc & Mua sắm | 16 |
| 810306 | HSK 3 | 36 | `hsk3-l06-food-drinks` | Bài 6 · Ẩm thực, Hương vị & Quán ăn | 17 |
| 810307 | HSK 3 | 37 | `hsk3-l07-kitchen-dining` | Bài 7 · Đồ dùng ăn uống, Cân lượng & Ngân hàng | 17 |
| 810308 | HSK 3 | 38 | `hsk3-l08-home-furniture` | Bài 8 · Nhà cửa, Tiện nghi & Công việc nhà | 17 |
| 810309 | HSK 3 | 39 | `hsk3-l09-directions-geography` | Bài 9 · Phương hướng, Địa lý & Môi trường | 17 |
| 810310 | HSK 3 | 40 | `hsk3-l10-nature-animals` | Bài 10 · Tự nhiên, Bốn mùa, Hoa cỏ & Sông núi | 18 |
| 810311 | HSK 3 | 41 | `hsk3-l11-parks-wildlife` | Bài 11 · Cảnh quan, Động vật & Màu sắc | 16 |
| 810312 | HSK 3 | 42 | `hsk3-l12-transport-travel` | Bài 12 · Giao thông, Đường sá & Hành lý | 17 |
| 810313 | HSK 3 | 43 | `hsk3-l13-health-medical` | Bài 13 · Sức khỏe, Khám chữa bệnh & An toàn | 15 |
| 810314 | HSK 3 | 44 | `hsk3-l14-work-office` | Bài 14 · Văn phòng, Họp hành & Giải quyết việc | 17 |
| 810315 | HSK 3 | 45 | `hsk3-l15-digital-media` | Bài 15 · Công nghệ, Tin tức & Thư từ | 17 |
| 810316 | HSK 3 | 46 | `hsk3-l16-hobbies-sports` | Bài 16 · Thể thao, Nghệ thuật & Giải trí | 16 |
| 810317 | HSK 3 | 47 | `hsk3-l17-festivals-life` | Bài 17 · Lễ hội, Ngày nghỉ & Chuyện đời sống | 17 |
| 810318 | HSK 3 | 48 | `hsk3-l18-time-periods` | Bài 18 · Thời gian, Quá khứ & Tương lai | 18 |
| 810319 | HSK 3 | 49 | `hsk3-l19-space-intervals` | Bài 19 · Phạm vi, Tương quan & Bối cảnh | 16 |
| 810320 | HSK 3 | 50 | `hsk3-l20-daily-actions-1` | Bài 20 · Giao tiếp, Gặp gỡ & Ứng xử | 17 |
| 810321 | HSK 3 | 51 | `hsk3-l21-daily-actions-2` | Bài 21 · Hành động thường nhật & Trạng thái | 17 |
| 810322 | HSK 3 | 52 | `hsk3-l22-thinking-cognition` | Bài 22 · Nhận thức, Khám phá & Ý chí | 16 |
| 810323 | HSK 3 | 53 | `hsk3-l23-feelings-attitudes` | Bài 23 · Cảm xúc, Thái độ & Phẩm chất | 17 |
| 810324 | HSK 3 | 54 | `hsk3-l24-qualities-comparisons` | Bài 24 · Tính chất, Độ khó & So sánh mức độ | 16 |
| 810325 | HSK 3 | 55 | `hsk3-l25-classifiers-building-blocks` | Bài 25 · Lượng từ, Số ước chừng & Thành tố | 16 |
| 810326 | HSK 3 | 56 | `hsk3-l26-campus-daily-extras` | Bài 26 · Hoạt động học đường & Đời sống thực tế | 16 |
| 810327 | HSK 3 | 57 | `hsk3-l27-discourse-expressions` | Bài 27 · Cách nói tự nhiên & Diễn đạt giao tiếp | 18 |
| 810328 | HSK 3 | 58 | `hsk3-l28-adverbs-degree-frequency` | Bài 28 · Phó từ chỉ tần suất, Mức độ & Khẳng định | 16 |
| 810329 | HSK 3 | 59 | `hsk3-l29-time-flow-prepositions` | Bài 29 · Trình tự hành động & Giới từ trọng yếu | 18 |
| 810330 | HSK 3 | 60 | `hsk3-l30-conjunctions-conditions` | Bài 30 · Liên từ phức & Cấu trúc điều kiện | 13 |
| 810090 | Nhập môn | 61 | `hsk-supplemental-basics` | Từ vựng bổ sung · Giao tiếp cơ bản | 15 |
| 810004 | HSK 4 | 62 | `jiayou-local-group-4` | Nhóm 4 · Từ vựng chọn lọc | 49 |
| 810005 | HSK 5 | 63 | `jiayou-local-group-5` | Nhóm 5 · Từ vựng chọn lọc | 55 |
| 810006 | HSK 6 | 64 | `jiayou-local-group-6` | Nhóm 6 · Từ vựng chọn lọc | 60 |

## 4. Thay đổi kỹ thuật đi kèm

- `VocabularyPublicationAuthority` + `AuditLogRepository` + `VocabularyService`: nạp cache `CatalogSnapshot` theo SHA-256 của `catalog.json` (~32 MiB giới hạn tối đa), kiểm tra object cache và truy vấn theo lô `findMaxVocabularyEligibilityRevisions()` + `findCourseWords()`, tránh N+1 DB và hash lặp lại trên catalog lớn.
- `DictionaryService` & `DictionarySearchResponse`: hỗ trợ tìm từ vựng khoá học tiếng Trung bằng chữ Hán, Pinyin có dấu/không dấu, biến thể `ü`/`v`, nghĩa tiếng Việt có dấu (giữ nghiêm ngặt phân biệt thanh điệu tiếng Việt `hỏa`/`hoa`), tách khóa trùng để giữ từ đồng âm khác chữ/nghĩa (`会`), trả `hskLevel` nullable cho nhóm bổ sung.
- `pinyinData.ts` & `pinyin.test.ts`: chuẩn hóa dấu tách âm `'`/`’` và khớp các biến thể đọc tách `/` (như `shéi/shuí`).

## 5. Rà soát V6: Chuẩn hóa ví dụ theo cấp độ, âm Hán–Việt & Bằng chứng từng trường

- **Phạm vi rà soát**: Toàn bộ **1.179** mục từ trong **64** bài học (gồm 1.000 mục HSK 1–3 chuẩn đề cương 11/2025 và 179 mục bổ sung/nội bộ giữ lại); tổng cộng **965** mục được cập nhật (chi tiết từng cặp Before/After xem tại [`HSK1-HSK3-AUDIT-CHANGELOG.md`](HSK1-HSK3-AUDIT-CHANGELOG.md) và [`HSK1-HSK3-AUDIT-CHANGELOG.json`](HSK1-HSK3-AUDIT-CHANGELOG.json)).
- **Chuẩn hóa ví dụ theo cấp độ & lỗi phiên âm/ngữ nghĩa (`963` mục cập nhật)**:
  - Sửa lỗi dịch sai & bổ sung chú giải tại `821391` (`斤`): dịch đúng `红富士苹果` thành *"táo Fuji đỏ"* (thay cho *"táo tàu"*), giữ `hóngfùshì` và chú giải rõ từ vượt cấp (`早市 zǎoshì = chợ sáng`, `红富士 hóngfùshì = giống táo Fuji đỏ`, `3 cân Trung Quốc = 1,5 kg`).
  - Sửa các lỗi ngữ pháp, đánh máy, đại từ nhân xưng và lệch âm tiết/Pinyin ở V5 như `821248` (`才`: bỏ `今天` thừa trước `昨晚`), `821423` (`练`: khôi phục `gè` trong `yí gè xiǎoshí`), `821643` (`总`: đồng bộ chữ Hán–Pinyin), `821036` (`们`: bổ sung `hěn` thiếu trong `example_pinyin`), `820445` (`总之`: thống nhất `他` → `她`), `820216` (`希望`) & `821039` (`明年`: bỏ diễn giải *"HSK"* không có nguồn chứng thực).
  - Độ phủ cấp độ sau V6: **HSK 1 = 300/300** thuần từ vựng HSK 1 · **HSK 2 = 200/200** thuần HSK 1–2 · **HSK 3 = 499/500** thuần HSK 1–3 (duy nhất `821391` `斤` giữ câu chợ sáng thực tế có chú giải tường minh theo yêu cầu rà soát). **0** lỗi khớp âm tiết/thanh điệu với CC-CEDICT trên cả **1.179** mục, **0** ví dụ trùng lặp.
- **Thẩm định & sửa lỗi âm Hán–Việt (`1.006/1.006` mục khớp nguồn, `11` mục sửa `han_viet`, `1` mục sửa `meaning_vi`)**:
  - Đối chiếu chéo 3 nguồn độc lập (`Unihan`, `Wiktionary` `en/vi`, `hvdic.thivien.net`) phát hiện và sửa **11** lỗi: `820002` (`谢谢`: `Tạ` → `Tạ tạ`), `820310` (`履行`: `Lữ hành` → `Lý hành`), `820478` (`酝酿`: `Uẩn nhưỡng` → `Uấn nhưỡng`), `821306` (`饿`: `Nga` → `Ngạ`), `821384` (`街`: `Giai` → `Nhai`), `821390` (`姐妹`: `Tỷ muội` → `Thư muội`, kèm chú thích phân biệt `姊妹` = `Tỷ muội` trong `meaning_vi`), `821555` (`相机`: `Tương cơ` → `Tướng cơ`), `821570` (`需要`: `Tu yếu` → `Nhu yếu`), `821579` (`页`: `Diệp` → `Hiệt`), `821608` (`语言`: `Ngôn ngữ` → `Ngữ ngôn`), `821626` (`照相`: `Chiếu tương` → `Chiếu tướng`).
- **Tái cấp phát hành (`VOCAB_PUBLICATION_CATALOG_V1`, `eligibilityRevision = 0`)**:
  - Toàn bộ **1.179** biên nhận được tái ký Ed25519 với bằng chứng trường tường minh cho `HAN_VIET` (`unihan` + `wikt-hv` + `hvdic`) và `EXAMPLE_ZH`/`EXAMPLE_PINYIN`/`EXAMPLE_VI` (`cedict` + `jiayou-editorial`), cấp `allowHanViet: true` và `allowExamples: true`. Kiểm định độc lập bằng `VerifyRehearsedCatalog` đạt `1179/1179` (`coldPassed=1179`, `warmPassed=1179`).

---

## 7. Tổng kiểm định nội dung & xuất bản V8 (`content/master-audit-20261202`)

- **Phạm vi dữ liệu & sửa lỗi (`V8__master_content_audit_fixes.sql`, đóng gói đúng lineage tại `curriculum/jiayou-reviewed-curriculum/`)**:
  - Áp dụng **399** lượt chỉnh sửa trường dữ liệu trên **238** bản ghi (`vocabulary`: **208** hàng / 356 trường; `grammar_rules`: **18** hàng / 20 trường; `reading_passages`: **6** hàng / 17 trường; `hanzi`: **2** hàng / 2 trường; `kanji_radicals`: **2** liên kết sai `860006` `火` & `860016` `大` khỏi bộ `亻` `870001`; `radicals`: **1** hàng `870028` `走字旁`; `grammar_exercises`: **1** hàng `840078`).
  - Đối chiếu chuẩn `WEB_CROSS_CHECKED` & phân biệt rõ chỉnh sửa theo đúng trường thực tế:
    - Sửa phồn thể `脏` (`髒`), âm Hán–Việt (`脏` `Tảng`, `冰箱` `Băng tương`, `只` `Chích`/`Chỉ`, `找` `Trảo`, `饱` `Bão`, v.v.), lỗi đánh máy tiếng Việt (`820384`, `820386`, `820477`, `821039`, `821046`), và `过 guo` thanh nhẹ ở `12` ví dụ động thái.
    - `821043` (`那边`, headword `nàbiān` giữ nguyên): V8 chỉ sửa **`example_pinyin`** (`nàbian` → `nàbiān`).
    - `821353` (`号码`, headword `hàomǎ` giữ nguyên): V8 chỉ sửa **`example_pinyin`** (`xīnhào` → `xīn hào` khớp với `新号` trong câu ví dụ).
    - `821391` (`斤`, headword `jīn` giữ nguyên): câu ví dụ `hóngfùshì` / `"táo Fuji đỏ"` đã được sửa từ đợt trước và **không** thay đổi trong V8.
    - Loại bỏ từ vượt cấp trong `6` bài đọc hiểu HSK 1–3 (`850001..850005`, `850009`), chuẩn hóa `18` quy tắc ngữ pháp & câu hỏi `840078`.
- **Truy vết nguồn 5 lớp (`CONTENT-TRACEABILITY.csv`, `7.432` dòng cho `1.537` mục)**:
  - Phân tách rõ Lớp A (`1.158/1.179` từ vựng khớp CTI `cti_syllabus_full.txt`, gồm `1.000/1.000` HSK 1–3), Lớp B (`1.177/1.179` đầu mục CC-CEDICT kiểm tra chữ/âm gốc chứ không kiểm nghĩa Việt/câu ví dụ; `1.132/1.179` MOE; Hán–Việt gồm `28` web lookup + `190` đơn tự Unihan đơn âm + `823` ghép Unihan/shard + `138` `NULL`), Lớp C (`1.179` ví dụ qua rà soát shard + kiểm định quy tắc, còn thiếu ký duyệt học thuật bản ngữ độc lập), Lớp D (`75` chữ Hán khớp CTI+Unihan, `42` ngữ pháp, `90` bài tập, `9` bài đọc, `64` bài học, `6` preset thi nội bộ), và Lớp E (`1.179/1.179` receipt Ed25519 chỉ xác thực tính toàn vẹn/hợp đồng xuất bản).
- **Tái ký chứng từ xuất bản & fail-closed validation**:
  - Tái ký `208` mục sửa đổi dưới khóa `curriculum-hsk30-20261203-v8`; kiểm định qua `VocabularyPublicationAuthority` đạt `1.179/1.179` kèm negative tests giả mạo/thu hồi/sai chữ ký.
  - Sửa `scripts/audit_chinese_content.py` sang cơ chế **fail-closed** (`--mode acceptance|structural`, bắt buộc đủ đầu vào hợp lệ, bổ sung `mock_exam_presets`, kiểm độ phủ CC-CEDICT, không che lỗi `finding_count=0` khi thiếu check/coverage) kèm **14** regression tests tại `scripts/test_audit_chinese_content.py`.
- **Sửa lỗi mã nguồn & xác minh tổng thể**:
  - `frontend/src/features/pinyin/PinyinQuiz.tsx` + `pinyin-quiz.test.tsx`; `backend/src/main/java/com/heyganba/service/ExamService.java` + `HskCurriculumExamApiTest.java`.
  - Baseline `V1..V7` vẫn nằm ngoài Git nên checkout mới thuần Git cần cung cấp kèm `V1..V7` khi dựng từ DB trống theo `curriculum/jiayou-reviewed-curriculum/V8-MANIFEST.json`.

