# Jiayou — Báo cáo Rà soát UI/UX & Kiểm định Toàn bộ Học liệu (12/2026)

- **Branch:** `ux/content-clarity-audit`
- **SHA nền:** `c060cafa697bf1b4bbcabd95101357156d212960` (`perf/navigation-latency`)
- **Môi trường:** Local (`https://localhost:8443/`) — không merge, push hoặc deploy production
- **Phương pháp xác minh học thuật:** `WEB_CROSS_CHECKED`

---

## 1. Nguồn đối chiếu học liệu đã sử dụng

| Nguồn | URL / Dữ liệu tham chiếu | Phạm vi đối chiếu |
| --- | --- | --- |
| Đề cương CTI HSK 3.0 (11/2025) | `https://www.chinesetest.cn/syllabus` · `https://download.chinesetest.cn/newhsk-site/Syllabus/H_DG_1110.pdf` | Phân cấp từ vựng HSK 1–3 (1.000 từ) & ranh giới bài đọc |
| Unicode Han Database (Unihan UCD) | `https://www.unicode.org/Public/UCD/latest/ucd/Unihan.zip` | Bộ thủ Khang Hi (`kRSUnicode`), tổng nét (`kTotalStrokes`), âm Pinyin/Hán-Việt cơ sở |
| English Wiktionary | `https://en.wiktionary.org/w/api.php` | Chiết tự IDS (`{{Han char\|ids=}}`), biến thể phồn–giản thể, đối chiếu đọc Hán-Việt |
| Hán Việt Từ Điển (Thi Viện) | `https://hvdic.thivien.net/` | Xác minh âm Hán-Việt chuẩn phân biệt âm Nôm/âm cổ (`好`, `二`, `你`, `她`, `吃`, `喝`, `看`, `便`, `准`, `箱`, `说`, `乐`, `压`, `趋`, `游`, `环`, `鉴`, `酿`, `履`, `撼`) |
| CC-CEDICT & Taiwan MOE Dictionary | `https://www.mdbg.net/chinese/dictionary?page=cedict` · `https://language.moe.gov.tw/` | Chuẩn thanh điệu, biến điệu `一`/`不`, thanh nhẹ, phồn thể, lượng từ |

---

## 2. Rà soát & tinh gọn UI/UX theo màn hình

| Màn hình | Vấn đề trước khi sửa | Thay đổi đã áp dụng |
| --- | --- | --- |
| **Hôm nay** (`/`) | `Tiếp tục học` và `Ôn tập đến hạn` bị giấu trong `sr-only`; mô tả nhiệm vụ trên mobile 390px bị cắt chữ bởi `truncate`; roadmap ghi `"chưa bao phủ toàn bộ HSK"`; footer khách trùng CTA đăng nhập | Hiển thị nút hành động `Tiếp tục học` và `Ôn tập đến hạn` ngay ở header khi đã đăng nhập; bỏ `truncate` cho phép xuống dòng rõ ràng trên mobile 390px; cập nhật mô tả phạm vi HSK 1–3 hoàn thiện / HSK 4–6 chọn lọc; tinh gọn footer khách thành gợi ý học thử `/pinyin` |
| **Pinyin & Phát âm** (`/pinyin`) | 3 chuỗi LaTeX thô (`iou $\rightarrow$ iu`, `uei $\rightarrow$ ui`, `uen $\rightarrow$ un`); banner xanh đầu trang lặp lại số liệu ngay phía trên header và đè gần artwork hoa đào | Chuyển thành mũi tên Unicode (`iou → iu`, `uei → ui`, `uen → un`); bỏ banner xanh dư thừa cho học viên; rút gọn phần dẫn Chặng 1 trong `PinyinStepByStep` |
| **Chữ Hán** (`/hanzi`) | `selectedChar.radical` rỗng fallback thành `'—'` trong font `Noto Serif SC` trông giống chữ `一` (`Bộ thủ: 一 · 2 nét`); mức thông thạo hiển thị `0%` khi chưa luyện; giữ nhãn `(字形结构)` & `"chữ đã duyệt"`; lưới rỗng khi lọc không có nút thoát nhanh | Tách fallback văn bản thuần `"Chưa gắn bộ thủ"`; hiển thị `"Chưa luyện"` thay vì `0%`; bỏ nhãn Trung `(字形结构)` và thuật ngữ nội bộ; thêm hộp hướng dẫn & nút đặt lại bộ lọc khi không có kết quả khớp |
| **Từ vựng** (`/vocabulary`) | Banner xanh lặp `"Chỉ nội dung đã duyệt được mở cho người học"` + `[Tài khoản học viên]`; nhãn `"Nhóm chọn lọc 1..3"` cho HSK 1–3 đã đủ; nhãn cấp độ lặp 2 lần trên mỗi thẻ bài; tiêu đề phụ sai `"Từ vựng và sổ từ"` & thuật ngữ `"SRS (SM-2)"`; thiếu nút cuộn lại danh sách sau 64 thẻ bài; ghi chú ngữ pháp dài nằm lẫn trong nghĩa chính | Ẩn banner quản trị với người dùng thường; chuẩn hóa nhãn `HSK 1..3` và `HSK 4..6 (Chọn lọc)`; bỏ lặp nhãn dưới thẻ bài; đổi tiêu đề thành `Từ vựng & Thẻ ghi nhớ` và `Ôn đến hạn`; thêm `meaningDisplay.splitMeaningAndNote()` tách nghĩa chính khỏi ghi chú biến điệu/ngữ pháp; thêm cuộn mượt khi mở bài + nút `↑ Danh sách bài` |
| **Từ điển & Sổ từ** (`/dictionary`) | Hiển thị cụm sót từ dự án Nhật `"Nhóm từ mẫu (Dekiru Core Curated Decks)"` và tiêu đề Trung `词典 · 生词本`; lặp văn bản mô tả từ điển 3 lần; dòng phụ kỹ thuật `"Nghĩa Việt · học liệu hiện có"` dưới mọi thẻ; accent `border-l-4` trên thẻ ghi chú | Xóa toàn bộ `"Dekiru Core Curated Decks"` & `词典 · 生词本`; chỉ hiện mục nhóm gợi ý khi backend có sổ mẫu; gộp gọn mô tả tìm kiếm; bỏ dòng `"Nghĩa Việt · học liệu hiện có"`; dùng `splitMeaningAndNote()` và chuyển `border-l-4` thành viền chuẩn (`border-rule`) |
| **Ngữ pháp** (`/grammar`) | Bộ lọc `Chủ đề bài học` luôn trả về 0 quy tắc do 42 quy tắc đều `lesson_id = NULL`; khung chi tiết bên phải trên desktop trống ban đầu; câu nhắc khách `"Đăng nhập để luyện tập..."` vẫn hiện khi đã đăng nhập; nút `!` rớt dòng trên mobile | Ẩn bộ lọc chủ đề khi chưa có quy tắc gắn `lessonSlug`; tự động xem trước quy tắc đầu tiên trong bảng chi tiết desktop mà vẫn giữ nguyên hành vi luyện tập; sửa thông báo đầu trang theo trạng thái đăng nhập; cố định nút `!` ở góc phải trên mọi kích thước màn hình |
| **Luyện tập** (`/exam`) | Lặp nhãn `"Bài luyện nội bộ"` 3 lần; lộ thuật ngữ kỹ thuật `TTS` và `points = ...`; tiêu đề bảng xếp hạng viết `(ALL)`; nút `!` rớt dòng riêng trên mobile 390px; thanh làm bài chưa đếm số câu đã chọn; câu sai phần Nghe/Đọc vẫn trỏ `"Ôn tại Trạm Ngữ pháp →"` | Bỏ huy hiệu trùng lặp trong thẻ cấu hình; thay `TTS` bằng `"giọng đọc Quan thoại"`; Việt hóa tiêu đề bảng xếp hạng (`Toàn hệ thống`) & công thức điểm; giữ nút `!` gọn góc phải; thêm bộ đếm `Đã chọn x/N` trên thanh làm bài; điều hướng câu sai đúng trạm (`LISTENING`/`VOCABULARY` → `/vocabulary`, `READING` → `/dictionary`, `GRAMMAR` → `/grammar`) |

---

## 3. Kiểm định & Sửa lỗi Toàn bộ Học liệu (`V7__ux_content_clarity_fixes.sql`)

| Nhóm dữ liệu | Phạm vi kiểm tra | Thay đổi trước → sau & Bằng chứng |
| --- | --- | --- |
| **Chữ Hán (`hanzi`)** | Toàn bộ 75 chữ (`860001..860075`) | 75/75 trước đây trống `han_viet`, `radical`, `decomposition`, `example_words_json`; đã điền đủ 75 âm Hán-Việt chuẩn (sửa bẫy âm Nôm Unihan như `准` → `Chuẩn` thay `chốn`, `箱` → `Tương` thay `rương`, `好` → `Hảo / Hiếu` thay `háo`), 75 bộ thủ Khang Hi/giản thể, 75 chiết tự thuần BMP (không glyph lỗi, ≤ 100 ký tự), và tối đa 3 từ ghép xuất bản thật từ `public.vocabulary` cho 74 chữ (trừ `木` chưa có từ ghép trong bảng từ) |
| **Liên kết bộ thủ (`kanji_radicals`)** | 25 bộ thủ & 75 chữ Hán | Bổ sung liên kết từ 31 → 49 cặp `(kanji_id, radical_id)` giúp bộ lọc bộ thủ trên `/hanzi` trả về kết quả chính xác |
| **Bộ thủ (`radicals`)** | 25 bộ (`870001..870028`) | Chuẩn hóa 6 mục sơ sài (`870022..870028`: `Thi`, `Hán`, `Trúc`, `Kim`, `Dậu`, `Tẩu`) theo cùng quy chuẩn tên chữ Hán + Pinyin + giải thích ngữ nghĩa với 19 bộ đầu |
| **Quy tắc ngữ pháp (`grammar_rules`)** | 42 quy tắc (`830001..830042`) | Chuẩn hóa 48 câu Pinyin ví dụ thuộc 24 quy tắc (`830019..830042`) từ dạng viết rời chữ thường + dấu câu fullwidth cách khoảng (`jì rán lái le ， jiù zuò yī huì er ba 。`) sang Pinyin chuẩn hiện đại có viết hoa đầu câu và biến điệu đúng (`Jìrán lái le, jiù zuò yíhuìr ba.`, `qǐ bú shì`, `Búdàn`, `shìqing`) |
| **Bài tập ngữ pháp (`grammar_exercises`)** | 90 câu (`840001..840090`) | Sửa chữ CJK không chuẩn `髙` (U+9AD9) → `高` (U+9AD8) tại `840031`; dịch prompt tiếng Trung tại `840071`/`840072` sang tiếng Việt; thay toàn bộ 48 giải thích sao chép máy móc (`840037..840084`) và 6 giải thích lặp đề (`840085..840090`) bằng giải thích súc tích, đúng trọng tâm từng câu |
| **Bài đọc hiểu (`reading_passages`)** | 9 bài (`850001..850009`) | Viết lại `850001`, `850003` (thuần từ vựng HSK 1), `850004`, `850005` (thuần HSK 1–2) và thay `出示` → `拿出` ở `850009` (thuần HSK 1–3) phục vụ đúng cấp thi thử; bổ sung `vocabulary_notes` cho cả 9/9 bài đọc |
| **Từ vựng (`vocabulary`)** | Toàn bộ 1.179 mục & bảng Pinyin | Sửa 4 mục: `821010` (`大学`: đổi lượng từ sai `一家大学` → `这个大学`), `820384` (`一旦`: `qīngxi` → `qīngxī`), `820477` (`无非`: `qīngxi` → `qīngxī`), `820370` (`从容不迫`: `cóng róng bù pò` → `cóngróng búpò`); cấp lại Ed25519 receipt `VOCAB_CONTENT_V2` dưới khóa `curriculum-hsk30-20261201-v7` trong `local-publication/catalog.json` |
