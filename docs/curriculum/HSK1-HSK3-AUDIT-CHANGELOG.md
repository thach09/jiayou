# Changelog rà soát học liệu HSK 1–HSK 3 (V5 -> V6)

- **Tổng mục từ trong bộ học liệu**: **1179** mục (**64** bài học).
- **Số mục được cập nhật trong đợt V6**: **965** mục (`11` sửa Hán–Việt, `1` sửa `meaning_vi`, `963` cập nhật ví dụ chuẩn hóa cấp độ / phiên âm / ngữ nghĩa).
- **Kiểm tra phiên âm & thanh điệu ví dụ (`CC-CEDICT` + `HSK 3.0`)**: **0** lỗi trên cả **1.179** mục, **0** câu trùng.
- **Kiểm tra phân cấp từ vựng ví dụ**: HSK 1 = **300/300** thuần HSK 1 · HSK 2 = **200/200** thuần HSK 1–2 · HSK 3 = **499/500** thuần HSK 1–3 + mục `821391` (`斤`) giữ nguyên câu thực tế có chú giải rõ từ vượt cấp.
- **Kiểm tra Hán–Việt (`Unihan` + `Wiktionary` + `hvdic`)**: **1.006/1.006** mục có `han_viet` khớp nguồn xác thực (**0** sai lệch còn lại).

## 1. Các lỗi trọng điểm đã sửa (Before / After)

| ID | Từ vựng | Trường | Before (V5) | After (V6) | Lý do / Quyết định biên soạn |
|---:|---|---|---|---|---|
| 821391 | `斤` | `example_vi` | Sáng nay đi chợ mình mua ba cân táo tàu (1,5 kg) tươi rói mà chỉ có mười hai tệ. | Ở chợ sáng mình mua ba cân táo Fuji đỏ tươi mà chỉ hết mười hai tệ (từ vượt cấp: 早市 zǎoshì = chợ sáng, 红富士 hóngfùshì = giống táo Fuji đỏ, 3 cân Trung Quốc = 1,5 kg). | Sửa dịch nhầm 红富士苹果 ('táo tàu' -> 'táo Fuji đỏ'), giữ hóngfùshì và thêm chú giải từ vượt cấp 早市 / 红富士. |
| 821248 | `才` | `example_zh` | 弟弟今天昨晚玩游戏太晚，早上九点才慢慢起床。 | 弟弟昨天晚上玩游戏太晚，早上九点才起床。 | Bỏ chữ thừa 今天 trước 昨晚, chuẩn hóa về từ vựng thuần HSK 1–3 (昨天晚上). |
| 821248 | `才` | `example_pinyin` | Dìdi zuówǎn wán yóuxì tài wǎn, zǎoshang jiǔ diǎn cái mànmàn qǐchuáng. | Dìdi zuótiān wǎnshang wán yóuxì tài wǎn, zǎoshang jiǔ diǎn cái qǐchuáng. | Bỏ chữ thừa 今天 trước 昨晚, chuẩn hóa về từ vựng thuần HSK 1–3 (昨天晚上). |
| 821248 | `才` | `example_vi` | Em trai tối qua chơi game muộn quá nên chín giờ sáng mới lững thững dậy. | Tối qua em trai chơi trò chơi muộn quá nên chín giờ sáng mới dậy. | Bỏ chữ thừa 今天 trước 昨晚, chuẩn hóa về từ vựng thuần HSK 1–3 (昨天晚上). |
| 821423 | `练` | `example_zh` | 妹妹每天下午都在钢琴前练一个小时琴。 | 妹妹每天下午都在房间里练一个小时字。 | Bổ sung đủ âm tiết lượng từ 个 (yí gè xiǎoshí) và chuẩn hóa về từ vựng thuần HSK 1–3. |
| 821423 | `练` | `example_pinyin` | Mèimei měitiān xiàwǔ dōu zài gāngqín qián liàn yì xiǎoshí qín. | Mèimei měitiān xiàwǔ dōu zài fángjiān lǐ liàn yí gè xiǎoshí zì. | Bổ sung đủ âm tiết lượng từ 个 (yí gè xiǎoshí) và chuẩn hóa về từ vựng thuần HSK 1–3. |
| 821423 | `练` | `example_vi` | Chiều nào em gái cũng ngồi trước đàn piano tập một tiếng đồng hồ. | Chiều nào em gái cũng ngồi trong phòng luyện viết chữ một tiếng đồng hồ. | Bổ sung đủ âm tiết lượng từ 个 (yí gè xiǎoshí) và chuẩn hóa về từ vựng thuần HSK 1–3. |
| 821643 | `总` | `example_zh` | 爸爸总是记着带好雨伞和钥匙才出门。 | 爸爸早上出门前总记得先看天气，再带好雨衣或伞。 | Đồng bộ chữ Hán và Pinyin cho 总 (zǒng) với từ vựng thuần HSK 1–3. |
| 821643 | `总` | `example_pinyin` | Bàba zǒng jìzhe dài hǎo yǔsǎn hé yàoshi cái chūmén. | Bàba zǎoshang chūmén qián zǒng jìde xiān kàn tiānqì, zài dài hǎo yǔyī huò sǎn. | Đồng bộ chữ Hán và Pinyin cho 总 (zǒng) với từ vựng thuần HSK 1–3. |
| 821643 | `总` | `example_vi` | Bố bao giờ cũng nhớ mang kỹ ô và chìa khóa rồi mới ra khỏi cửa. | Buổi sáng trước khi ra khỏi nhà bố luôn nhớ xem thời tiết trước rồi mang áo mưa hoặc ô. | Đồng bộ chữ Hán và Pinyin cho 总 (zǒng) với từ vựng thuần HSK 1–3. |
| 821036 | `们` | `example_pinyin` | Péngyoumen dōu juéde zhè jiā diàn de cài hǎochī. | Péngyoumen dōu juéde zhè jiā diàn de cài hěn hǎochī. | Bổ sung âm tiết bị thiếu `hěn` trong example_pinyin (`cài hěn hǎochī`). |
| 821036 | `们` | `example_vi` | Các bạn đều thấy món ăn của quán này rất ngon. | Bạn bè đều thấy món ăn của quán này rất ngon. | Bổ sung âm tiết bị thiếu `hěn` trong example_pinyin (`cài hěn hǎochī`). |
| 820445 | `总之` | `example_zh` | 他既熟悉专业技术又擅长跨部门沟通，总之，她是担任项目组长的合适人选。 | 她既熟悉专业技术又擅长跨部门沟通，总之，她是担任项目组长的合适人选。 | Thống nhất đại từ nhân xưng đầu câu với nửa sau (`他` -> `她`). |
| 820445 | `总之` | `example_pinyin` | Tā jì shúxī zhuānyè jìshù yòu shàncháng kuàbùmén gōutōng, zǒngzhī, tā shì dānrèn xiàngmù zǔzhǎng de héshì rénxuǎn. | Tā jì shúxī zhuānyè jìshù yòu shàncháng kuà bùmén gōutōng, zǒngzhī, tā shì dānrèn xiàngmù zǔzhǎng de héshì rénxuǎn. | Thống nhất đại từ nhân xưng đầu câu với nửa sau (`他` -> `她`). |
| 820445 | `总之` | `example_vi` | Cô ấy vừa thạo chuyên môn vừa giỏi phối hợp liên phòng ban, tóm lại, cô ấy rất hợp làm trưởng nhóm dự án. | Cô ấy vừa nắm vững kỹ thuật chuyên môn vừa giỏi giao tiếp liên phòng ban, nói chung là người phù hợp đảm nhiệm vị trí trưởng nhóm dự án. | Thống nhất đại từ nhân xưng đầu câu với nửa sau (`他` -> `她`). |
| 820216 | `希望` | `example_zh` | 我希望今年年末能把汉语三级考试考过。 | 我希望明年能去中国学习汉语。 | Loại bỏ diễn giải 'HSK cấp 3' không có trong nguồn câu Trung, thay bằng câu thuần HSK 1–2. |
| 820216 | `希望` | `example_pinyin` | Wǒ xīwàng jīnnián niánmò néng bǎ Hànyǔ sānjí kǎoshì kǎoguò. | Wǒ xīwàng míngnián néng qù Zhōngguó xuéxí Hànyǔ. | Loại bỏ diễn giải 'HSK cấp 3' không có trong nguồn câu Trung, thay bằng câu thuần HSK 1–2. |
| 820216 | `希望` | `example_vi` | Tôi hy vọng cuối năm nay có thể thi đỗ kỳ thi HSK cấp 3. | Tôi hy vọng sang năm có thể sang Trung Quốc học tiếng Hán. | Loại bỏ diễn giải 'HSK cấp 3' không có trong nguồn câu Trung, thay bằng câu thuần HSK 1–2. |
| 821039 | `明年` | `example_zh` | 姐姐打算明年秋天参加汉语水平考试。 | 明年九月弟弟要去大学上学了。 | Loại bỏ diễn giải 'kỳ thi HSK' ở bậc HSK 1, chuẩn hóa về câu thuần HSK 1. |
| 821039 | `明年` | `example_pinyin` | Jiějie dǎsuàn míngnián qiūtiān cānjiā Hànyǔ Shuǐpíng Kǎoshì. | Míngnián jiǔ yuè dìdi yào qù dàxué shàngxué le. | Loại bỏ diễn giải 'kỳ thi HSK' ở bậc HSK 1, chuẩn hóa về câu thuần HSK 1. |
| 821039 | `明年` | `example_vi` | Chị gái dự định mùa thu sang năm sẽ tham gia kỳ thi HSK. | Tháng Chín sang năm em trai sẽ vào đại học học rồi. | Loại bỏ diễn giải 'kỳ thi HSK' ở bậc HSK 1, chuẩn hóa về câu thuần HSK 1. |
| 820002 | `谢谢` | `han_viet` | Tạ | Tạ tạ | 谢谢 có 2 chữ Hán phải đọc Tạ tạ (thay cho Tạ). |
| 820002 | `谢谢` | `example_zh` | 谢谢你的帮助。 | 谢谢你的苹果和热茶！ | 谢谢 có 2 chữ Hán phải đọc Tạ tạ (thay cho Tạ). |
| 820002 | `谢谢` | `example_pinyin` | Xièxie nǐ de bāngzhù. | Xièxie nǐ de píngguǒ hé rè chá! | 谢谢 có 2 chữ Hán phải đọc Tạ tạ (thay cho Tạ). |
| 820002 | `谢谢` | `example_vi` | Cảm ơn sự giúp đỡ của bạn. | Cảm ơn táo và trà nóng của bạn nhé! | 谢谢 có 2 chữ Hán phải đọc Tạ tạ (thay cho Tạ). |
| 820310 | `履行` | `han_viet` | Lữ hành | Lý hành | 履行 đọc Lý hành theo nghĩa thi hành/thực hiện (Lữ hành là 旅行). |
| 820478 | `酝酿` | `han_viet` | Uẩn nhưỡng | Uấn nhưỡng | 酝酿 sửa dấu thanh Hán–Việt Uẩn -> Uấn nhưỡng (khớp hvdic 醖='uấn'). |
| 821306 | `饿` | `han_viet` | Nga | Ngạ | 饿 sửa dấu thanh Nga -> Ngạ (Wiktionary/hvdic). |
| 821306 | `饿` | `example_zh` | 跑完五公里以后肚子饿极了，真想马上吃顿热饭。 | 今天我走了一上午路，现在很饿，真想马上去饭馆吃饭。 | 饿 sửa dấu thanh Nga -> Ngạ (Wiktionary/hvdic). |
| 821306 | `饿` | `example_pinyin` | Pǎowán wǔ gōnglǐ yǐhòu dùzi è jí le, zhēn xiǎng mǎshàng chī dùn rèfàn. | Jīntiān wǒ zǒu le yí shàngwǔ lù, xiànzài hěn è, zhēn xiǎng mǎshàng qù fànguǎn chīfàn. | 饿 sửa dấu thanh Nga -> Ngạ (Wiktionary/hvdic). |
| 821306 | `饿` | `example_vi` | Chạy xong năm cây số bụng đói cồn cào, chỉ muốn ăn ngay một bữa cơm nóng. | Hôm nay tôi đi bộ suốt cả buổi sáng, giờ đói lắm rồi, chỉ muốn vào quán ăn cơm ngay. | 饿 sửa dấu thanh Nga -> Ngạ (Wiktionary/hvdic). |
| 821384 | `街` | `han_viet` | Giai | Nhai | 街 chuẩn hóa về âm chính Nhai (như nhai đạo). |
| 821384 | `街` | `example_zh` | 这条百年老街两边保留着许多传统茶馆和手工艺小店。 | 这条老街上面有很多小饭馆，也有一家非常有名的书店。 | 街 chuẩn hóa về âm chính Nhai (như nhai đạo). |
| 821384 | `街` | `example_pinyin` | Zhè tiáo bǎinián lǎojiē liǎng biān bǎoliú zhe xǔduō chuántǒng cháguǎn hé shǒugōngyì xiǎodiàn. | Zhè tiáo lǎo jiē shàngmiàn yǒu hěn duō xiǎo fànguǎn, yě yǒu yì jiā fēicháng yǒumíng de shūdiàn. | 街 chuẩn hóa về âm chính Nhai (như nhai đạo). |
| 821384 | `街` | `example_vi` | Hai bên con phố cổ trăm năm này vẫn giữ nhiều quán trà truyền thống và tiệm thủ công nhỏ. | Trên con phố cổ này có nhiều quán cơm nhỏ và còn có một hiệu sách rất nổi tiếng. | 街 chuẩn hóa về âm chính Nhai (như nhai đạo). |
| 821390 | `姐妹` | `han_viet` | Tỷ muội | Thư muội | 姐妹 chữ 姐 đọc Thư/Tả không phải Tỷ (姊 mới đọc Tỷ), sửa Thư muội + chú thích đối chiếu ở meaning_vi. |
| 821390 | `姐妹` | `meaning_vi` | Chị em gái · chị em thân thiết | Chị em gái · chị em thân thiết (âm Hán–Việt của 姐妹 là Thư muội, dạng 姊妹 đọc Tỷ muội) | 姐妹 chữ 姐 đọc Thư/Tả không phải Tỷ (姊 mới đọc Tỷ), sửa Thư muội + chú thích đối chiếu ở meaning_vi. |
| 821390 | `姐妹` | `example_zh` | 她们姐妹俩长得非常像，声音也几乎一样。 | 她们两姐妹长得非常像，声音也几乎一样。 | 姐妹 chữ 姐 đọc Thư/Tả không phải Tỷ (姊 mới đọc Tỷ), sửa Thư muội + chú thích đối chiếu ở meaning_vi. |
| 821390 | `姐妹` | `example_pinyin` | Tāmen jiěmèi liǎ zhǎng de fēicháng xiàng, shēngyīn yě jīhū yíyàng. | Tāmen liǎng jiěmèi zhǎng de fēicháng xiàng, shēngyīn yě jīhū yíyàng. | 姐妹 chữ 姐 đọc Thư/Tả không phải Tỷ (姊 mới đọc Tỷ), sửa Thư muội + chú thích đối chiếu ở meaning_vi. |
| 821555 | `相机` | `han_viet` | Tương cơ | Tướng cơ | 相机 (chiếu tướng / xiàngjī) chữ 相 đọc Tướng cơ (khác tương trong 相信). |
| 821555 | `相机` | `example_zh` | 去西北旅游时他特意带了一台相机拍了不少风景照。 | 明天去公园玩时，记得带好相机，我们可以多照几张照片。 | 相机 (chiếu tướng / xiàngjī) chữ 相 đọc Tướng cơ (khác tương trong 相信). |
| 821555 | `相机` | `example_pinyin` | Qù xīběi lǚyóu shí tā tèyì dài le yì tái xiàngjī pāi le bù shǎo fēngjǐngzhào. | Míngtiān qù gōngyuán wán shí, jìde dài hǎo xiàngjī, wǒmen kěyǐ duō zhào jǐ zhāng zhàopiàn. | 相机 (chiếu tướng / xiàngjī) chữ 相 đọc Tướng cơ (khác tương trong 相信). |
| 821555 | `相机` | `example_vi` | Khi đi du lịch Tây Bắc anh ấy mang riêng một máy ảnh chụp rất nhiều ảnh phong cảnh. | Ngày mai đi chơi công viên nhớ mang theo máy ảnh nhé, tụi mình có thể chụp thêm mấy tấm ảnh. | 相机 (chiếu tướng / xiàngjī) chữ 相 đọc Tướng cơ (khác tương trong 相信). |
| 821570 | `需要` | `han_viet` | Tu yếu | Nhu yếu | 需要 chữ 需 đọc Nhu (Nhu yếu, khác Tu của 须). |
| 821570 | `需要` | `example_zh` | 整理一份完整的学习资料需要花费不少时间和心思。 | 学外语需要花很多时间，也需要好的学习方法。 | 需要 chữ 需 đọc Nhu (Nhu yếu, khác Tu của 须). |
| 821570 | `需要` | `example_pinyin` | Zhěnglǐ yí fèn wánzhěng de xuéxí zīliào xūyào huāfèi bù shǎo shíjiān hé xīnsi. | Xué wàiyǔ xūyào huā hěn duō shíjiān, yě xūyào hǎo de xuéxí fāngfǎ. | 需要 chữ 需 đọc Nhu (Nhu yếu, khác Tu của 须). |
| 821570 | `需要` | `example_vi` | Biên soạn một bộ tài liệu học tập hoàn chỉnh cần bỏ ra không ít thời gian và tâm huyết. | Học ngoại ngữ cần bỏ ra nhiều thời gian và cũng cần phương pháp học tốt. | 需要 chữ 需 đọc Nhu (Nhu yếu, khác Tu của 须). |
| 821579 | `页` | `han_viet` | Diệp | Hiệt | 页 sửa nhầm mặt chữ 叶/葉 (Diệp) sang Hiệt (頁). |
| 821579 | `页` | `example_zh` | 今天我们的阅读任务是从二十页看到二十八页。 | 今天的汉语作业是读课本的第三十页和第三十一页。 | 页 sửa nhầm mặt chữ 叶/葉 (Diệp) sang Hiệt (頁). |
| 821579 | `页` | `example_pinyin` | Jīntiān wǒmen de yuèdú rènwu shì cóng èrshí yè kàndào èrshíbā yè. | Jīntiān de Hànyǔ zuòyè shì dú kèběn de dì sānshí yè hé dì sānshíyī yè. | 页 sửa nhầm mặt chữ 叶/葉 (Diệp) sang Hiệt (頁). |
| 821579 | `页` | `example_vi` | Nhiệm vụ đọc hôm nay của chúng ta là đọc từ trang hai mươi đến trang hai mươi tám. | Bài tập tiếng Hán hôm nay là đọc trang ba mươi và trang ba mươi mốt trong sách giáo khoa. | 页 sửa nhầm mặt chữ 叶/葉 (Diệp) sang Hiệt (頁). |
| 821608 | `语言` | `han_viet` | Ngôn ngữ | Ngữ ngôn | 语言 đảo đúng trật tự từng chữ thành Ngữ ngôn. |
| 821608 | `语言` | `example_zh` | 掌握一门新的语言就像是打开了一扇认识世界的窗。 | 学习一种新的语言需要每天坚持听、说、读、写，不要害怕说错。 | 语言 đảo đúng trật tự từng chữ thành Ngữ ngôn. |
| 821608 | `语言` | `example_pinyin` | Zhǎngwò yì mén xīn de yǔyán jiù xiàng shì dǎkāi le yí shàn rènshi shìjiè de chuāng. | Xuéxí yì zhǒng xīn de yǔyán xūyào měitiān jiānchí tīng, shuō, dú, xiě, búyào hàipà shuōcuò. | 语言 đảo đúng trật tự từng chữ thành Ngữ ngôn. |
| 821608 | `语言` | `example_vi` | Làm chủ một ngôn ngữ mới tựa như mở ra một khung cửa sổ nhìn ra thế giới. | Học một ngôn ngữ mới cần kiên trì nghe, nói, đọc, viết mỗi ngày, đừng sợ nói sai. | 语言 đảo đúng trật tự từng chữ thành Ngữ ngôn. |
| 821626 | `照相` | `han_viet` | Chiếu tương | Chiếu tướng | 照相 (zhàoxiàng) đọc đúng âm Hán–Việt Chiếu tướng. |
| 821626 | `照相` | `example_zh` | 公园花开得这么热闹，咱们站在花坛前面一起照张相吧！ | 这里的花开得这么好看，咱们一块儿站在这里照相吧！ | 照相 (zhàoxiàng) đọc đúng âm Hán–Việt Chiếu tướng. |
| 821626 | `照相` | `example_pinyin` | Gōngyuán huā kāi de zhème rènao, zánmen zhàn zài huātán qiánmiàn yìqǐ zhào zhāng xiàng ba! | Zhèlǐ de huā kāi de zhème hǎokàn, zánmen yíkuàir zhàn zài zhèlǐ zhàoxiàng ba! | 照相 (zhàoxiàng) đọc đúng âm Hán–Việt Chiếu tướng. |
| 821626 | `照相` | `example_vi` | Hoa công viên nở rực rỡ thế này, tụi mình đứng trước bồn hoa chụp chung kiểu ảnh nhé! | Hoa ở đây nở đẹp thế này, tụi mình cùng đứng ở đây chụp ảnh nhé! | 照相 (zhàoxiàng) đọc đúng âm Hán–Việt Chiếu tướng. |

## 2. Toàn bộ 965 mục cập nhật theo cấp độ

| ID | Cấp | Từ vựng | Trường thay đổi | Before | After |
|---:|---|---|---|---|---|
| 820002 | HSK 1 | `谢谢` | `han_viet` | Tạ | Tạ tạ |
| 820002 | HSK 1 | `谢谢` | `example_zh` | 谢谢你的帮助。 | 谢谢你的苹果和热茶！ |
| 820002 | HSK 1 | `谢谢` | `example_pinyin` | Xièxie nǐ de bāngzhù. | Xièxie nǐ de píngguǒ hé rè chá! |
| 820002 | HSK 1 | `谢谢` | `example_vi` | Cảm ơn sự giúp đỡ của bạn. | Cảm ơn táo và trà nóng của bạn nhé! |
| 820003 | HSK 1 | `不客气` | `example_zh` | 不客气，这是我应该做的。 | 不客气，我们都是好朋友。 |
| 820003 | HSK 1 | `不客气` | `example_pinyin` | Bú kèqi, zhè shì wǒ yīnggāi zuò de. | Bú kèqi, wǒmen dōu shì hǎo péngyou. |
| 820003 | HSK 1 | `不客气` | `example_vi` | Đừng khách sáo, đây là việc mình nên làm. | Đừng khách sáo, chúng ta đều là bạn tốt mà. |
| 820005 | HSK 1 | `没关系` | `example_zh` | 没关系，我也刚到。 | 没关系，你明天上午再来吧。 |
| 820005 | HSK 1 | `没关系` | `example_pinyin` | Méi guānxi, wǒ yě gāng dào. | Méi guānxi, nǐ míngtiān shàngwǔ zài lái ba. |
| 820005 | HSK 1 | `没关系` | `example_vi` | Không sao đâu, mình cũng vừa mới tới. | Không sao đâu, sáng mai bạn lại tới nhé. |
| 820007 | HSK 1 | `好` | `example_zh` | 今天天气真好，我们去郊外走走吧。 | 今天天气真好，你想去哪里玩？ |
| 820007 | HSK 1 | `好` | `example_pinyin` | Jīntiān tiānqì zhēn hǎo, wǒmen qù jiāowài zǒuzou ba. | Jīntiān tiānqì zhēn hǎo, nǐ xiǎng qù nǎlǐ wán? |
| 820007 | HSK 1 | `好` | `example_vi` | Hôm nay thời tiết thật đẹp, chúng mình đi ngoại ô dạo chơi nhé. | Hôm nay thời tiết đẹp thật đấy, bạn muốn đi đâu chơi? |
| 820008 | HSK 1 | `请` | `example_zh` | 外面冷，请进屋喝杯热茶。 | 外边有点儿冷，请坐，请喝热茶！ |
| 820008 | HSK 1 | `请` | `example_pinyin` | Wàimiàn lěng, qǐng jìn wū hē bēi rè chá. | Wàibian yǒudiǎnr lěng, qǐng zuò, qǐng hē rè chá! |
| 820008 | HSK 1 | `请` | `example_vi` | Ngoài trời lạnh, mời vào nhà uống tách trà nóng. | Bên ngoài hơi lạnh, mời ngồi, mời uống trà nóng! |
| 820009 | HSK 1 | `老师` | `example_zh` | 林老师讲课很清楚，大家都喜欢听。 | 王老师真好，我们都很喜欢她。 |
| 820009 | HSK 1 | `老师` | `example_pinyin` | Lín lǎoshī jiǎngkè hěn qīngchu, dàjiā dōu xǐhuan tīng. | Wáng lǎoshī zhēn hǎo, wǒmen dōu hěn xǐhuan tā. |
| 820009 | HSK 1 | `老师` | `example_vi` | Cô Lâm giảng bài rất dễ hiểu, mọi người đều thích nghe. | Cô Vương thật tốt, chúng tôi ai cũng rất quý cô ấy. |
| 820010 | HSK 1 | `学生` | `example_zh` | 班里的每位学生都很认真完成作业。 | 今天上午学校里有很多学生。 |
| 820010 | HSK 1 | `学生` | `example_pinyin` | Bān lǐ de měi wèi xuéshēng dōu hěn rènzhēn wánchéng zuòyè. | Jīntiān shàngwǔ xuéxiào lǐ yǒu hěn duō xuéshēng. |
| 820010 | HSK 1 | `学生` | `example_vi` | Mỗi học viên trong lớp đều làm bài tập rất nghiêm túc. | Sáng nay trong trường học có rất nhiều học sinh. |
| 820011 | HSK 1 | `中国` | `example_zh` | 明年夏天我想去中国旅游几天。 | 明年我想和朋友去中国玩。 |
| 820011 | HSK 1 | `中国` | `example_pinyin` | Míngnián xiàtiān wǒ xiǎng qù Zhōngguó lǚyóu jǐ tiān. | Míngnián wǒ xiǎng hé péngyou qù Zhōngguó wán. |
| 820011 | HSK 1 | `中国` | `example_vi` | Mùa hè năm sau tôi muốn sang Trung Quốc du lịch vài ngày. | Sang năm tôi muốn đi Trung Quốc chơi cùng bạn. |
| 820013 | HSK 1 | `学习` | `example_zh` | 无论多忙，每天都要抽出时间学习。 | 我现在在大学学习汉语。 |
| 820013 | HSK 1 | `学习` | `example_pinyin` | Wúlùn duō máng, měitiān dōu yào chōuchū shíjiān xuéxí. | Wǒ xiànzài zài dàxué xuéxí Hànyǔ. |
| 820013 | HSK 1 | `学习` | `example_vi` | Dù bận thế nào, mỗi ngày cũng nên dành thời gian để học tập. | Hiện tại tôi đang học tiếng Hán ở trường đại học. |
| 820014 | HSK 1 | `汉语` | `example_zh` | 我觉得汉语的声调很有意思。 | 我非常喜欢学习汉语，也会写汉字。 |
| 820014 | HSK 1 | `汉语` | `example_pinyin` | Wǒ juéde Hànyǔ de shēngdiào hěn yǒu yìsi. | Wǒ fēicháng xǐhuan xuéxí Hànyǔ, yě huì xiě Hànzì. |
| 820014 | HSK 1 | `汉语` | `example_vi` | Mình thấy thanh điệu tiếng Hán rất thú vị. | Mình cực kỳ thích học tiếng Hán và cũng biết viết chữ Hán nữa. |
| 820015 | HSK 1 | `朋友` | `example_zh` | 我有一个住得很近的好朋友。 | 他是我的好朋友，我们都在这里上学。 |
| 820015 | HSK 1 | `朋友` | `example_pinyin` | Wǒ yǒu yí gè zhù de hěn jìn de hǎo péngyou. | Tā shì wǒ de hǎo péngyou, wǒmen dōu zài zhèlǐ shàngxué. |
| 820015 | HSK 1 | `朋友` | `example_vi` | Tôi có một người bạn thân ở rất gần nhà. | Cậu ấy là bạn thân của mình, tụi mình đều đi học ở đây. |
| 820016 | HSK 1 | `高兴` | `example_zh` | 听到弟弟考上大学的消息，全家人特别高兴。 | 今天能认识你们，我非常高兴！ |
| 820016 | HSK 1 | `高兴` | `example_pinyin` | Tīngdào dìdi kǎoshàng dàxué de xiāoxi, quánjiā rén tèbié gāoxìng. | Jīntiān néng rènshi nǐmen, wǒ fēicháng gāoxìng! |
| 820016 | HSK 1 | `高兴` | `example_vi` | Nghe tin em trai đỗ đại học, cả nhà vui mừng khôn xiết. | Hôm nay được quen biết các bạn, mình rất vui! |
| 820017 | HSK 1 | `认识` | `example_zh` | 我是去年在北京认识他的。 | 我是去年认识王老师的。 |
| 820017 | HSK 1 | `认识` | `example_pinyin` | Wǒ shì qùnián zài Běijīng rènshi tā de. | Wǒ shì qùnián rènshi Wáng lǎoshī de. |
| 820017 | HSK 1 | `认识` | `example_vi` | Tôi quen anh ấy ở Bắc Kinh vào năm ngoái. | Tôi quen thầy Vương vào năm ngoái. |
| 820018 | HSK 1 | `很` | `example_zh` | 秋天公园里的树叶很漂亮。 | 这个商店的苹果很大，也很好吃。 |
| 820018 | HSK 1 | `很` | `example_pinyin` | Qiūtiān gōngyuán lǐ de shùyè hěn piàoliang. | Zhège shāngdiàn de píngguǒ hěn dà, yě hěn hǎochī. |
| 820018 | HSK 1 | `很` | `example_vi` | Mùa thu lá cây trong công viên rất đẹp. | Táo ở cửa hàng này rất to, lại còn rất ngon nữa. |
| 820021 | HSK 1 | `什么` | `example_zh` | 你周末通常喜欢做什么运动？ | 明天上午你想吃什么早饭？ |
| 820021 | HSK 1 | `什么` | `example_pinyin` | Nǐ zhōumò tōngcháng xǐhuan zuò shénme yùndòng? | Míngtiān shàngwǔ nǐ xiǎng chī shénme zǎofàn? |
| 820021 | HSK 1 | `什么` | `example_vi` | Cuối tuần bạn thường thích chơi môn thể thao gì? | Sáng mai bạn muốn ăn bữa sáng gì? |
| 820022 | HSK 1 | `名字` | `example_zh` | 请问您贵姓，怎么写您的名字？ | 我叫李小兰，请问您叫什么名字？ |
| 820022 | HSK 1 | `名字` | `example_pinyin` | Qǐngwèn nín guìxìng, zěnme xiě nín de míngzi? | Wǒ jiào Lǐ Xiǎolán, qǐngwèn nín jiào shénme míngzi? |
| 820022 | HSK 1 | `名字` | `example_vi` | Xin hỏi quý danh của ngài, tên ngài viết thế nào ạ? | Tôi tên là Lý Tiểu Lan, xin hỏi ngài tên là gì ạ? |
| 820023 | HSK 1 | `爸爸` | `example_zh` | 爸爸每天早上七点半开车去上班。 | 爸爸上午八点开车去公司上班。 |
| 820023 | HSK 1 | `爸爸` | `example_pinyin` | Bàba měitiān zǎoshang qī diǎn bàn kāichē qù shàngbān. | Bàba shàngwǔ bā diǎn kāichē qù gōngsī shàngbān. |
| 820023 | HSK 1 | `爸爸` | `example_vi` | Bố mỗi sáng bảy giờ rưỡi lái xe đi làm. | Bố lái xe đến công ty làm việc lúc tám giờ sáng. |
| 820024 | HSK 1 | `妈妈` | `example_zh` | 妈妈做的饺子又香又好吃。 | 妈妈做的菜非常好吃，我们都爱吃。 |
| 820024 | HSK 1 | `妈妈` | `example_pinyin` | Māma zuò de jiǎozi yòu xiāng yòu hǎochī. | Māma zuò de cài fēicháng hǎochī, wǒmen dōu ài chī. |
| 820024 | HSK 1 | `妈妈` | `example_vi` | Sủi cảo mẹ làm vừa thơm vừa ngon. | Món mẹ nấu rất ngon, chúng tôi ai cũng thích ăn. |
| 820025 | HSK 1 | `哪` | `example_zh` | 你要买哪本书，左边这本还是右边那本？ | 这两个杯子都很漂亮，你要买哪个？ |
| 820025 | HSK 1 | `哪` | `example_pinyin` | Nǐ yào mǎi nǎ běn shū, zuǒbiān zhè běn háishi yòubiān nà běn? | Zhè liǎng gè bēizi dōu hěn piàoliang, nǐ yào mǎi nǎge? |
| 820025 | HSK 1 | `哪` | `example_vi` | Bạn định mua cuốn sách nào, cuốn bên trái hay cuốn bên phải? | Hai chiếc cốc này đều rất đẹp, bạn muốn mua cái nào? |
| 820026 | HSK 1 | `喝` | `example_zh` | 爷爷每天上午都喜欢泡一壶热茶慢慢喝。 | 爸爸爱喝茶，哥哥爱喝牛奶。 |
| 820026 | HSK 1 | `喝` | `example_pinyin` | Yéye měitiān shàngwǔ dōu xǐhuan pào yì hú rè chá mànmàn hē. | Bàba ài hē chá, gēge ài hē niúnǎi. |
| 820026 | HSK 1 | `喝` | `example_vi` | Sáng nào ông nội cũng thích pha một ấm trà nóng uống từ từ. | Bố thích uống trà, còn anh trai thích uống sữa bò. |
| 820027 | HSK 1 | `茶` | `example_zh` | 请问您要喝绿茶还是红茶？ | 请问，这里有热茶吗？我想喝一点儿。 |
| 820027 | HSK 1 | `茶` | `example_pinyin` | Qǐngwèn nín yào hē lǜchá háishi hóngchá? | Qǐngwèn, zhèlǐ yǒu rè chá ma? Wǒ xiǎng hē yìdiǎnr. |
| 820027 | HSK 1 | `茶` | `example_vi` | Xin hỏi ngài muốn dùng trà xanh hay hồng trà ạ? | Xin hỏi ở đây có trà nóng không ạ? Tôi muốn uống một chút. |
| 820028 | HSK 1 | `吃` | `example_zh` | 你午饭想吃米饭还是想吃面条儿？ | 今天中午我想在家吃米饭和菜。 |
| 820028 | HSK 1 | `吃` | `example_pinyin` | Nǐ wǔfàn xiǎng chī mǐfàn háishi xiǎng chī miàntiáor? | Jīntiān zhōngwǔ wǒ xiǎng zài jiā chī mǐfàn hé cài. |
| 820028 | HSK 1 | `吃` | `example_vi` | Bữa trưa bạn muốn ăn cơm hay muốn ăn mì? | Trưa nay mình muốn ăn cơm và rau ở nhà. |
| 820029 | HSK 1 | `米饭` | `example_zh` | 我吃了一大碗米饭和两个菜。 | 今天中午我们吃米饭和鸡蛋。 |
| 820029 | HSK 1 | `米饭` | `example_pinyin` | Wǒ chī le yí dà wǎn mǐfàn hé liǎng gè cài. | Jīntiān zhōngwǔ wǒmen chī mǐfàn hé jīdàn. |
| 820029 | HSK 1 | `米饭` | `example_vi` | Mình đã ăn một bát cơm to và hai món đồ ăn. | Trưa nay chúng tôi ăn cơm với trứng gà. |
| 820030 | HSK 1 | `钱` | `example_zh` | 出门买东西记得带一点儿零钱或手机。 | 请问，这本书要多少钱？ |
| 820030 | HSK 1 | `钱` | `example_pinyin` | Chūmén mǎi dōngxi jìde dài yìdiǎnr língqián huò shǒujī. | Qǐngwèn, zhè běn shū yào duōshao qián? |
| 820030 | HSK 1 | `钱` | `example_vi` | Ra ngoài mua đồ nhớ mang theo ít tiền lẻ hoặc điện thoại nhé. | Xin hỏi quyển sách này giá bao nhiêu tiền ạ? |
| 820031 | HSK 1 | `买` | `example_zh` | 妈妈周末带我去买了一双新球鞋。 | 今天下午妈妈要去超市买水果。 |
| 820031 | HSK 1 | `买` | `example_pinyin` | Māma zhōumò dài wǒ qù mǎi le yì shuāng xīn qiúxié. | Jīntiān xiàwǔ māma yào qù chāoshì mǎi shuǐguǒ. |
| 820031 | HSK 1 | `买` | `example_vi` | Cuối tuần mẹ dẫn mình đi mua một đôi giày thể thao mới. | Chiều nay mẹ định đi siêu thị mua trái cây. |
| 820032 | HSK 1 | `多少` | `example_zh` | 从学校到机场坐出租车大概要多少钱？ | 买这些水果和菜要多少钱？ |
| 820032 | HSK 1 | `多少` | `example_pinyin` | Cóng xuéxiào dào jīchǎng zuò chūzūchē dàgài yào duōshao qián? | Mǎi zhèxiē shuǐguǒ hé cài yào duōshao qián? |
| 820032 | HSK 1 | `多少` | `example_vi` | Từ trường ra sân bay đi taxi mất khoảng bao nhiêu tiền? | Mua chỗ hoa quả và rau này hết bao nhiêu tiền vậy? |
| 820033 | HSK 1 | `块` | `example_zh` | 这些新鲜菜一共三十五块钱。 | 这个新杯子二十五块钱，非常便宜。 |
| 820033 | HSK 1 | `块` | `example_pinyin` | Zhèxiē xīnxiān cài yígòng sānshíwǔ kuài qián. | Zhège xīn bēizi èrshíwǔ kuài qián, fēicháng piányi. |
| 820033 | HSK 1 | `块` | `example_vi` | Chỗ rau tươi này tổng cộng ba mươi lăm tệ. | Chiếc cốc mới này hai mươi lăm tệ, rất rẻ. |
| 820034 | HSK 1 | `水` | `example_zh` | 爬山的时候别忘了多带两瓶水。 | 天气很热，请多喝一点儿水吧。 |
| 820034 | HSK 1 | `水` | `example_pinyin` | Páshān de shíhou bié wàng le duō dài liǎng píng shuǐ. | Tiānqì hěn rè, qǐng duō hē yìdiǎnr shuǐ ba. |
| 820034 | HSK 1 | `水` | `example_vi` | Khi leo núi đừng quên mang theo thêm hai chai nước. | Trời nóng lắm, hãy uống thêm một chút nước đi nhé. |
| 820035 | HSK 1 | `苹果` | `example_zh` | 这个红苹果又脆又甜，真好吃！ | 桌子上有一个大苹果，你想吃吗？ |
| 820035 | HSK 1 | `苹果` | `example_pinyin` | Zhège hóng píngguǒ yòu cuì yòu tián, zhēn hǎochī! | Zhuōzi shàng yǒu yí gè dà píngguǒ, nǐ xiǎng chī ma? |
| 820035 | HSK 1 | `苹果` | `example_vi` | Quả táo đỏ này vừa giòn vừa ngọt, ngon thật đấy! | Trên bàn có một quả táo to, bạn có muốn ăn không? |
| 820036 | HSK 1 | `家` | `example_zh` | 我家附近新开了一家小书店。 | 星期天我们一家人都在家吃午饭。 |
| 820036 | HSK 1 | `家` | `example_pinyin` | Wǒ jiā fùjìn xīn kāi le yì jiā xiǎo shūdiàn. | Xīngqītiān wǒmen yì jiā rén dōu zài jiā chī wǔfàn. |
| 820036 | HSK 1 | `家` | `example_vi` | Gần nhà tôi mới mở một hiệu sách nhỏ. | Chủ nhật cả gia đình tôi đều ở nhà ăn bữa trưa. |
| 820037 | HSK 1 | `有` | `example_zh` | 书桌抽屉里有一把备用钥匙。 | 我的房间里有一个大桌子和两个小椅子。 |
| 820037 | HSK 1 | `有` | `example_pinyin` | Shūzhuō chōuti lǐ yǒu yì bǎ bèiyòng yàoshi. | Wǒ de fángjiān lǐ yǒu yí gè dà zhuōzi hé liǎng gè xiǎo yǐzi. |
| 820037 | HSK 1 | `有` | `example_vi` | Trong ngăn kéo bàn học có một chiếc chìa khóa dự phòng. | Trong phòng tôi có một chiếc bàn lớn và hai chiếc ghế nhỏ. |
| 820038 | HSK 1 | `书` | `example_zh` | 周末我经常在阳台看一两个小时书。 | 我非常喜欢看书，书店里的新书真多。 |
| 820038 | HSK 1 | `书` | `example_pinyin` | Zhōumò wǒ jīngcháng zài yángtái kàn yì liǎng gè xiǎoshí shū. | Wǒ fēicháng xǐhuan kànshū, shūdiàn lǐ de xīn shū zhēn duō. |
| 820038 | HSK 1 | `书` | `example_vi` | Cuối tuần mình hay ngồi ngoài ban công đọc sách một hai tiếng. | Tôi rất thích đọc sách, sách mới trong hiệu sách nhiều thật đấy. |
| 820043 | HSK 1 | `我` | `example_zh` | 我是一名大学生，正在学汉语。 | 我是小学生，我妹妹也是小学生。 |
| 820043 | HSK 1 | `我` | `example_pinyin` | Wǒ shì yì míng dàxuéshēng, zhèngzài xué Hànyǔ. | Wǒ shì xiǎoxuéshēng, wǒ mèimei yě shì xiǎoxuéshēng. |
| 820043 | HSK 1 | `我` | `example_vi` | Tôi là sinh viên đại học, đang học tiếng Trung. | Mình là học sinh tiểu học, em gái mình cũng là học sinh tiểu học. |
| 820046 | HSK 1 | `是` | `example_zh` | 她是新来的实习医生，性格很温柔。 | 张医生是我爸爸的好朋友。 |
| 820046 | HSK 1 | `是` | `example_pinyin` | Tā shì xīn lái de shíxí yīshēng, xìnggé hěn wēnróu. | Zhāng yīshēng shì wǒ bàba de hǎo péngyou. |
| 820046 | HSK 1 | `是` | `example_vi` | Cô ấy là bác sĩ thực tập mới đến, tính tình rất dịu dàng. | Bác sĩ Trương là bạn tốt của bố tôi. |
| 820048 | HSK 1 | `你` | `example_zh` | 你今天晚上有时间吗？ | 你今天晚上有时间来看电影吗？ |
| 820048 | HSK 1 | `你` | `example_pinyin` | Nǐ jīntiān wǎnshang yǒu shíjiān ma? | Nǐ jīntiān wǎnshang yǒu shíjiān lái kàn diànyǐng ma? |
| 820048 | HSK 1 | `你` | `example_vi` | Tối nay bạn có thời gian không? | Tối nay bạn có thời gian tới xem phim không? |
| 820050 | HSK 1 | `个` | `example_zh` | 我每天吃一个苹果，身体很健康。 | 我昨天买了一个新手机。 |
| 820050 | HSK 1 | `个` | `example_pinyin` | Wǒ měitiān chī yí gè píngguǒ, shēntǐ hěn jiànkāng. | Wǒ zuótiān mǎi le yí gè xīn shǒujī. |
| 820050 | HSK 1 | `个` | `example_vi` | Mỗi ngày tôi ăn một quả táo, cơ thể rất khỏe mạnh. | Hôm qua tôi đã mua một chiếc điện thoại mới. |
| 820053 | HSK 1 | `女儿` | `example_zh` | 她的女儿每天都认真练习写汉字。 | 她的女儿今年七岁，非常漂亮。 |
| 820053 | HSK 1 | `女儿` | `example_pinyin` | Tā de nǚ'ér měitiān dōu rènzhēn liànxí xiě Hànzì. | Tā de nǚ'ér jīnnián qī suì, fēicháng piàoliang. |
| 820053 | HSK 1 | `女儿` | `example_vi` | Con gái cô ấy ngày nào cũng chăm chỉ luyện viết chữ Hán. | Con gái cô ấy năm nay bảy tuổi, rất xinh xắn. |
| 820055 | HSK 1 | `妹妹` | `example_zh` | 妹妹很喜欢吃红苹果。 | 妹妹很喜欢喝牛奶，不爱喝茶。 |
| 820055 | HSK 1 | `妹妹` | `example_pinyin` | Mèimei hěn xǐhuan chī hóng píngguǒ. | Mèimei hěn xǐhuan hē niúnǎi, bú ài hē chá. |
| 820055 | HSK 1 | `妹妹` | `example_vi` | Em gái rất thích ăn táo đỏ. | Em gái rất thích uống sữa bò, không thích uống trà. |
| 820058 | HSK 1 | `哥哥` | `example_zh` | 我哥哥比我大三岁，喜欢踢足球。 | 哥哥今年二十岁，在大学读书。 |
| 820058 | HSK 1 | `哥哥` | `example_pinyin` | Wǒ gēge bǐ wǒ dà sān suì, xǐhuan tī zúqiú. | Gēge jīnnián èrshí suì, zài dàxué dúshū. |
| 820058 | HSK 1 | `哥哥` | `example_vi` | Anh trai tôi hơn tôi ba tuổi, thích đá bóng. | Anh trai năm nay hai mươi tuổi, đang học đại học. |
| 820062 | HSK 1 | `时候` | `example_zh` | 你什么时候有空来我家喝茶聊天儿？ | 你什么时候来我家吃饭？ |
| 820062 | HSK 1 | `时候` | `example_pinyin` | Nǐ shénme shíhou yǒukòng lái wǒ jiā hē chá liáotiānr? | Nǐ shénme shíhou lái wǒ jiā chīfàn? |
| 820062 | HSK 1 | `时候` | `example_vi` | Bao giờ bạn rảnh ghé nhà mình uống trà trò chuyện? | Khi nào bạn tới nhà mình ăn cơm? |
| 820063 | HSK 1 | `下午` | `example_zh` | 今天下午没有课，我们去图书馆写作业吧。 | 今天下午两点半我们有汉语课。 |
| 820063 | HSK 1 | `下午` | `example_pinyin` | Jīntiān xiàwǔ méiyǒu kè, wǒmen qù túshūguǎn xiě zuòyè ba. | Jīntiān xiàwǔ liǎng diǎn bàn wǒmen yǒu Hànyǔ kè. |
| 820063 | HSK 1 | `下午` | `example_vi` | Chiều nay không có tiết, tụi mình qua thư viện làm bài tập nhé. | Hai giờ rưỡi chiều nay chúng tôi có tiết tiếng Hán. |
| 820064 | HSK 1 | `中午` | `example_zh` | 中午太阳太大，你不要在外面走太久。 | 今天中午我们不去饭店，在家吃饭吧。 |
| 820064 | HSK 1 | `中午` | `example_pinyin` | Zhōngwǔ tàiyáng tài dà, nǐ búyào zài wàimiàn zǒu tài jiǔ. | Jīntiān zhōngwǔ wǒmen bú qù fàndiàn, zài jiā chīfàn ba. |
| 820064 | HSK 1 | `中午` | `example_vi` | Buổi trưa nắng to lắm, bạn đừng đi ngoài trời lâu quá. | Trưa nay chúng mình không ra nhà hàng đâu, ăn cơm ở nhà nhé. |
| 820065 | HSK 1 | `上午` | `example_zh` | 明天上午九点我们在办公室开会。 | 明天上午九点我去学校找王老师。 |
| 820065 | HSK 1 | `上午` | `example_pinyin` | Míngtiān shàngwǔ jiǔ diǎn wǒmen zài bàngōngshì kāihuì. | Míngtiān shàngwǔ jiǔ diǎn wǒ qù xuéxiào zhǎo Wáng lǎoshī. |
| 820065 | HSK 1 | `上午` | `example_vi` | Chín giờ sáng mai chúng ta họp ở văn phòng. | Chín giờ sáng mai tôi đến trường tìm thầy Vương. |
| 820066 | HSK 1 | `星期` | `example_zh` | 下个星期一上午我们有一节听力课。 | 下个星期我非常忙，没有时间看电影。 |
| 820066 | HSK 1 | `星期` | `example_pinyin` | Xià gè xīngqīyī shàngwǔ wǒmen yǒu yì jié tīnglì kè. | Xià gè xīngqī wǒ fēicháng máng, méiyǒu shíjiān kàn diànyǐng. |
| 820066 | HSK 1 | `星期` | `example_vi` | Sáng thứ Hai tuần tới chúng tôi có một tiết nghe. | Tuần sau tôi rất bận, không có thời gian đi xem phim. |
| 820067 | HSK 1 | `号` | `example_zh` | 请问今天是几月几号？我忘了看日历。 | 今天是九月十号，也是星期三。 |
| 820067 | HSK 1 | `号` | `example_pinyin` | Qǐngwèn jīntiān shì jǐ yuè jǐ hào? Wǒ wàng le kàn rìlì. | Jīntiān shì jiǔ yuè shí hào, yě shì xīngqīsān. |
| 820067 | HSK 1 | `号` | `example_vi` | Cho hỏi hôm nay là ngày mấy tháng mấy vậy? Mình quên xem lịch rồi. | Hôm nay là ngày 10 tháng 9, cũng là thứ Tư. |
| 820068 | HSK 1 | `月` | `example_zh` | 九月开学以后，学校图书馆人很多。 | 九月学校开课了，同学们都很高兴。 |
| 820068 | HSK 1 | `月` | `example_pinyin` | Jiǔ yuè kāixué yǐhòu, xuéxiào túshūguǎn rén hěn duō. | Jiǔ yuè xuéxiào kāikè le, tóngxuémen dōu hěn gāoxìng. |
| 820068 | HSK 1 | `月` | `example_vi` | Sau khi khai giảng tháng Chín, thư viện trường rất đông người. | Tháng Chín trường mở lớp rồi, các bạn học đều rất vui. |
| 820069 | HSK 1 | `年` | `example_zh` | 我在越南学习中文已经两年了。 | 我在中国学习汉语一年了。 |
| 820069 | HSK 1 | `年` | `example_pinyin` | Wǒ zài Yuènán xuéxí Zhōngwén yǐjīng liǎng nián le. | Wǒ zài Zhōngguó xuéxí Hànyǔ yì nián le. |
| 820069 | HSK 1 | `年` | `example_vi` | Tôi đã học tiếng Trung ở Việt Nam được hai năm rồi. | Tôi đã học tiếng Hán ở Trung Quốc được một năm rồi. |
| 820070 | HSK 1 | `昨天` | `example_zh` | 昨天下了一下午雨，空气凉快多了。 | 昨天下了一下午雨，今天天气真好。 |
| 820070 | HSK 1 | `昨天` | `example_pinyin` | Zuótiān xià le yí xiàwǔ yǔ, kōngqì liángkuai duō le. | Zuótiān xià le yí xiàwǔ yǔ, jīntiān tiānqì zhēn hǎo. |
| 820070 | HSK 1 | `昨天` | `example_vi` | Hôm qua mưa suốt cả buổi chiều, không khí mát mẻ hẳn ra. | Hôm qua mưa suốt cả buổi chiều, hôm nay thời tiết đẹp thật đấy. |
| 820071 | HSK 1 | `明天` | `example_zh` | 明天早上八点我们在学校大门口见面。 | 明天早上七点半我去上学。 |
| 820071 | HSK 1 | `明天` | `example_pinyin` | Míngtiān zǎoshang bā diǎn wǒmen zài xuéxiào dàménkǒu jiànmiàn. | Míngtiān zǎoshang qī diǎn bàn wǒ qù shàngxué. |
| 820071 | HSK 1 | `明天` | `example_vi` | Tám giờ sáng mai chúng ta gặp nhau ở cổng chính trường học nhé. | Bảy giờ rưỡi sáng mai tôi đi học. |
| 820072 | HSK 1 | `今天` | `example_zh` | 今天的生词我差不多都记住了。 | 今天我学会了写八个汉字。 |
| 820072 | HSK 1 | `今天` | `example_pinyin` | Jīntiān de shēngcí wǒ chàbuduō dōu jìzhù le. | Jīntiān wǒ xuéhuì le xiě bā gè Hànzì. |
| 820072 | HSK 1 | `今天` | `example_vi` | Từ mới hôm nay tôi gần như đã nhớ hết rồi. | Hôm nay mình đã học biết viết tám chữ Hán rồi. |
| 820073 | HSK 1 | `分` | `example_zh` | 现在差五分十二点，快到午饭时间了。 | 现在是九点十五分，我们去上课吧。 |
| 820073 | HSK 1 | `分` | `example_pinyin` | Xiànzài chà wǔ fēn shí'èr diǎn, kuài dào wǔfàn shíjiān le. | Xiànzài shì jiǔ diǎn shíwǔ fēn, wǒmen qù shàngkè ba. |
| 820073 | HSK 1 | `分` | `example_vi` | Bây giờ mười hai giờ kém năm, sắp đến giờ ăn trưa rồi. | Bây giờ là chín giờ mười lăm phút, chúng ta đi vào học thôi. |
| 820074 | HSK 1 | `点` | `example_zh` | 现在几点了？我九点一刻要去医院。 | 现在几点了？我十点要去医院。 |
| 820074 | HSK 1 | `点` | `example_pinyin` | Xiànzài jǐ diǎn le? Wǒ jiǔ diǎn yí kè yào qù yīyuàn. | Xiànzài jǐ diǎn le? Wǒ shí diǎn yào qù yīyuàn. |
| 820074 | HSK 1 | `点` | `example_vi` | Bây giờ mấy giờ rồi? Chín giờ mười lăm tôi phải tới bệnh viện. | Bây giờ mấy giờ rồi? Mười giờ tôi phải tới bệnh viện. |
| 820075 | HSK 1 | `现在` | `example_zh` | 现在不早了，你早点儿回去休息吧。 | 现在不早了，我回家休息了。 |
| 820075 | HSK 1 | `现在` | `example_pinyin` | Xiànzài bù zǎo le, nǐ zǎodiǎnr huíqù xiūxi ba. | Xiànzài bù zǎo le, wǒ huíjiā xiūxi le. |
| 820075 | HSK 1 | `现在` | `example_vi` | Bây giờ muộn rồi, bạn về nghỉ ngơi sớm đi nhé. | Bây giờ muộn rồi, mình về nhà nghỉ ngơi đây. |
| 820077 | HSK 1 | `想` | `example_zh` | 放假以后，我最想做的事情就是回家看父母。 | 明天是星期天，我想在家读书和听歌。 |
| 820077 | HSK 1 | `想` | `example_pinyin` | Fàngjià yǐhòu, wǒ zuì xiǎng zuò de shìqing jiùshì huíjiā kàn fùmǔ. | Míngtiān shì xīngqītiān, wǒ xiǎng zài jiā dúshū hé tīng gē. |
| 820077 | HSK 1 | `想` | `example_vi` | Sau kỳ nghỉ, việc mình muốn làm nhất chính là về nhà thăm bố mẹ. | Ngày mai là Chủ nhật, mình muốn ở nhà đọc sách và nghe nhạc. |
| 820078 | HSK 1 | `喜欢` | `example_zh` | 妹妹非常喜欢小动物，家里养了一只小狗。 | 妹妹非常喜欢小猫，我也很喜欢。 |
| 820078 | HSK 1 | `喜欢` | `example_pinyin` | Mèimei fēicháng xǐhuan xiǎo dòngwù, jiā lǐ yǎng le yì zhī xiǎo gǒu. | Mèimei fēicháng xǐhuan xiǎo māo, wǒ yě hěn xǐhuan. |
| 820078 | HSK 1 | `喜欢` | `example_vi` | Em gái rất thích động vật nhỏ, trong nhà nuôi một chú cún con. | Em gái rất thích mèo con, mình cũng rất thích. |
| 820082 | HSK 1 | `菜` | `example_zh` | 今天超市的蔬菜非常新鲜，你多买点儿菜吧。 | 这个商店的水果和菜都很便宜。 |
| 820082 | HSK 1 | `菜` | `example_pinyin` | Jīntiān chāoshì de shūcài fēicháng xīnxiān, nǐ duō mǎi diǎnr cài ba. | Zhège shāngdiàn de shuǐguǒ hé cài dōu hěn piányi. |
| 820082 | HSK 1 | `菜` | `example_vi` | Hôm nay rau ở siêu thị tươi lắm, bạn mua thêm ít rau đi. | Hoa quả và rau ở cửa hàng này đều rất rẻ. |
| 820089 | HSK 1 | `里` | `example_zh` | 书包里装着铅笔、笔记本和一瓶水。 | 房间里有桌子，也有椅子。 |
| 820089 | HSK 1 | `里` | `example_pinyin` | Shūbāo lǐ zhuāngzhe qiānbǐ, bǐjìběn hé yì píng shuǐ. | Fángjiān lǐ yǒu zhuōzi, yě yǒu yǐzi. |
| 820089 | HSK 1 | `里` | `example_vi` | Trong cặp sách có bút chì, sổ tay và một chai nước. | Trong phòng có bàn và cũng có cả ghế nữa. |
| 820090 | HSK 1 | `后` | `example_zh` | 图书馆后是一个很安静的小花园。 | 下午两点后我在家里学习汉语。 |
| 820090 | HSK 1 | `后` | `example_pinyin` | Túshūguǎn hòu shì yí gè hěn ānjìng de xiǎo huāyuán. | Xiàwǔ liǎng diǎn hòu wǒ zài jiālǐ xuéxí Hànyǔ. |
| 820090 | HSK 1 | `后` | `example_vi` | Phía sau thư viện là một khu vườn nhỏ rất yên tĩnh. | Sau hai giờ chiều tôi học tiếng Hán ở nhà. |
| 820091 | HSK 1 | `前` | `example_zh` | 教学楼前种了一排高大的树。 | 学校前边是一家很大很好的书店。 |
| 820091 | HSK 1 | `前` | `example_pinyin` | Jiàoxuélóu qián zhòng le yì pái gāodà de shù. | Xuéxiào qiánbian shì yì jiā hěn dà hěn hǎo de shūdiàn. |
| 820091 | HSK 1 | `前` | `example_vi` | Trước tòa nhà giảng đường có trồng một hàng cây cao lớn. | Phía trước trường học là một hiệu sách rất to và rất hay. |
| 820092 | HSK 1 | `哪儿` | `example_zh` | 明天上午你打算去哪儿玩儿？ | 明天上午你想去哪儿玩？ |
| 820092 | HSK 1 | `哪儿` | `example_pinyin` | Míngtiān shàngwǔ nǐ dǎsuàn qù nǎr wánr? | Míngtiān shàngwǔ nǐ xiǎng qù nǎr wán? |
| 820092 | HSK 1 | `哪儿` | `example_vi` | Sáng mai bạn định đi đâu chơi? | Sáng mai bạn muốn đi đâu chơi? |
| 820093 | HSK 1 | `来` | `example_zh` | 欢迎你随时来我家做客。 | 明天下午请你们来我家喝茶吧！ |
| 820093 | HSK 1 | `来` | `example_pinyin` | Huānyíng nǐ suíshí lái wǒ jiā zuòkè. | Míngtiān xiàwǔ qǐng nǐmen lái wǒ jiā hē chá ba! |
| 820093 | HSK 1 | `来` | `example_vi` | Hoan nghênh bạn bất cứ lúc nào cũng có thể tới nhà mình chơi. | Chiều mai mời các bạn tới nhà mình uống trà nhé! |
| 820094 | HSK 1 | `去` | `example_zh` | 下个月我想去北方看看朋友。 | 今天上午我去超市买了一些苹果和牛奶。 |
| 820094 | HSK 1 | `去` | `example_pinyin` | Xià gè yuè wǒ xiǎng qù běifāng kànkan péngyou. | Jīntiān shàngwǔ wǒ qù chāoshì mǎi le yìxiē píngguǒ hé niúnǎi. |
| 820094 | HSK 1 | `去` | `example_vi` | Tháng sau tôi muốn ra miền Bắc thăm bạn bè. | Sáng nay tôi ra siêu thị mua một ít táo và sữa bò. |
| 820096 | HSK 1 | `商店` | `example_zh` | 那条街上有好几家很有特色的商店。 | 这家小商店里的东西非常多，也很便宜。 |
| 820096 | HSK 1 | `商店` | `example_pinyin` | Nà tiáo jiē shàng yǒu hǎo jǐ jiā hěn yǒu tèsè de shāngdiàn. | Zhè jiā xiǎo shāngdiàn lǐ de dōngxi fēicháng duō, yě hěn piányi. |
| 820096 | HSK 1 | `商店` | `example_vi` | Trên con phố kia có mấy cửa hàng rất đặc sắc. | Đồ trong cửa hàng nhỏ này rất nhiều mà lại rất rẻ. |
| 820097 | HSK 2 | `饭馆` | `example_zh` | 学校南门外那家小饭馆的牛肉面特别地道。 | 学校前面那家小饭馆的菜很便宜，也很好吃。 |
| 820097 | HSK 2 | `饭馆` | `example_pinyin` | Xuéxiào nánmén wài nà jiā xiǎo fànguǎn de niúròumiàn tèbié dìdào. | Xuéxiào qiánmiàn nà jiā xiǎo fànguǎn de cài hěn piányi, yě hěn hǎochī. |
| 820097 | HSK 2 | `饭馆` | `example_vi` | Món mì bò ở quán ăn nhỏ ngoài cổng nam trường ngon chuẩn vị lắm. | Món ăn ở quán cơm nhỏ phía trước trường rất rẻ mà lại rất ngon. |
| 820098 | HSK 1 | `医生` | `example_zh` | 医生叮嘱我按时吃药，少吃辛辣的食物。 | 李医生今天上午在医院看病，下午休息。 |
| 820098 | HSK 1 | `医生` | `example_pinyin` | Yīshēng dīngzhǔ wǒ ànshí chīyào, shǎo chī xīnlà de shíwù. | Lǐ yīshēng jīntiān shàngwǔ zài yīyuàn kànbìng, xiàwǔ xiūxi. |
| 820098 | HSK 1 | `医生` | `example_vi` | Bác sĩ dặn tôi uống thuốc đúng giờ, hạn chế ăn đồ cay nóng. | Bác sĩ Lý sáng nay khám bệnh ở bệnh viện, chiều nghỉ ngơi. |
| 820099 | HSK 1 | `医院` | `example_zh` | 这所医院不仅环境整洁，而且服务态度很好。 | 姐姐是医生，在一家大医院工作。 |
| 820099 | HSK 1 | `医院` | `example_pinyin` | Zhè suǒ yīyuàn bùjǐn huánjìng zhěngjié, érqiě fúwù tàidù hěn hǎo. | Jiějie shì yīshēng, zài yì jiā dà yīyuàn gōngzuò. |
| 820099 | HSK 1 | `医院` | `example_vi` | Bệnh viện này không những sạch sẽ mà thái độ phục vụ cũng rất tốt. | Chị gái là bác sĩ, làm việc tại một bệnh viện lớn. |
| 820100 | HSK 1 | `工作` | `example_zh` | 大学毕业后，她在一家银行工作。 | 哥哥在北京一家公司工作，非常忙。 |
| 820100 | HSK 1 | `工作` | `example_pinyin` | Dàxué bìyè hòu, tā zài yì jiā yínháng gōngzuò. | Gēge zài Běijīng yì jiā gōngsī gōngzuò, fēicháng máng. |
| 820100 | HSK 1 | `工作` | `example_vi` | Sau khi tốt nghiệp đại học, cô ấy làm việc tại một ngân hàng. | Anh trai làm việc tại một công ty ở Bắc Kinh, rất bận. |
| 820101 | HSK 1 | `同学` | `example_zh` | 周末我和几位老同学一起聚会吃饭。 | 我的同学都很喜欢学习汉字。 |
| 820101 | HSK 1 | `同学` | `example_pinyin` | Zhōumò wǒ hé jǐ wèi lǎo tóngxué yìqǐ jùhuì chīfàn. | Wǒ de tóngxué dōu hěn xǐhuan xuéxí Hànzì. |
| 820101 | HSK 1 | `同学` | `example_vi` | Cuối tuần tôi cùng mấy bạn học cũ họp mặt ăn cơm. | Các bạn học của tôi ai cũng thích học chữ Hán. |
| 820104 | HSK 1 | `学校` | `example_zh` | 我们学校的图书馆藏书很丰富。 | 我们学校里有很多老师和同学。 |
| 820104 | HSK 1 | `学校` | `example_pinyin` | Wǒmen xuéxiào de túshūguǎn cángshū hěn fēngfù. | Wǒmen xuéxiào lǐ yǒu hěn duō lǎoshī hé tóngxué. |
| 820104 | HSK 1 | `学校` | `example_vi` | Thư viện trường chúng tôi có rất nhiều đầu sách. | Trong trường học của chúng tôi có rất nhiều thầy cô và bạn học. |
| 820107 | HSK 1 | `坐` | `example_zh` | 奶奶年纪大了，请让奶奶坐在这把椅子上。 | 请坐，你要喝一点儿热茶吗？ |
| 820107 | HSK 1 | `坐` | `example_pinyin` | Nǎinai niánjì dà le, qǐng ràng nǎinai zuò zài zhè bǎ yǐzi shàng. | Qǐng zuò, nǐ yào hē yìdiǎnr rè chá ma? |
| 820107 | HSK 1 | `坐` | `example_vi` | Bà nội lớn tuổi rồi, mời bà ngồi vào chiếc ghế này. | Mời ngồi, bạn có muốn uống một chút trà nóng không? |
| 820108 | HSK 1 | `做` | `example_zh` | 做任何事情都要认真细心，不能马虎。 | 妈妈非常爱给我们做早饭和晚饭。 |
| 820108 | HSK 1 | `做` | `example_pinyin` | Zuò rènhé shìqing dōu yào rènzhēn xìxīn, bù néng mǎhu. | Māma fēicháng ài gěi wǒmen zuò zǎofàn hé wǎnfàn. |
| 820108 | HSK 1 | `做` | `example_vi` | Làm bất cứ việc gì cũng phải cẩn thận tỉ mỉ, không được qua loa. | Mẹ rất thích nấu bữa sáng và bữa tối cho chúng tôi. |
| 820109 | HSK 1 | `写` | `example_zh` | 请把你的联系电话写在这张纸上。 | 我今天上午写了十个新汉字。 |
| 820109 | HSK 1 | `写` | `example_pinyin` | Qǐng bǎ nǐ de liánxì diànhuà xiě zài zhè zhāng zhǐ shàng. | Wǒ jīntiān shàngwǔ xiě le shí gè xīn Hànzì. |
| 820109 | HSK 1 | `写` | `example_vi` | Vui lòng viết số điện thoại liên hệ của bạn lên tờ giấy này. | Sáng nay tôi đã viết mười chữ Hán mới. |
| 820110 | HSK 1 | `读` | `example_zh` | 请你再把这个句子大声读一遍。 | 请同学们再读一下这几个字。 |
| 820110 | HSK 1 | `读` | `example_pinyin` | Qǐng nǐ zài bǎ zhège jùzi dàshēng dú yí biàn. | Qǐng tóngxuémen zài dú yíxià zhè jǐ gè zì. |
| 820110 | HSK 1 | `读` | `example_vi` | Mời bạn đọc to câu này lại một lần nữa. | Mời các bạn học đọc lại mấy chữ này một chút nhé. |
| 820111 | HSK 1 | `说话` | `example_zh` | 在阅览室里请小声说话，别影响别人。 | 上课的时候同学们不要说话，请看书。 |
| 820111 | HSK 1 | `说话` | `example_pinyin` | Zài yuèlǎnshì lǐ qǐng xiǎoshēng shuōhuà, bié yǐngxiǎng biérén. | Shàngkè de shíhou tóngxuémen búyào shuōhuà, qǐng kànshū. |
| 820111 | HSK 1 | `说话` | `example_vi` | Trong phòng đọc xin hãy nói khẽ, đừng làm ảnh hưởng người khác. | Trong giờ học các bạn đừng nói chuyện, hãy xem sách nhé. |
| 820112 | HSK 1 | `听` | `example_zh` | 爸爸晚上喜欢一边喝茶一边听音乐。 | 我非常喜欢听中文歌，也喜欢唱歌。 |
| 820112 | HSK 1 | `听` | `example_pinyin` | Bàba wǎnshang xǐhuan yìbiān hē chá yìbiān tīng yīnyuè. | Wǒ fēicháng xǐhuan tīng Zhōngwén gē, yě xǐhuan chànggē. |
| 820112 | HSK 1 | `听` | `example_vi` | Buổi tối bố thích vừa uống trà vừa nghe nhạc. | Mình cực kỳ thích nghe nhạc tiếng Trung và cũng thích hát. |
| 820113 | HSK 1 | `看` | `example_zh` | 晚上我想在家看一场精彩的足球比赛。 | 今天晚上我想在家里看电视。 |
| 820113 | HSK 1 | `看` | `example_pinyin` | Wǎnshang wǒ xiǎng zài jiā kàn yì chǎng jīngcǎi de zúqiú bǐsài. | Jīntiān wǎnshang wǒ xiǎng zài jiālǐ kàn diànshì. |
| 820113 | HSK 1 | `看` | `example_vi` | Tối nay tôi muốn ở nhà xem một trận bóng đá hấp dẫn. | Tối nay tôi muốn ở nhà xem tivi. |
| 820115 | HSK 1 | `下雨` | `example_zh` | 天气预报说下午可能会下雨，带上雨伞吧。 | 今天下午下雨了，天气有点儿冷。 |
| 820115 | HSK 1 | `下雨` | `example_pinyin` | Tiānqì yùbào shuō xiàwǔ kěnéng huì xià yǔ, dàishàng yǔsǎn ba. | Jīntiān xiàwǔ xià yǔ le, tiānqì yǒudiǎnr lěng. |
| 820115 | HSK 1 | `下雨` | `example_vi` | Dự báo thời tiết nói chiều nay có thể mưa, mang theo ô đi nhé. | Chiều nay trời mưa rồi, thời tiết hơi lạnh. |
| 820116 | HSK 1 | `冷` | `example_zh` | 冬天早晚很冷，记得戴好围巾和手套。 | 今天有点儿冷，你要多穿一件衣服。 |
| 820116 | HSK 1 | `冷` | `example_pinyin` | Dōngtiān zǎowǎn hěn lěng, jìde dài hǎo wéijīn hé shǒutào. | Jīntiān yǒudiǎnr lěng, nǐ yào duō chuān yí jiàn yīfu. |
| 820116 | HSK 1 | `冷` | `example_vi` | Mùa đông sáng sớm và tối rất lạnh, nhớ quàng khăn và đeo găng tay nhé. | Hôm nay hơi lạnh đấy, bạn nên mặc thêm một chiếc áo. |
| 820117 | HSK 1 | `热` | `example_zh` | 夏天中午太热了，待在空调房里最舒服。 | 今天中午太热了，我不想去外边玩。 |
| 820117 | HSK 1 | `热` | `example_pinyin` | Xiàtiān zhōngwǔ tài rè le, dāi zài kōngtiáofáng lǐ zuì shūfu. | Jīntiān zhōngwǔ tài rè le, wǒ bù xiǎng qù wàibian wán. |
| 820117 | HSK 1 | `热` | `example_vi` | Trưa mùa hè nóng bức quá, ở trong phòng điều hòa là thoải mái nhất. | Trưa nay nóng quá, mình không muốn ra ngoài chơi đâu. |
| 820118 | HSK 1 | `天气` | `example_zh` | 今天秋高气爽，天气不冷也不热。 | 北京九月的天气不冷也不热，真好。 |
| 820118 | HSK 1 | `天气` | `example_pinyin` | Jīntiān qiūgāo-qìshuǎng, tiānqì bù lěng yě bú rè. | Běijīng jiǔ yuè de tiānqì bù lěng yě bú rè, zhēn hǎo. |
| 820118 | HSK 1 | `天气` | `example_vi` | Hôm nay trời thu mát mẻ, thời tiết không lạnh cũng chẳng nóng. | Thời tiết tháng Chín ở Bắc Kinh không lạnh cũng chẳng nóng, đẹp thật. |
| 820119 | HSK 1 | `电视` | `example_zh` | 吃完晚饭，爷爷喜欢打开电视看新闻。 | 爸爸晚上在房间里看电视呢。 |
| 820119 | HSK 1 | `电视` | `example_pinyin` | Chīwán wǎnfàn, yéye xǐhuan dǎkāi diànshì kàn xīnwén. | Bàba wǎnshang zài fángjiān lǐ kàn diànshì ne. |
| 820119 | HSK 1 | `电视` | `example_vi` | Ăn tối xong, ông nội thích bật tivi xem thời sự. | Buổi tối bố đang xem tivi trong phòng đấy. |
| 820120 | HSK 1 | `电脑` | `example_zh` | 我现在用笔记本电脑写文章和查资料。 | 这是爸爸的新电脑，非常好。 |
| 820120 | HSK 1 | `电脑` | `example_pinyin` | Wǒ xiànzài yòng bǐjìběn diànnǎo xiě wénzhāng hé chá zīliào. | Zhè shì bàba de xīn diànnǎo, fēicháng hǎo. |
| 820120 | HSK 1 | `电脑` | `example_vi` | Hiện giờ tôi dùng máy tính xách tay để viết bài và tra cứu tài liệu. | Đây là máy tính mới của bố, dùng rất tốt. |
| 820121 | HSK 1 | `杯子` | `example_zh` | 这个玻璃杯子虽然便宜，但是质量很好。 | 桌子上有三个杯子，哪个是你的？ |
| 820121 | HSK 1 | `杯子` | `example_pinyin` | Zhège bōli bēizi suīrán piányi, dànshì zhìliàng hěn hǎo. | Zhuōzi shàng yǒu sān gè bēizi, nǎge shì nǐ de? |
| 820121 | HSK 1 | `杯子` | `example_vi` | Chiếc cốc thủy tinh này tuy rẻ nhưng chất lượng rất tốt. | Trên bàn có ba chiếc cốc, cái nào là của bạn? |
| 820122 | HSK 1 | `东西` | `example_zh` | 桌上的东西太乱了，请你帮忙收拾一下。 | 妈妈去商店买了很多好吃的东西。 |
| 820122 | HSK 1 | `东西` | `example_pinyin` | Zhuō shàng de dōngxi tài luàn le, qǐng nǐ bāngmáng shōushi yíxià. | Māma qù shāngdiàn mǎi le hěn duō hǎochī de dōngxi. |
| 820122 | HSK 1 | `东西` | `example_vi` | Đồ đạc trên bàn bừa bộn quá, nhờ bạn dọn giúp một lát nhé. | Mẹ ra cửa hàng mua rất nhiều đồ ngon. |
| 820123 | HSK 1 | `怎么样` | `example_zh` | 最近你的工作怎么样，忙不忙？ | 昨天买的苹果怎么样，好吃吗？ |
| 820123 | HSK 1 | `怎么样` | `example_pinyin` | Zuìjìn nǐ de gōngzuò zěnmeyàng, máng bu máng? | Zuótiān mǎi de píngguǒ zěnmeyàng, hǎochī ma? |
| 820123 | HSK 1 | `怎么样` | `example_vi` | Dạo này công việc của bạn thế nào, có bận không? | Táo mua hôm qua thế nào, có ngon không? |
| 820124 | HSK 1 | `怎么` | `example_zh` | 这个汉字太难了，怎么读，怎么写？ | 去那个大电影院怎么坐车？ |
| 820124 | HSK 1 | `怎么` | `example_pinyin` | Zhège Hànzì tài nán le, zěnme dú, zěnme xiě? | Qù nàge dà diànyǐngyuàn zěnme zuòchē? |
| 820124 | HSK 1 | `怎么` | `example_vi` | Chữ Hán này khó quá, đọc thế nào và viết ra sao? | Đến rạp chiếu phim lớn kia thì đi xe thế nào ạ? |
| 820125 | HSK 2 | `后面` | `example_zh` | 我家房子后面有一条很清澈的小河。 | 我家后面有一家大商店，里面有很多水果。 |
| 820125 | HSK 2 | `后面` | `example_pinyin` | Wǒ jiā fángzi hòumiàn yǒu yì tiáo hěn qīngchè de xiǎohé. | Wǒ jiā hòumiàn yǒu yì jiā dà shāngdiàn, lǐmiàn yǒu hěn duō shuǐguǒ. |
| 820125 | HSK 2 | `后面` | `example_vi` | Phía sau ngôi nhà của tôi có một con suối nhỏ rất trong. | Phía sau nhà tôi có một cửa hàng lớn, bên trong có rất nhiều trái cây. |
| 820126 | HSK 2 | `前面` | `example_zh` | 地铁站就在前面那个十字路口拐角处。 | 地铁站就在学校前面，坐地铁很快就能到。 |
| 820126 | HSK 2 | `前面` | `example_pinyin` | Dìtiězhàn jiù zài qiánmiàn nàge shízìlùkǒu guǎijiǎo chù. | Dìtiězhàn jiù zài xuéxiào qiánmiàn, zuò dìtiě hěn kuài jiù néng dào. |
| 820126 | HSK 2 | `前面` | `example_vi` | Ga tàu điện ngầm nằm ngay góc ngã tư phía trước kia. | Ga tàu điện ngầm ngay phía trước trường học, đi tàu điện rất nhanh là tới. |
| 820127 | HSK 1 | `下` | `example_zh` | 树下很凉快，我们坐在那里聊天儿吧。 | 今天下午下大雨了，我不想去商店。 |
| 820127 | HSK 1 | `下` | `example_pinyin` | Shù xià hěn liángkuai, wǒmen zuò zài nàlǐ liáotiānr ba. | Jīntiān xiàwǔ xià dàyǔ le, wǒ bù xiǎng qù shāngdiàn. |
| 820127 | HSK 1 | `下` | `example_vi` | Dưới tán cây mát lắm, chúng ta ngồi ở đó nói chuyện nhé. | Chiều nay mưa to rồi, mình không muốn ra cửa hàng đâu. |
| 820128 | HSK 1 | `上` | `example_zh` | 请把新买的书放在书架上。 | 桌子上有三本新书和两个苹果。 |
| 820128 | HSK 1 | `上` | `example_pinyin` | Qǐng bǎ xīn mǎi de shū fàng zài shūjià shàng. | Zhuōzi shàng yǒu sān běn xīn shū hé liǎng gè píngguǒ. |
| 820128 | HSK 1 | `上` | `example_vi` | Xin hãy đặt cuốn sách mới mua lên giá sách. | Trên bàn có ba cuốn sách mới và hai quả táo. |
| 820129 | HSK 1 | `回` | `example_zh` | 我晚饭后就回宿舍复习今天的课程。 | 我下午五点下班回家做晚饭。 |
| 820129 | HSK 1 | `回` | `example_pinyin` | Wǒ wǎnfàn hòu jiù huí sùshè fùxí jīntiān de kèchéng. | Wǒ xiàwǔ wǔ diǎn xiàbān huíjiā zuò wǎnfàn. |
| 820129 | HSK 1 | `回` | `example_vi` | Ăn tối xong mình sẽ về ký túc xá ôn bài hôm nay. | Năm giờ chiều mình tan làm về nhà nấu bữa tối. |
| 820130 | HSK 1 | `住` | `example_zh` | 来北京以后，他一直住在学校东门附近。 | 我和家人现在都住在北京。 |
| 820130 | HSK 1 | `住` | `example_pinyin` | Lái Běijīng yǐhòu, tā yìzhí zhù zài xuéxiào dōngmén fùjìn. | Wǒ hé jiārén xiànzài dōu zhù zài Běijīng. |
| 820130 | HSK 1 | `住` | `example_vi` | Từ khi tới Bắc Kinh, anh ấy luôn ở gần cổng đông trường học. | Tôi và người nhà hiện giờ đều sống ở Bắc Kinh. |
| 820131 | HSK 1 | `开` | `example_zh` | 屋里太闷了，把窗户开一会儿透透气吧。 | 爸爸明天开车去大学找哥哥。 |
| 820131 | HSK 1 | `开` | `example_pinyin` | Wū lǐ tài mēn le, bǎ chuānghu kāi yíhuìr tòutòuqì ba. | Bàba míngtiān kāichē qù dàxué zhǎo gēge. |
| 820131 | HSK 1 | `开` | `example_vi` | Trong nhà bí quá, mở cửa sổ một lát cho thoáng khí nhé. | Ngày mai bố lái xe tới trường đại học tìm anh trai. |
| 820133 | HSK 1 | `出租车` | `example_zh` | 外面正下大雨，我们打一辆出租车回家吧。 | 下雨了，我们坐出租车回家吧。 |
| 820133 | HSK 1 | `出租车` | `example_pinyin` | Wàimiàn zhèng xià dàyǔ, wǒmen dǎ yí liàng chūzūchē huíjiā ba. | Xià yǔ le, wǒmen zuò chūzūchē huíjiā ba. |
| 820133 | HSK 1 | `出租车` | `example_vi` | Ngoài trời đang mưa to, chúng ta gọi một chiếc taxi về nhà nhé. | Trời mưa rồi, chúng ta bắt taxi về nhà đi nhé. |
| 820134 | HSK 1 | `飞机` | `example_zh` | 由于天气原因，那趟飞机晚点了一小时。 | 我坐明天上午十点的飞机去中国。 |
| 820134 | HSK 1 | `飞机` | `example_pinyin` | Yóuyú tiānqì yuányīn, nà tàng fēijī wǎndiǎn le yì xiǎoshí. | Wǒ zuò míngtiān shàngwǔ shí diǎn de fēijī qù Zhōngguó. |
| 820134 | HSK 1 | `飞机` | `example_vi` | Do yếu tố thời tiết, chuyến bay đó bị trễ một tiếng. | Tôi đi chuyến bay mười giờ sáng mai sang Trung Quốc. |
| 820135 | HSK 1 | `猫` | `example_zh` | 那只小白猫正趴在阳光下安静地睡觉。 | 我有一只小猫，它非常漂亮，也喜欢睡觉。 |
| 820135 | HSK 1 | `猫` | `example_pinyin` | Nà zhī xiǎo báimāo zhèng pā zài yángguāng xià ānjìng de shuìjiào. | Wǒ yǒu yì zhī xiǎo māo, tā fēicháng piàoliang, yě xǐhuan shuìjiào. |
| 820135 | HSK 1 | `猫` | `example_vi` | Chú mèo trắng nhỏ kia đang nằm sấp ngủ yên bình dưới nắng. | Tôi có một chú mèo con, nó rất xinh xắn và cũng thích ngủ. |
| 820136 | HSK 1 | `衣服` | `example_zh` | 阳台上晒的衣服已经干了，快收进来吧。 | 姐姐今天买了一件非常漂亮的新衣服。 |
| 820136 | HSK 1 | `衣服` | `example_pinyin` | Yángtái shàng shài de yīfu yǐjīng gān le, kuài shōu jìnlái ba. | Jiějie jīntiān mǎi le yí jiàn fēicháng piàoliang de xīn yīfu. |
| 820136 | HSK 1 | `衣服` | `example_vi` | Quần áo phơi ngoài ban công khô rồi, mau thu vào đi nhé. | Hôm nay chị gái đã mua một chiếc áo mới rất đẹp. |
| 820137 | HSK 1 | `电影` | `example_zh` | 这部新上映的动画电影非常受欢迎。 | 这个电影非常好看，我们都喜欢看。 |
| 820137 | HSK 1 | `电影` | `example_pinyin` | Zhè bù xīn shàngyìng de dònghuà diànyǐng fēicháng shòu huānyíng. | Zhège diànyǐng fēicháng hǎokàn, wǒmen dōu xǐhuan kàn. |
| 820137 | HSK 1 | `电影` | `example_vi` | Bộ phim hoạt hình mới ra rạp này rất được yêu thích. | Bộ phim này rất hay, chúng tôi ai cũng thích xem. |
| 820141 | HSK 1 | `些` | `example_zh` | 我去店里买些水果和面包带回来。 | 爸爸去水果店买了一些苹果。 |
| 820141 | HSK 1 | `些` | `example_pinyin` | Wǒ qù diàn lǐ mǎi xiē shuǐguǒ hé miànbāo dài huílai. | Bàba qù shuǐguǒdiàn mǎi le yìxiē píngguǒ. |
| 820141 | HSK 1 | `些` | `example_vi` | Mình ra tiệm mua ít trái cây với bánh mì mang về. | Bố ra tiệm trái cây mua một ít táo. |
| 820142 | HSK 1 | `少` | `example_zh` | 桌上的点心不多了，只剩下少少几块。 | 今天超市里买苹果的人非常少。 |
| 820142 | HSK 1 | `少` | `example_pinyin` | Zhuō shàng de diǎnxin bù duō le, zhǐ shèngxià shǎoshǎo jǐ kuài. | Jīntiān chāoshì lǐ mǎi píngguǒ de rén fēicháng shǎo. |
| 820142 | HSK 1 | `少` | `example_vi` | Bánh ngọt trên bàn chẳng còn nhiều, chỉ sót lại lác đác vài miếng. | Hôm nay người mua táo trong siêu thị rất ít. |
| 820143 | HSK 1 | `小` | `example_zh` | 这双鞋对我来说有点儿小，麻烦换大一号的。 | 那只小狗非常小，真好玩儿！ |
| 820143 | HSK 1 | `小` | `example_pinyin` | Zhè shuāng xié duì wǒ láishuō yǒudiǎnr xiǎo, máfan huàn dà yí hào de. | Nà zhī xiǎo gǒu fēicháng xiǎo, zhēn hǎowánr! |
| 820143 | HSK 1 | `小` | `example_vi` | Đôi giày này hơi chật với tôi, phiền đổi cho tôi cỡ lớn hơn một số nhé. | Chú cún con kia bé xíu, trông ngộ thật đấy! |
| 820144 | HSK 1 | `漂亮` | `example_zh` | 妈妈买了一束很漂亮的花放在客厅。 | 姐姐写的汉字真漂亮！ |
| 820144 | HSK 1 | `漂亮` | `example_pinyin` | Māma mǎi le yí shù hěn piàoliang de huā fàng zài kètīng. | Jiějie xiě de Hànzì zhēn piàoliang! |
| 820144 | HSK 1 | `漂亮` | `example_vi` | Mẹ mua một bó hoa rất đẹp đặt ở phòng khách. | Chữ Hán chị gái viết đẹp thật đấy! |
| 820147 | HSK 1 | `听见` | `example_zh` | 外面雨声太大，我没听见你敲门。 | 我听见外边在下雨了。 |
| 820147 | HSK 1 | `听见` | `example_pinyin` | Wàimiàn yǔshēng tài dà, wǒ méi tīngjiàn nǐ qiāomén. | Wǒ tīngjiàn wàibian zài xià yǔ le. |
| 820147 | HSK 1 | `听见` | `example_vi` | Ngoài trời tiếng mưa to quá, mình không nghe thấy bạn gõ cửa. | Tôi nghe thấy bên ngoài trời đang mưa rồi. |
| 820148 | HSK 1 | `看见` | `example_zh` | 我刚才在超市门口看见王阿姨了。 | 昨天在书店里，我看见李老师了。 |
| 820148 | HSK 1 | `看见` | `example_pinyin` | Wǒ gāngcái zài chāoshì ménkǒu kànjiàn Wáng āyí le. | Zuótiān zài shūdiàn lǐ, wǒ kànjiàn Lǐ lǎoshī le. |
| 820148 | HSK 1 | `看见` | `example_vi` | Lúc nãy tôi nhìn thấy cô Vương ở cổng siêu thị. | Hôm qua ở trong hiệu sách, tôi nhìn thấy cô Lý đấy. |
| 820150 | HSK 1 | `打电话` | `example_zh` | 下班到了家，记得给妈妈打个电话报平安。 | 晚上回家后，我给妈妈打电话。 |
| 820150 | HSK 1 | `打电话` | `example_pinyin` | Xiàbān dào le jiā, jìde gěi māma dǎ gè diànhuà bào píng'ān. | Wǎnshang huíjiā hòu, wǒ gěi māma dǎ diànhuà. |
| 820150 | HSK 1 | `打电话` | `example_vi` | Tan làm về đến nhà nhớ gọi điện báo bình an cho mẹ nhé. | Buổi tối về tới nhà xong, mình gọi điện cho mẹ. |
| 820151 | HSK 2 | `阴` | `example_zh` | 今天天气阴，风又凉快，很适合去爬山。 | 今天天气阴，不冷也不热，我们去外面走走吧。 |
| 820151 | HSK 2 | `阴` | `example_pinyin` | Jīntiān tiānqì yīn, fēng yòu liángkuai, hěn shìhé qù páshān. | Jīntiān tiānqì yīn, bù lěng yě bú rè, wǒmen qù wàimiàn zǒuzou ba. |
| 820151 | HSK 2 | `阴` | `example_vi` | Hôm nay trời râm, gió lại mát, rất thích hợp đi leo núi. | Hôm nay trời râm, không lạnh cũng chẳng nóng, tụi mình ra ngoài đi dạo chút đi. |
| 820152 | HSK 2 | `晴` | `example_zh` | 连着下了三天雨，今天终于放晴了。 | 昨天上午下雨了，今天天气晴，真好！ |
| 820152 | HSK 2 | `晴` | `example_pinyin` | Liánzhe xià le sān tiān yǔ, jīntiān zhōngyú fàngqíng le. | Zuótiān shàngwǔ xià yǔ le, jīntiān tiānqì qíng, zhēn hǎo! |
| 820152 | HSK 2 | `晴` | `example_vi` | Mưa liền ba hôm rồi, hôm nay trời cuối cùng cũng hửng nắng. | Sáng hôm qua trời mưa, hôm nay trời nắng đẹp, thích thật đấy! |
| 820153 | HSK 3 | `向` | `example_zh` | 遇到不懂的地方不要不好意思，直接向老师或学长请教就行。 | 遇到不懂的问题不要怕，向老师或同学问一问就行。 |
| 820153 | HSK 3 | `向` | `example_pinyin` | Yùdào bù dǒng de dìfang búyào bù hǎoyìsi, zhíjiē xiàng lǎoshī huò xuézhǎng qǐngjiào jiù xíng. | Yùdào bù dǒng de wèntí búyào pà, xiàng lǎoshī huò tóngxué wèn yi wèn jiù xíng. |
| 820153 | HSK 3 | `向` | `example_vi` | Chỗ nào chưa hiểu đừng ngại, cứ thẳng thắn hỏi thầy cô hoặc anh chị khóa trên. | Gặp vấn đề chưa hiểu đừng ngại, hỏi thầy cô hoặc bạn học là được ngay. |
| 820154 | HSK 2 | `往` | `example_zh` | 从医院门口往东走一百米就能看到药店。 | 从医院门口往左走，你就能看见火车站了。 |
| 820154 | HSK 2 | `往` | `example_pinyin` | Cóng yīyuàn ménkǒu wǎng dōng zǒu yì bǎi mǐ jiù néng kàndào yàodiàn. | Cóng yīyuàn ménkǒu wǎng zuǒ zǒu, nǐ jiù néng kànjiàn huǒchēzhàn le. |
| 820154 | HSK 2 | `往` | `example_vi` | Từ cổng bệnh viện đi về phía đông một trăm mét là thấy hiệu thuốc. | Từ cổng bệnh viện đi về bên trái là bạn sẽ thấy ga tàu hỏa ngay. |
| 820155 | HSK 2 | `站` | `example_zh` | 这班地铁在下一站停车，请准备下车。 | 我们在下一站下车吧，朋友正在门口等我们。 |
| 820155 | HSK 2 | `站` | `example_pinyin` | Zhè bān dìtiě zài xià yí zhàn tíngchē, qǐng zhǔnbèi xiàchē. | Wǒmen zài xià yí zhàn xiàchē ba, péngyou zhèngzài ménkǒu děng wǒmen. |
| 820155 | HSK 2 | `站` | `example_vi` | Chuyến tàu điện ngầm này dừng ở ga kế tiếp, xin mời chuẩn bị xuống xe. | Tụi mình xuống xe ở bến kế tiếp đi, bạn đang đợi tụi mình ở cổng đấy. |
| 820156 | HSK 2 | `票` | `example_zh` | 请大家在进站前提前把车票准备好。 | 明天的火车票我已经买好了，早上八点坐车。 |
| 820156 | HSK 2 | `票` | `example_pinyin` | Qǐng dàjiā zài jìnzhàn qián tíqián bǎ chēpiào zhǔnbèi hǎo. | Míngtiān de huǒchēpiào wǒ yǐjīng mǎihǎo le, zǎoshang bā diǎn zuòchē. |
| 820156 | HSK 2 | `票` | `example_vi` | Mọi người vui lòng chuẩn bị sẵn vé xe trước khi vào cổng soát vé. | Vé tàu hỏa ngày mai mình đã mua xong rồi, tám giờ sáng lên xe. |
| 820158 | HSK 3 | `宾馆` | `example_zh` | 这家宾馆虽然不大，但房间安静，价格也非常公道。 | 这家宾馆虽然不大，但房间安静，也不贵。 |
| 820158 | HSK 3 | `宾馆` | `example_pinyin` | Zhè jiā bīnguǎn suīrán bú dà, dàn fángjiān ānjìng, jiàgé yě fēicháng gōngdao. | Zhè jiā bīnguǎn suīrán bú dà, dàn fángjiān ānjìng, yě bú guì. |
| 820158 | HSK 3 | `宾馆` | `example_vi` | Khách sạn này tuy không lớn nhưng phòng yên tĩnh và giá cả cũng rất phải chăng. | Khách sạn này tuy không lớn nhưng phòng yên tĩnh, lại không đắt. |
| 820160 | HSK 1 | `百` | `example_zh` | 这件衣服只要两百块钱，真便宜。 | 这件新衣服两百块钱，非常便宜。 |
| 820160 | HSK 1 | `百` | `example_pinyin` | Zhè jiàn yīfu zhǐ yào liǎng bǎi kuài qián, zhēn piányi. | Zhè jiàn xīn yīfu liǎng bǎi kuài qián, fēicháng piányi. |
| 820160 | HSK 1 | `百` | `example_vi` | Chiếc áo này chỉ có hai trăm tệ, rẻ thật đấy. | Chiếc áo mới này hai trăm tệ, rất rẻ. |
| 820161 | HSK 1 | `千` | `example_zh` | 这座城市离首都差不多有一千公里远。 | 这个新电脑要三千五百块钱。 |
| 820161 | HSK 1 | `千` | `example_pinyin` | Zhè zuò chéngshì lí shǒudū chàbuduō yǒu yì qiān gōnglǐ yuǎn. | Zhège xīn diànnǎo yào sān qiān wǔ bǎi kuài qián. |
| 820161 | HSK 1 | `千` | `example_vi` | Thành phố này cách thủ đô khoảng một nghìn ki-lô-mét. | Chiếc máy tính mới này giá ba nghìn năm trăm tệ. |
| 820162 | HSK 2 | `远` | `example_zh` | 虽然父母住得远，我每个周末还是常给他们打电话。 | 飞机场离我家有点儿远，坐出租车要一个小时。 |
| 820162 | HSK 2 | `远` | `example_pinyin` | Suīrán fùmǔ zhù de yuǎn, wǒ měi gè zhōumò háishi cháng gěi tāmen dǎ diànhuà. | Fēijīchǎng lí wǒ jiā yǒudiǎnr yuǎn, zuò chūzūchē yào yí gè xiǎoshí. |
| 820162 | HSK 2 | `远` | `example_vi` | Tuy bố mẹ sống ở xa nhưng cuối tuần nào mình cũng thường xuyên gọi điện. | Sân bay cách nhà mình hơi xa một chút, đi taxi mất một tiếng. |
| 820163 | HSK 2 | `近` | `example_zh` | 我家离公司很近，每天骑自行车十分钟就到。 | 学校离地铁站很近，我每天早上走路去上学。 |
| 820163 | HSK 2 | `近` | `example_pinyin` | Wǒ jiā lí gōngsī hěn jìn, měitiān qí zìxíngchē shí fēnzhōng jiù dào. | Xuéxiào lí dìtiězhàn hěn jìn, wǒ měitiān zǎoshang zǒulù qù shàngxué. |
| 820163 | HSK 2 | `近` | `example_vi` | Nhà mình gần công ty lắm, hằng ngày đạp xe mười phút là tới. | Trường học rất gần ga tàu điện ngầm, sáng nào tôi cũng đi bộ đi học. |
| 820164 | HSK 2 | `慢` | `example_zh` | 今天早上下着大雾，公路上的车都开得很慢。 | 王老师说汉语说得很慢，我都能听懂。 |
| 820164 | HSK 2 | `慢` | `example_pinyin` | Jīntiān zǎoshang xiàzhe dàwù, gōnglù shàng de chē dōu kāi de hěn màn. | Wáng lǎoshī shuō Hànyǔ shuō de hěn màn, wǒ dōu néng tīngdǒng. |
| 820164 | HSK 2 | `慢` | `example_vi` | Sáng nay sương mù dày đặc, xe trên đường cái chiếc nào cũng chạy rất chậm. | Thầy Vương nói tiếng Hán rất chậm nên tôi đều có thể nghe hiểu. |
| 820165 | HSK 2 | `快` | `example_zh` | 时间过得真快，一转眼半年就过去了。 | 时间过得真快，我已经学了半年汉语了。 |
| 820165 | HSK 2 | `快` | `example_pinyin` | Shíjiān guò de zhēn kuài, yì zhuǎnyǎn bàn nián jiù guòqù le. | Shíjiān guò de zhēn kuài, wǒ yǐjīng xué le bàn nián Hànyǔ le. |
| 820165 | HSK 2 | `快` | `example_vi` | Thời gian trôi nhanh thật đấy, chớp mắt đã qua nửa năm rồi. | Thời gian trôi nhanh thật đấy, tôi đã học tiếng Hán được nửa năm rồi. |
| 820167 | HSK 2 | `机场` | `example_zh` | 国际航班需要提前两个小时到达机场办理手续。 | 今天上午爸爸开车送姐姐去机场坐飞机。 |
| 820167 | HSK 2 | `机场` | `example_pinyin` | Guójì hángbān xūyào tíqián liǎng gè xiǎoshí dàodá jīchǎng bànlǐ shǒuxù. | Jīntiān shàngwǔ bàba kāichē sòng jiějie qù jīchǎng zuò fēijī. |
| 820167 | HSK 2 | `机场` | `example_vi` | Chuyến bay quốc tế cần đến sân bay sớm hai tiếng để làm thủ tục. | Sáng nay bố lái xe đưa chị gái ra sân bay đi máy bay. |
| 820168 | HSK 2 | `身体` | `example_zh` | 工作再忙也要注意照顾好自己的身体。 | 爷爷每天早上都去外面跑步，他的身体非常好。 |
| 820168 | HSK 2 | `身体` | `example_pinyin` | Gōngzuò zài máng yě yào zhùyì zhàogù hǎo zìjǐ de shēntǐ. | Yéye měitiān zǎoshang dōu qù wàimiàn pǎobù, tā de shēntǐ fēicháng hǎo. |
| 820168 | HSK 2 | `身体` | `example_vi` | Công việc bận đến đâu cũng phải chú ý giữ gìn sức khỏe. | Sáng nào ông nội cũng ra ngoài chạy bộ, sức khỏe của ông rất tốt. |
| 820170 | HSK 1 | `早` | `example_zh` | 他每天都很早出门去跑步。 | 今天早上我六点起床，真早！ |
| 820170 | HSK 1 | `早` | `example_pinyin` | Tā měitiān dōu hěn zǎo chūmén qù pǎobù. | Jīntiān zǎoshang wǒ liù diǎn qǐchuáng, zhēn zǎo! |
| 820170 | HSK 1 | `早` | `example_vi` | Ngày nào anh ấy cũng ra khỏi nhà rất sớm để chạy bộ. | Sáng nay sáu giờ mình đã dậy rồi, sớm thật đấy! |
| 820171 | HSK 2 | `药` | `example_zh` | 医生开的中药需要用温水按时服用。 | 你生病了，多喝一点儿热茶，不要忘了吃药。 |
| 820171 | HSK 2 | `药` | `example_pinyin` | Yīshēng kāi de zhōngyào xūyào yòng wēnshuǐ ànshí fúyòng. | Nǐ shēngbìng le, duō hē yìdiǎnr rè chá, búyào wàng le chīyào. |
| 820171 | HSK 2 | `药` | `example_vi` | Thuốc bắc bác sĩ kê cần uống đúng giờ với nước ấm. | Bạn bị ốm rồi, uống thêm chút trà nóng và đừng quên uống thuốc nhé. |
| 820172 | HSK 2 | `眼睛` | `example_zh` | 长期看电脑屏幕对眼睛很不好，记得多看远处。 | 你已经看电脑两个小时了，快让眼睛休息一下吧。 |
| 820172 | HSK 2 | `眼睛` | `example_pinyin` | Chángqī kàn diànnǎo píngmù duì yǎnjing hěn bù hǎo, jìde duō kàn yuǎnchù. | Nǐ yǐjīng kàn diànnǎo liǎng gè xiǎoshí le, kuài ràng yǎnjing xiūxi yíxià ba. |
| 820172 | HSK 2 | `眼睛` | `example_vi` | Nhìn màn hình máy tính lâu ngày không tốt cho mắt, nhớ nhìn ra xa thư giãn nhé. | Bạn đã nhìn máy tính hai tiếng rồi, mau để mắt nghỉ ngơi một chút đi. |
| 820173 | HSK 2 | `手表` | `example_zh` | 爸爸送给我一块简洁大方的手表作为毕业礼物。 | 爸爸昨天送给我一块新买的手表。 |
| 820173 | HSK 2 | `手表` | `example_pinyin` | Bàba sònggěi wǒ yí kuài jiǎnjié dàfāng de shǒubiǎo zuòwéi bìyè lǐwù. | Bàba zuótiān sònggěi wǒ yí kuài xīn mǎi de shǒubiǎo. |
| 820173 | HSK 2 | `手表` | `example_vi` | Bố tặng cho tôi một chiếc đồng hồ đeo tay thanh lịch làm quà tốt nghiệp. | Hôm qua bố đã tặng cho tôi một chiếc đồng hồ mới mua. |
| 820174 | HSK 2 | `运动` | `example_zh` | 适度的户外运动有助于缓解学习压力。 | 哥哥非常喜欢运动，每天下午都去打篮球。 |
| 820174 | HSK 2 | `运动` | `example_pinyin` | Shìdù de hùwài yùndòng yǒuzhùyú huǎnjiě xuéxí yālì. | Gēge fēicháng xǐhuan yùndòng, měitiān xiàwǔ dōu qù dǎ lánqiú. |
| 820174 | HSK 2 | `运动` | `example_vi` | Vận động ngoài trời vừa phải giúp giải tỏa áp lực học tập. | Anh trai rất thích vận động, chiều nào cũng đi chơi bóng rổ. |
| 820175 | HSK 1 | `休息` | `example_zh` | 你学习太久了，眼睛累了就休息十分钟吧。 | 我现在想在房间里休息一下。 |
| 820175 | HSK 1 | `休息` | `example_pinyin` | Nǐ xuéxí tài jiǔ le, yǎnjing lèi le jiù xiūxi shí fēnzhōng ba. | Wǒ xiànzài xiǎng zài fángjiān lǐ xiūxi yíxià. |
| 820175 | HSK 1 | `休息` | `example_vi` | Bạn học lâu quá rồi, mỏi mắt thì nghỉ mười phút đi nhé. | Bây giờ mình muốn vào phòng nghỉ ngơi một chút. |
| 820177 | HSK 1 | `生病` | `example_zh` | 最近天气变化很大，不小心很容易生病。 | 小朋友生病了，不去上学，要去医院。 |
| 820177 | HSK 1 | `生病` | `example_pinyin` | Zuìjìn tiānqì biànhuà hěn dà, bù xiǎoxīn hěn róngyì shēngbìng. | Xiǎopéngyǒu shēngbìng le, bú qù shàngxué, yào qù yīyuàn. |
| 820177 | HSK 1 | `生病` | `example_vi` | Dạo này thời tiết thay đổi thất thường, không cẩn thận rất dễ bị ốm. | Em nhỏ bị ốm rồi, không đi học mà phải tới bệnh viện. |
| 820178 | HSK 2 | `跳舞` | `example_zh` | 每天晚上广场上都有很多阿姨跟着音乐跳舞。 | 晚上奶奶经常在外面和朋友一起唱歌、跳舞。 |
| 820178 | HSK 2 | `跳舞` | `example_pinyin` | Měitiān wǎnshang guǎngchǎng shàng dōu yǒu hěn duō āyí gēnzhe yīnyuè tiàowǔ. | Wǎnshang nǎinai jīngcháng zài wàimiàn hé péngyou yìqǐ chànggē, tiàowǔ. |
| 820178 | HSK 2 | `跳舞` | `example_vi` | Tối nào trên quảng trường cũng có nhiều cô chú nhảy múa theo tiếng nhạc. | Buổi tối bà nội hay ra ngoài hát hò và nhảy múa cùng bạn bè. |
| 820180 | HSK 2 | `跑步` | `example_zh` | 早晨在公园跑步的人精神都非常饱满。 | 明天早上七点，我和哥哥一起出门跑步。 |
| 820180 | HSK 2 | `跑步` | `example_pinyin` | Zǎochén zài gōngyuán pǎobù de rén jīngshén dōu fēicháng bǎomǎn. | Míngtiān zǎoshang qī diǎn, wǒ hé gēge yìqǐ chūmén pǎobù. |
| 820180 | HSK 2 | `跑步` | `example_vi` | Những người chạy bộ buổi sáng ở công viên tinh thần ai nấy đều rất phấn chấn. | Bảy giờ sáng mai, mình và anh trai cùng nhau ra ngoài chạy bộ. |
| 820181 | HSK 2 | `游泳` | `example_zh` | 夏天傍晚去体育馆游泳特别消暑。 | 天气这么热，星期天我们一起去游泳好吗？ |
| 820181 | HSK 2 | `游泳` | `example_pinyin` | Xiàtiān bàngwǎn qù tǐyùguǎn yóuyǒng tèbié xiāoshǔ. | Tiānqì zhème rè, xīngqītiān wǒmen yìqǐ qù yóuyǒng hǎo ma? |
| 820181 | HSK 2 | `游泳` | `example_vi` | Chiều tối mùa hè đi bơi ở nhà thi đấu giải nhiệt cực kỳ đã. | Thời tiết nóng thế này, Chủ nhật tụi mình cùng đi bơi nhé? |
| 820184 | HSK 1 | `便宜` | `example_zh` | 网上买书有时候比实体书店便宜不少。 | 这里的苹果两块钱一个，真便宜！ |
| 820184 | HSK 1 | `便宜` | `example_pinyin` | Wǎngshang mǎi shū yǒushíhou bǐ shítǐ shūdiàn piányi bù shǎo. | Zhèlǐ de píngguǒ liǎng kuài qián yí gè, zhēn piányi! |
| 820184 | HSK 1 | `便宜` | `example_vi` | Mua sách trên mạng đôi khi rẻ hơn hẳn hiệu sách trực tiếp. | Táo ở đây có hai tệ một quả, rẻ thật đấy! |
| 820185 | HSK 1 | `贵` | `example_zh` | 那件毛衣虽然有点儿贵，可是穿起来很舒服。 | 这件新衣服三千块，太贵了！ |
| 820185 | HSK 1 | `贵` | `example_pinyin` | Nà jiàn máoyī suīrán yǒudiǎnr guì, kěshì chuān qǐlái hěn shūfu. | Zhè jiàn xīn yīfu sān qiān kuài, tài guì le! |
| 820185 | HSK 1 | `贵` | `example_vi` | Chiếc áo len kia tuy hơi đắt nhưng mặc vào rất dễ chịu. | Chiếc áo mới này tận ba nghìn tệ, đắt quá! |
| 820186 | HSK 2 | `丈夫` | `example_zh` | 她丈夫是一家中学的数学老师。 | 她的丈夫在北京一家大公司上班，每天都很忙。 |
| 820186 | HSK 2 | `丈夫` | `example_pinyin` | Tā zhàngfu shì yì jiā zhōngxué de shùxué lǎoshī. | Tā de zhàngfu zài Běijīng yì jiā dà gōngsī shàngbān, měitiān dōu hěn máng. |
| 820186 | HSK 2 | `丈夫` | `example_vi` | Chồng cô ấy là giáo viên toán của một trường trung học. | Chồng cô ấy làm việc ở một công ty lớn tại Bắc Kinh, ngày nào cũng rất bận. |
| 820187 | HSK 2 | `妻子` | `example_zh` | 下班后他顺路买了一束鲜花送给妻子。 | 昨天是他妻子的生日，他给妻子买了很多漂亮的花。 |
| 820187 | HSK 2 | `妻子` | `example_pinyin` | Xiàbān hòu tā shùnlù mǎi le yí shù xiānhuā sònggěi qīzi. | Zuótiān shì tā qīzi de shēngrì, tā gěi qīzi mǎi le hěn duō piàoliang de huā. |
| 820187 | HSK 2 | `妻子` | `example_vi` | Tan làm anh ấy tiện đường mua một bó hoa tươi tặng vợ. | Hôm qua là sinh nhật vợ anh ấy, anh ấy đã mua rất nhiều hoa đẹp tặng vợ. |
| 820188 | HSK 1 | `房间` | `example_zh` | 她把自己的房间打扫得非常干净明亮。 | 他的房间非常大，有两个桌子。 |
| 820188 | HSK 1 | `房间` | `example_pinyin` | Tā bǎ zìjǐ de fángjiān dǎsǎo de fēicháng gānjìng míngliàng. | Tā de fángjiān fēicháng dà, yǒu liǎng gè zhuōzi. |
| 820188 | HSK 1 | `房间` | `example_vi` | Cô ấy dọn dẹp căn phòng của mình rất sạch sẽ và sáng sủa. | Phòng của cậu ấy rất rộng, có hai chiếc bàn. |
| 820189 | HSK 1 | `时间` | `example_zh` | 对不起，我今天时间很紧，改天再聊。 | 我今天下午没有时间看电影。 |
| 820189 | HSK 1 | `时间` | `example_pinyin` | Duìbuqǐ, wǒ jīntiān shíjiān hěn jǐn, gǎitiān zài liáo. | Wǒ jīntiān xiàwǔ méiyǒu shíjiān kàn diànyǐng. |
| 820189 | HSK 1 | `时间` | `example_vi` | Xin lỗi nhé, hôm nay mình khá eo hẹp thời gian, hôm khác nói chuyện tiếp nha. | Chiều nay mình không có thời gian đi xem phim. |
| 820190 | HSK 2 | `事情` | `example_zh` | 无论遇到什么事情，我们都应该先冷静下来想办法。 | 今天上午我在公司有很多事情要做，没有时间出去。 |
| 820190 | HSK 2 | `事情` | `example_pinyin` | Wúlùn yùdào shénme shìqing, wǒmen dōu yīnggāi xiān lěngjìng xiàlái xiǎng bànfǎ. | Jīntiān shàngwǔ wǒ zài gōngsī yǒu hěn duō shìqing yào zuò, méiyǒu shíjiān chūqù. |
| 820190 | HSK 2 | `事情` | `example_vi` | Bất luận gặp phải chuyện gì, chúng ta đều nên bình tĩnh lại tìm cách giải quyết trước. | Sáng nay ở công ty tôi có rất nhiều việc phải làm, không có thời gian ra ngoài đâu. |
| 820191 | HSK 1 | `问题` | `example_zh` | 关于明天的安排，你还有什么问题吗？ | 对不起，我有几个问题想问老师。 |
| 820191 | HSK 1 | `问题` | `example_pinyin` | Guānyú míngtiān de ānpái, nǐ hái yǒu shénme wèntí ma? | Duìbuqǐ, wǒ yǒu jǐ gè wèntí xiǎng wèn lǎoshī. |
| 820191 | HSK 1 | `问题` | `example_vi` | Về lịch trình ngày mai, bạn còn câu hỏi gì nữa không? | Xin lỗi, em có vài câu hỏi muốn hỏi thầy/cô ạ. |
| 820193 | HSK 3 | `西瓜` | `example_zh` | 从冰箱里拿出半个冰西瓜用勺子挖着吃真爽快。 | 妈妈从冰箱里拿出来半个冰西瓜给我们吃。 |
| 820193 | HSK 3 | `西瓜` | `example_pinyin` | Cóng bīngxiāng lǐ náchū bàn gè bīng xīguā yòng sháozi wāzhe chī zhēn shuǎngkuai. | Māma cóng bīngxiāng lǐ ná chūlái bàn gè bīng xīguā gěi wǒmen chī. |
| 820193 | HSK 3 | `西瓜` | `example_vi` | Lấy nửa quả dưa hấu ướp lạnh từ tủ lạnh ra dùng thìa xúc ăn thật sảng khoái. | Mẹ lấy ra từ tủ lạnh nửa quả dưa hấu ướp lạnh cho chúng tôi ăn. |
| 820194 | HSK 1 | `鸡蛋` | `example_zh` | 炒西红柿鸡蛋是我最拿手的一道菜。 | 早上爸爸吃一个鸡蛋和两个包子。 |
| 820194 | HSK 1 | `鸡蛋` | `example_pinyin` | Chǎo xīhóngshì jīdàn shì wǒ zuì náshǒu de yí dào cài. | Zǎoshang bàba chī yí gè jīdàn hé liǎng gè bāozi. |
| 820194 | HSK 1 | `鸡蛋` | `example_vi` | Trứng xào cà chua là món ăn tủ nhất của tôi. | Buổi sáng bố ăn một quả trứng gà và hai cái bánh bao. |
| 820195 | HSK 1 | `牛奶` | `example_zh` | 冰箱里还有两盒新鲜的牛奶。 | 小朋友喜欢喝热牛奶。 |
| 820195 | HSK 1 | `牛奶` | `example_pinyin` | Bīngxiāng lǐ hái yǒu liǎng hé xīnxiān de niúnǎi. | Xiǎopéngyǒu xǐhuan hē rè niúnǎi. |
| 820195 | HSK 1 | `牛奶` | `example_vi` | Trong tủ lạnh vẫn còn hai hộp sữa tươi. | Các bạn nhỏ thích uống sữa bò nóng. |
| 820196 | HSK 2 | `咖啡` | `example_zh` | 晚上喝浓咖啡可能会影响睡眠，改喝牛奶吧。 | 早上爸爸喜欢喝热咖啡，妈妈喜欢喝绿茶。 |
| 820196 | HSK 2 | `咖啡` | `example_pinyin` | Wǎnshang hē nóng kāfēi kěnéng huì yǐngxiǎng shuìmián, gǎi hē niúnǎi ba. | Zǎoshang bàba xǐhuan hē rè kāfēi, māma xǐhuan hē lǜchá. |
| 820196 | HSK 2 | `咖啡` | `example_vi` | Buổi tối uống cà phê đặc có thể ảnh hưởng giấc ngủ đấy, uống sữa đi nhé. | Buổi sáng bố thích uống cà phê nóng, còn mẹ thích uống trà xanh. |
| 820197 | HSK 2 | `意思` | `example_zh` | 请问“入乡随俗”这个成语是什么意思？ | 老师，请问这个新词是什么意思，怎么读？ |
| 820197 | HSK 2 | `意思` | `example_pinyin` | Qǐngwèn “rùxiāng-suísú” zhège chéngyǔ shì shénme yìsi? | Lǎoshī, qǐngwèn zhège xīn cí shì shénme yìsi, zěnme dú? |
| 820197 | HSK 2 | `意思` | `example_vi` | Xin hỏi thành ngữ “nhập gia tùy tục” nghĩa là gì vậy? | Thầy/cô ơi, xin hỏi từ mới này nghĩa là gì và đọc thế nào ạ? |
| 820198 | HSK 2 | `考试` | `example_zh` | 下周五有期末考试，大家都在认真复习。 | 下周有汉语考试，这几天我每天都在家里学习。 |
| 820198 | HSK 2 | `考试` | `example_pinyin` | Xià zhōuwǔ yǒu qīmò kǎoshì, dàjiā dōu zài rènzhēn fùxí. | Xià zhōu yǒu Hànyǔ kǎoshì, zhè jǐ tiān wǒ měitiān dōu zài jiālǐ xuéxí. |
| 820198 | HSK 2 | `考试` | `example_vi` | Thứ Sáu tuần tới có thi cuối kỳ, mọi người đều đang chăm chỉ ôn tập. | Tuần sau có kỳ thi tiếng Hán, mấy hôm nay ngày nào mình cũng ở nhà ôn học. |
| 820199 | HSK 2 | `开始` | `example_zh` | 电影八点准时开始，请大家提前十分钟入场。 | 下午两点的汉语课快要开始了，我们快进教室吧。 |
| 820199 | HSK 2 | `开始` | `example_pinyin` | Diànyǐng bā diǎn zhǔnshí kāishǐ, qǐng dàjiā tíqián shí fēnzhōng rùchǎng. | Xiàwǔ liǎng diǎn de Hànyǔ kè kuàiyào kāishǐ le, wǒmen kuài jìn jiàoshì ba. |
| 820199 | HSK 2 | `开始` | `example_vi` | Phim bắt đầu đúng tám giờ, mời mọi người vào rạp sớm mười phút. | Tiết tiếng Hán lúc hai giờ chiều sắp bắt đầu rồi, tụi mình mau vào lớp học đi. |
| 820200 | HSK 2 | `准备` | `example_zh` | 为了明天的演讲，他准备了一个多星期。 | 明天要去北京看朋友了，今天晚上我已经准备好了书包。 |
| 820200 | HSK 2 | `准备` | `example_pinyin` | Wèile míngtiān de yǎnjiǎng, tā zhǔnbèi le yí gè duō xīngqī. | Míngtiān yào qù Běijīng kàn péngyou le, jīntiān wǎnshang wǒ yǐjīng zhǔnbèihǎo le shūbāo. |
| 820200 | HSK 2 | `准备` | `example_vi` | Để chuẩn bị cho bài phát biểu ngày mai, anh ấy đã sửa soạn hơn một tuần. | Ngày mai phải đi Bắc Kinh thăm bạn rồi, tối nay mình đã soạn xong cặp sách cả rồi. |
| 820201 | HSK 2 | `别` | `example_zh` | 别着急，离开车还有二十分钟呢。 | 别说话了，快坐下来喝一点儿水休息一下吧。 |
| 820201 | HSK 2 | `别` | `example_pinyin` | Bié zháojí, lí kāichē hái yǒu èrshí fēnzhōng ne. | Bié shuōhuà le, kuài zuò xiàlái hē yìdiǎnr shuǐ xiūxi yíxià ba. |
| 820201 | HSK 2 | `别` | `example_vi` | Đừng vội, còn tận hai mươi phút nữa xe mới chạy cơ mà. | Đừng nói chuyện nữa, mau ngồi xuống uống chút nước nghỉ ngơi đi. |
| 820202 | HSK 2 | `过` | `example_zh` | 你吃过这家店做的手擀面条儿吗？ | 我去过中国北京，那里的饭馆菜真好吃！ |
| 820202 | HSK 2 | `过` | `example_pinyin` | Nǐ chīguo zhè jiā diàn zuò de shǒugǎn miàntiáor ma? | Wǒ qùguo Zhōngguó Běijīng, nàlǐ de fànguǎn cài zhēn hǎochī! |
| 820202 | HSK 2 | `过` | `example_vi` | Bạn đã từng ăn món mì kéo tay do quán này làm chưa? | Tôi từng đi Bắc Kinh, Trung Quốc rồi, đồ ăn ở các quán cơm bên đó ngon thật đấy! |
| 820203 | HSK 2 | `着` | `example_zh` | 墙上挂着一幅中国水墨画，教室门口也站着几位同学。 | 外面正下着大雨，你今天不要出门了。 |
| 820203 | HSK 2 | `着` | `example_pinyin` | Qiáng shàng guàzhe yì fú Zhōngguó shuǐmòhuà, jiàoshì ménkǒu yě zhànzhe jǐ wèi tóngxué. | Wàimiàn zhèng xiàzhe dàyǔ, nǐ jīntiān búyào chūmén le. |
| 820203 | HSK 2 | `着` | `example_vi` | Trên tường treo một bức tranh thủy mặc, trước cửa lớp cũng có mấy bạn đang đứng. | Bên ngoài đang mưa to đấy, hôm nay bạn đừng ra khỏi nhà nữa. |
| 820204 | HSK 2 | `得` | `example_zh` | 姐姐普通话说得非常标准，大家都夸她厉害。 | 李小兰写汉字写得很快，也很漂亮！ |
| 820204 | HSK 2 | `得` | `example_pinyin` | Jiějie Pǔtōnghuà shuō de fēicháng biāozhǔn, dàjiā dōu kuā tā lìhai. | Lǐ Xiǎolán xiě Hànzì xiě de hěn kuài, yě hěn piàoliang! |
| 820204 | HSK 2 | `得` | `example_vi` | Chị gái nói tiếng Phổ thông rất chuẩn, ai cũng khen chị ấy giỏi. | Lý Tiểu Lan viết chữ Hán rất nhanh mà lại rất đẹp nữa! |
| 820205 | HSK 2 | `最` | `example_zh` | 一年四个季节里，我最喜欢凉爽宜人的秋天。 | 在这么多水果里，妹妹最喜欢吃红色的苹果。 |
| 820205 | HSK 2 | `最` | `example_pinyin` | Yì nián sì gè jìjié lǐ, wǒ zuì xǐhuan liángshuǎng yírén de qiūtiān. | Zài zhème duō shuǐguǒ lǐ, mèimei zuì xǐhuan chī hóngsè de píngguǒ. |
| 820205 | HSK 2 | `最` | `example_vi` | Trong bốn mùa một năm, tôi thích nhất mùa thu mát mẻ dễ chịu. | Trong bao nhiêu loại trái cây này, em gái thích ăn nhất là táo đỏ. |
| 820206 | HSK 3 | `更` | `example_zh` | 经过昨晚一场雨，今天早上的空气比昨天更清新了。 | 今天下过雨以后，外面的天气比昨天更凉快了。 |
| 820206 | HSK 3 | `更` | `example_pinyin` | Jīngguò zuówǎn yì chǎng yǔ, jīntiān zǎoshang de kōngqì bǐ zuótiān gèng qīngxīn le. | Jīntiān xiàguò yǔ yǐhòu, wàimiàn de tiānqì bǐ zuótiān gèng liángkuai le. |
| 820206 | HSK 3 | `更` | `example_vi` | Sau trận mưa tối qua, không khí sáng nay càng trong lành hơn hôm qua nhiều. | Sau trận mưa hôm nay, thời tiết bên ngoài mát mẻ hơn hôm qua nhiều. |
| 820207 | HSK 2 | `比` | `example_zh` | 今天的风明显比昨天小多了，也暖和了一些。 | 今天的天气比昨天冷一点儿，多穿一件衣服吧。 |
| 820207 | HSK 2 | `比` | `example_pinyin` | Jīntiān de fēng míngxiǎn bǐ zuótiān xiǎo duō le, yě nuǎnhuo le yìxiē. | Jīntiān de tiānqì bǐ zuótiān lěng yìdiǎnr, duō chuān yí jiàn yīfu ba. |
| 820207 | HSK 2 | `比` | `example_vi` | Gió hôm nay rõ ràng nhẹ hơn hôm qua nhiều, trời cũng ấm lên một chút. | Thời tiết hôm nay lạnh hơn hôm qua một chút, mặc thêm một chiếc áo đi nhé. |
| 820211 | HSK 2 | `颜色` | `example_zh` | 这几件衬衣的款式一样，但颜色各有特色。 | 超市里有很多新衣服，你喜欢什么颜色？ |
| 820211 | HSK 2 | `颜色` | `example_pinyin` | Zhè jǐ jiàn chènyī de kuǎnshì yíyàng, dàn yánsè gè yǒu tèsè. | Chāoshì lǐ yǒu hěn duō xīn yīfu, nǐ xǐhuan shénme yánsè? |
| 820211 | HSK 2 | `颜色` | `example_vi` | Kiểu dáng mấy chiếc áo sơ mi này giống nhau nhưng mỗi màu có nét đẹp riêng. | Trong siêu thị có nhiều quần áo mới lắm, bạn thích màu gì? |
| 820212 | HSK 1 | `手机` | `example_zh` | 上课时请把手机调成静音放进包里。 | 这是哥哥给我买的新手机。 |
| 820212 | HSK 1 | `手机` | `example_pinyin` | Shàngkè shí qǐng bǎ shǒujī tiáochéng jìngyīn fàngjìn bāo lǐ. | Zhè shì gēge gěi wǒ mǎi de xīn shǒujī. |
| 820212 | HSK 1 | `手机` | `example_vi` | Trong giờ học xin vui lòng chuyển điện thoại sang chế độ im lặng và cất vào cặp. | Đây là chiếc điện thoại mới anh trai mua cho tôi. |
| 820213 | HSK 3 | `礼物` | `example_zh` | 阿姨回老家时特意给大家带来一盒地方特产作为礼物。 | 姐姐过生日的时候，我给她买了一个漂亮的礼物。 |
| 820213 | HSK 3 | `礼物` | `example_pinyin` | Āyí huí lǎojiā shí tèyì gěi dàjiā dàilái yì hé dìfang tèchǎn zuòwéi lǐwù. | Jiějie guò shēngrì de shíhou, wǒ gěi tā mǎi le yí gè piàoliang de lǐwù. |
| 820213 | HSK 3 | `礼物` | `example_vi` | Cô về quê có mua riêng mang lên một hộp đặc sản địa phương làm quà cho mọi người. | Dịp sinh nhật chị gái, mình đã mua cho chị ấy một món quà thật đẹp. |
| 820214 | HSK 2 | `快乐` | `example_zh` | 和家人待在一起的日子总是那么简单又快乐。 | 星期天和家人一起在家吃饭，我觉得非常快乐。 |
| 820214 | HSK 2 | `快乐` | `example_pinyin` | Hé jiārén dāi zài yìqǐ de rìzi zǒngshì nàme jiǎndān yòu kuàilè. | Xīngqītiān hé jiārén yìqǐ zài jiā chīfàn, wǒ juéde fēicháng kuàilè. |
| 820214 | HSK 2 | `快乐` | `example_vi` | Những ngày bên gia đình bao giờ cũng giản dị mà tràn ngập niềm vui. | Chủ nhật cùng gia đình ăn cơm ở nhà, mình thấy rất vui vẻ hạnh phúc. |
| 820215 | HSK 2 | `生日` | `example_zh` | 祝你生日快乐，天天开心，身体健康！ | 今天是妈妈的生日，我们在家给她做晚饭，大家都很快乐。 |
| 820215 | HSK 2 | `生日` | `example_pinyin` | Zhù nǐ shēngrì kuàilè, tiāntiān kāixīn, shēntǐ jiànkāng! | Jīntiān shì māma de shēngrì, wǒmen zài jiā gěi tā zuò wǎnfàn, dàjiā dōu hěn kuàilè. |
| 820215 | HSK 2 | `生日` | `example_vi` | Chúc bạn sinh nhật vui vẻ, ngày nào cũng hạnh phúc và dồi dào sức khỏe! | Hôm nay là sinh nhật mẹ, tụi mình ở nhà nấu bữa tối cho mẹ, ai cũng rất vui. |
| 820216 | HSK 2 | `希望` | `example_zh` | 我希望今年年末能把汉语三级考试考过。 | 我希望明年能去中国学习汉语。 |
| 820216 | HSK 2 | `希望` | `example_pinyin` | Wǒ xīwàng jīnnián niánmò néng bǎ Hànyǔ sānjí kǎoshì kǎoguò. | Wǒ xīwàng míngnián néng qù Zhōngguó xuéxí Hànyǔ. |
| 820216 | HSK 2 | `希望` | `example_vi` | Tôi hy vọng cuối năm nay có thể thi đỗ kỳ thi HSK cấp 3. | Tôi hy vọng sang năm có thể sang Trung Quốc học tiếng Hán. |
| 820217 | HSK 1 | `觉得` | `example_zh` | 我总觉得这篇课文的生词特别多。 | 我觉得这个电影非常好看。 |
| 820217 | HSK 1 | `觉得` | `example_pinyin` | Wǒ zǒng juéde zhè piān kèwén de shēngcí tèbié duō. | Wǒ juéde zhège diànyǐng fēicháng hǎokàn. |
| 820217 | HSK 1 | `觉得` | `example_vi` | Tôi cứ cảm thấy bài khóa này nhiều từ mới ghê. | Mình thấy bộ phim này rất hay. |
| 820218 | HSK 2 | `告诉` | `example_zh` | 到家以后记得告诉我一声，好让我放心。 | 到家后，请告诉我你今天几点回来吃饭。 |
| 820218 | HSK 2 | `告诉` | `example_pinyin` | Dào jiā yǐhòu jìde gàosu wǒ yì shēng, hǎo ràng wǒ fàngxīn. | Dào jiā hòu, qǐng gàosu wǒ nǐ jīntiān jǐ diǎn huílái chīfàn. |
| 820218 | HSK 2 | `告诉` | `example_vi` | Về tới nhà nhớ báo cho mình một tiếng để mình yên tâm nhé. | Về đến nhà rồi nhớ bảo mình hôm nay mấy giờ bạn về ăn cơm nhé. |
| 820219 | HSK 2 | `已经` | `example_zh` | 姐姐大学毕业以后已经工作三年了。 | 现在已经九点半了，哥哥还在学校看书呢。 |
| 820219 | HSK 2 | `已经` | `example_pinyin` | Jiějie dàxué bìyè yǐhòu yǐjīng gōngzuò sān nián le. | Xiànzài yǐjīng jiǔ diǎn bàn le, gēge hái zài xuéxiào kànshū ne. |
| 820219 | HSK 2 | `已经` | `example_vi` | Sau khi tốt nghiệp đại học, chị gái đã đi làm được ba năm rồi. | Bây giờ đã chín giờ rưỡi rồi mà anh trai vẫn đang đọc sách ở trường kìa. |
| 820220 | HSK 2 | `但是` | `example_zh` | 昨天虽然下了一点儿雨，但是天气却并不冷。 | 昨天虽然下了一点儿雨，但是今天不冷。 |
| 820220 | HSK 2 | `但是` | `example_pinyin` | Zuótiān suīrán xià le yìdiǎnr yǔ, dànshì tiānqì què bìng bù lěng. | Zuótiān suīrán xià le yìdiǎnr yǔ, dànshì jīntiān bù lěng. |
| 820220 | HSK 2 | `但是` | `example_vi` | Hôm qua tuy có mưa một chút nhưng thời tiết lại chẳng lạnh chút nào. | Hôm qua tuy có mưa một chút nhưng hôm nay không lạnh. |
| 820221 | HSK 2 | `虽然` | `example_zh` | 他虽然只学了半年汉语，但日常交流已经很流利了。 | 他虽然只学了半年汉语，但是会写很多汉字了。 |
| 820221 | HSK 2 | `虽然` | `example_pinyin` | Tā suīrán zhǐ xué le bàn nián Hànyǔ, dàn rìcháng jiāoliú yǐjīng hěn liúlì le. | Tā suīrán zhǐ xué le bàn nián Hànyǔ, dànshì huì xiě hěn duō Hànzì le. |
| 820221 | HSK 2 | `虽然` | `example_vi` | Tuy cậu ấy mới học tiếng Trung nửa năm nhưng giao tiếp hằng ngày đã rất trôi chảy rồi. | Tuy cậu ấy mới học tiếng Hán nửa năm nhưng đã biết viết rất nhiều chữ Hán rồi. |
| 820222 | HSK 2 | `所以` | `example_zh` | 因为路上堵车严重，所以我今天上班晚了十分钟。 | 因为今天外面下大雨，所以我坐出租车去上班。 |
| 820222 | HSK 2 | `所以` | `example_pinyin` | Yīnwèi lùshang dǔchē yánzhòng, suǒyǐ wǒ jīntiān shàngbān wǎn le shí fēnzhōng. | Yīnwèi jīntiān wàimiàn xià dàyǔ, suǒyǐ wǒ zuò chūzūchē qù shàngbān. |
| 820222 | HSK 2 | `所以` | `example_vi` | Vì trên đường tắc xe nghiêm trọng nên hôm nay tôi đi làm muộn mười phút. | Vì hôm nay bên ngoài mưa to nên tôi đi taxi tới công ty làm việc. |
| 820223 | HSK 2 | `因为` | `example_zh` | 今天晚会取消了，因为外头突然刮起大风。 | 妹妹昨天生病了，因为天气太冷，她少穿了一件衣服。 |
| 820223 | HSK 2 | `因为` | `example_pinyin` | Jīntiān wǎnhuì qǔxiāo le, yīnwèi wàitou tūrán guāqǐ dàfēng. | Mèimei zuótiān shēngbìng le, yīnwèi tiānqì tài lěng, tā shǎo chuān le yí jiàn yīfu. |
| 820223 | HSK 2 | `因为` | `example_vi` | Buổi liên hoan tối nay hủy rồi vì bên ngoài bất ngờ nổi gió lớn. | Hôm qua em gái bị ốm vì trời lạnh quá mà em ấy mặc ít mất một chiếc áo. |
| 820224 | HSK 2 | `让` | `example_zh` | 天气预报说明天降温，妈妈让我多穿点儿衣服。 | 今天外面有点儿冷，妈妈让我多穿一点儿衣服。 |
| 820224 | HSK 2 | `让` | `example_pinyin` | Tiānqì yùbào shuō míngtiān jiàngwēn, māma ràng wǒ duō chuān diǎnr yīfu. | Jīntiān wàimiàn yǒudiǎnr lěng, māma ràng wǒ duō chuān yìdiǎnr yīfu. |
| 820224 | HSK 2 | `让` | `example_vi` | Dự báo thời tiết nói mai giảm nhiệt độ, mẹ bảo tôi mặc thêm quần áo. | Hôm nay bên ngoài hơi lạnh, mẹ bảo tôi mặc thêm một chút quần áo. |
| 820227 | HSK 1 | `狗` | `example_zh` | 每天晚饭后，王爷爷都会带他的小狗在公园散步。 | 我姐姐家有两只小狗，它们很好玩儿。 |
| 820227 | HSK 1 | `狗` | `example_pinyin` | Měitiān wǎnfàn hòu, Wáng yéye dōu huì dài tā de xiǎo gǒu zài gōngyuán sànbù. | Wǒ jiějie jiā yǒu liǎng zhī xiǎo gǒu, tāmen hěn hǎowánr. |
| 820227 | HSK 1 | `狗` | `example_vi` | Mỗi tối sau bữa cơm, ông Vương đều dắt chú cún nhỏ đi dạo trong công viên. | Nhà chị gái mình có hai chú cún nhỏ, tụi nó rất ngộ nghĩnh. |
| 820230 | HSK 1 | `非常` | `example_zh` | 非常感谢你专程来机场送我。 | 今天非常热，我只想在家里喝水。 |
| 820230 | HSK 1 | `非常` | `example_pinyin` | Fēicháng gǎnxiè nǐ zhuānchéng lái jīchǎng sòng wǒ. | Jīntiān fēicháng rè, wǒ zhǐ xiǎng zài jiālǐ hē shuǐ. |
| 820230 | HSK 1 | `非常` | `example_vi` | Vô cùng cảm ơn bạn đã cất công ra sân bay tiễn mình. | Hôm nay nóng kinh khủng, mình chỉ muốn ở nhà uống nước thôi. |
| 820231 | HSK 2 | `就` | `example_zh` | 坐地铁过去只需要十分钟，很快就能到。 | 学校离我家很近，我坐公交车十分钟就到了。 |
| 820231 | HSK 2 | `就` | `example_pinyin` | Zuò dìtiě guòqù zhǐ xūyào shí fēnzhōng, hěn kuài jiù néng dào. | Xuéxiào lí wǒ jiā hěn jìn, wǒ zuò gōngjiāochē shí fēnzhōng jiù dào le. |
| 820231 | HSK 2 | `就` | `example_vi` | Đi tàu điện ngầm qua đó chỉ mất mười phút, rất nhanh là tới ngay. | Trường học rất gần nhà tôi, tôi đi xe buýt mười phút là tới nơi rồi. |
| 820232 | HSK 3 | `换` | `example_zh` | 去机场之前，我们先去银行换一点儿外币吧。 | 去外国旅游以前，我们先去银行换一点儿钱吧。 |
| 820232 | HSK 3 | `换` | `example_pinyin` | Qù jīchǎng zhīqián, wǒmen xiān qù yínháng huàn yìdiǎnr wàibì ba. | Qù wàiguó lǚyóu yǐqián, wǒmen xiān qù yínháng huàn yìdiǎnr qián ba. |
| 820232 | HSK 3 | `换` | `example_vi` | Trước khi ra sân bay, chúng ta ghé ngân hàng đổi ít ngoại tệ trước nhé. | Trước khi đi du lịch nước ngoài, tụi mình qua ngân hàng đổi một ít tiền trước nhé. |
| 820234 | HSK 1 | `公司` | `example_zh` | 这家科技公司每年都会招很多年轻毕业生。 | 妈妈在一家大公司工作。 |
| 820234 | HSK 1 | `公司` | `example_pinyin` | Zhè jiā kējì gōngsī měinián dōu huì zhāo hěn duō niánqīng bìyèshēng. | Māma zài yì jiā dà gōngsī gōngzuò. |
| 820234 | HSK 1 | `公司` | `example_vi` | Công ty công nghệ này năm nào cũng tuyển nhiều sinh viên mới ra trường. | Mẹ làm việc tại một công ty lớn. |
| 820236 | HSK 3 | `满意` | `example_zh` | 客户对我们按时交付的设计方案感到十分满意。 | 这家新开的饭馆菜很好吃，大家都非常满意。 |
| 820236 | HSK 3 | `满意` | `example_pinyin` | Kèhù duì wǒmen ànshí jiāofù de shèjì fāng'àn gǎndào shífēn mǎnyì. | Zhè jiā xīn kāi de fànguǎn cài hěn hǎochī, dàjiā dōu fēicháng mǎnyì. |
| 820236 | HSK 3 | `满意` | `example_vi` | Khách hàng rất hài lòng với bản thiết kế chúng tôi bàn giao đúng hẹn. | Món ăn ở quán cơm mới mở này rất ngon, mọi người ai cũng rất hài lòng. |
| 820238 | HSK 1 | `玩` | `example_zh` | 明天是星期天，你想约朋友去哪里玩？ | 星期天我们去学校外边玩吧！ |
| 820238 | HSK 1 | `玩` | `example_pinyin` | Míngtiān shì xīngqītiān, nǐ xiǎng yuē péngyou qù nǎlǐ wán? | Xīngqītiān wǒmen qù xuéxiào wàibian wán ba! |
| 820238 | HSK 1 | `玩` | `example_vi` | Mai là Chủ nhật, bạn định hẹn bạn bè đi đâu chơi? | Chủ nhật chúng ta ra bên ngoài trường chơi đi! |
| 820240 | HSK 2 | `教室` | `example_zh` | 每天放学前，值日生都会把教室打扫干净。 | 现在七点五十分，同学们都坐进教室里等老师了。 |
| 820240 | HSK 2 | `教室` | `example_pinyin` | Měitiān fàngxué qián, zhírìshēng dōu huì bǎ jiàoshì dǎsǎo gānjìng. | Xiànzài qī diǎn wǔshí fēn, tóngxuémen dōu zuòjìn jiàoshì lǐ děng lǎoshī le. |
| 820240 | HSK 2 | `教室` | `example_vi` | Hằng ngày trước khi tan học, bạn trực nhật đều dọn sạch phòng học. | Bây giờ là bảy giờ năm mươi phút, các bạn học đều đã ngồi vào trong lớp đợi thầy cô rồi. |
| 820242 | HSK 1 | `孩子` | `example_zh` | 下课后，孩子们在操场上跑来跑去。 | 那两个孩子都是好朋友。 |
| 820242 | HSK 1 | `孩子` | `example_pinyin` | Xiàkè hòu, háizimen zài cāochǎng shàng pǎolái-pǎoqù. | Nà liǎng gè háizi dōu shì hǎo péngyou. |
| 820242 | HSK 1 | `孩子` | `example_vi` | Sau giờ tan học, lũ trẻ chạy nhảy trên sân trường. | Hai đứa trẻ kia đều là bạn tốt của nhau. |
| 820243 | HSK 2 | `门` | `example_zh` | 进屋请随手把门关好，谢谢配合。 | 外面下大雨了，你不要站在门外边了，快进来吧！ |
| 820243 | HSK 2 | `门` | `example_pinyin` | Jìn wū qǐng suíshǒu bǎ mén guānhǎo, xièxie pèihé. | Wàimiàn xià dàyǔ le, nǐ búyào zhàn zài mén wàibian le, kuài jìnlái ba! |
| 820243 | HSK 2 | `门` | `example_vi` | Vào phòng xin tiện tay khép cửa lại, cảm ơn đã hợp tác. | Bên ngoài mưa to rồi, bạn đừng đứng ở ngoài cửa nữa, mau vào trong đi! |
| 820244 | HSK 2 | `一起` | `example_zh` | 下周末我们全班一起去公园郊游拍照。 | 明天上午九点我们一起去商店买水果吧。 |
| 820244 | HSK 2 | `一起` | `example_pinyin` | Xià zhōumò wǒmen quánbān yìqǐ qù gōngyuán jiāoyóu pāizhào. | Míngtiān shàngwǔ jiǔ diǎn wǒmen yìqǐ qù shāngdiàn mǎi shuǐguǒ ba. |
| 820244 | HSK 2 | `一起` | `example_vi` | Cuối tuần sau cả lớp chúng ta cùng nhau đi dã ngoại chụp ảnh ở công viên nhé. | Chín giờ sáng mai chúng mình cùng nhau ra cửa hàng mua trái cây nhé. |
| 820246 | HSK 3 | `习惯` | `example_zh` | 刚到南方生活时不太适应湿度，住了一两个月就慢慢习惯了。 | 我已经习惯每天早上六点半起床锻炼身体了。 |
| 820246 | HSK 3 | `习惯` | `example_pinyin` | Gāng dào nánfāng shēnghuó shí bú tài shìyìng shīdù, zhù le yì liǎng gè yuè jiù mànmàn xíguàn le. | Wǒ yǐjīng xíguàn měitiān zǎoshang liù diǎn bàn qǐchuáng duànliàn shēntǐ le. |
| 820246 | HSK 3 | `习惯` | `example_vi` | Mới vào miền Nam chưa quen độ ẩm lắm, ở một hai tháng rồi cũng quen dần. | Tôi đã quen ngày nào cũng dậy lúc sáu giờ rưỡi sáng rèn luyện thân thể rồi. |
| 820247 | HSK 1 | `分钟` | `example_zh` | 公交车还有五分钟就进站了。 | 现在七点五十分，还有十分钟上课。 |
| 820247 | HSK 1 | `分钟` | `example_pinyin` | Gōngjiāochē hái yǒu wǔ fēnzhōng jiù jìnzhàn le. | Xiànzài qī diǎn wǔshí fēn, hái yǒu shí fēnzhōng shàngkè. |
| 820247 | HSK 1 | `分钟` | `example_vi` | Xe buýt còn năm phút nữa là vào bến rồi. | Bây giờ là bảy giờ năm mươi phút, còn mười phút nữa là vào học. |
| 820248 | HSK 3 | `变化` | `example_zh` | 电子支付普及以后，人们的消费方式有了巨大变化。 | 这几年我的城市有了很大的变化，路更干净了。 |
| 820248 | HSK 3 | `变化` | `example_pinyin` | Diànzǐ zhīfù pǔjí yǐhòu, rénmen de xiāofèi fāngshì yǒu le jùdà biànhuà. | Zhè jǐ nián wǒ de chéngshì yǒu le hěn dà de biànhuà, lù gèng gānjìng le. |
| 820248 | HSK 3 | `变化` | `example_vi` | Sau khi thanh toán điện tử phổ biến, thói quen chi tiêu của mọi người đã thay đổi lớn. | Mấy năm nay thành phố của tôi có thay đổi rất lớn, đường phố sạch sẽ hơn nhiều. |
| 820250 | HSK 3 | `安静` | `example_zh` | 考试期间请保持考场内外安静，不要大声喧哗。 | 图书馆里面非常安静，请大家不要说话。 |
| 820250 | HSK 3 | `安静` | `example_pinyin` | Kǎoshì qījiān qǐng bǎochí kǎochǎng nèiwài ānjìng, búyào dàshēng xuānhuá. | Túshūguǎn lǐmiàn fēicháng ānjìng, qǐng dàjiā búyào shuōhuà. |
| 820250 | HSK 3 | `安静` | `example_vi` | Trong thời gian thi xin giữ yên tĩnh trong và ngoài phòng thi, không gây ồn ào. | Bên trong thư viện vô cùng yên tĩnh, mời mọi người đừng nói chuyện. |
| 820251 | HSK 3 | `还` | `example_zh` | 从图书馆借的那两本小说下周三以前必须还上。 | 从图书馆借的那两本汉语书下周三以前必须还上。 |
| 820251 | HSK 3 | `还` | `example_pinyin` | Cóng túshūguǎn jiè de nà liǎng běn xiǎoshuō xià zhōusān yǐqián bìxū huánshàng. | Cóng túshūguǎn jiè de nà liǎng běn Hànyǔ shū xià zhōusān yǐqián bìxū huánshàng. |
| 820251 | HSK 3 | `还` | `example_vi` | Hai cuốn tiểu thuyết mượn từ thư viện thứ Tư tuần tới bắt buộc phải trả lại. | Hai cuốn sách tiếng Hán mượn từ thư viện thứ Tư tuần tới bắt buộc phải trả lại. |
| 820252 | HSK 1 | `的` | `example_zh` | 这是姐姐昨天刚买的新手机。 | 桌子上那本书是我的新书。 |
| 820252 | HSK 1 | `的` | `example_pinyin` | Zhè shì jiějie zuótiān gāng mǎi de xīn shǒujī. | Zhuōzi shàng nà běn shū shì wǒ de xīn shū. |
| 820252 | HSK 1 | `的` | `example_vi` | Đây là chiếc điện thoại mới chị gái vừa mua hôm qua. | Cuốn sách trên bàn kia là sách mới của tôi. |
| 820253 | HSK 3 | `欢迎` | `example_zh` | 热烈欢迎各位远道而来的朋友到我们学校交流学习！ | 欢迎新来的留学生同学到我们学校学习汉语！ |
| 820253 | HSK 3 | `欢迎` | `example_pinyin` | Rèliè huānyíng gèwèi yuǎndào ér lái de péngyou dào wǒmen xuéxiào jiāoliú xuéxí! | Huānyíng xīn lái de liúxuéshēng tóngxué dào wǒmen xuéxiào xuéxí Hànyǔ! |
| 820253 | HSK 3 | `欢迎` | `example_vi` | Nhiệt liệt chào đón các bạn phương xa tới trường chúng tôi giao lưu học tập! | Chào đón các bạn lưu học sinh mới tới trường chúng tôi học tiếng Hán! |
| 820254 | HSK 2 | `高` | `example_zh` | 哥哥今年长高了不少，比爸爸还高一点儿。 | 我哥哥比爸爸还高一点儿，他最喜欢打篮球。 |
| 820254 | HSK 2 | `高` | `example_pinyin` | Gēge jīnnián zhǎnggāo le bù shǎo, bǐ bàba hái gāo yìdiǎnr. | Wǒ gēge bǐ bàba hái gāo yìdiǎnr, tā zuì xǐhuan dǎ lánqiú. |
| 820254 | HSK 2 | `高` | `example_vi` | Anh trai năm nay cao lên nhiều rồi, cao hơn cả bố một chút nữa. | Anh trai tôi cao hơn cả bố một chút, anh ấy thích chơi bóng rổ nhất. |
| 820256 | HSK 3 | `健康` | `example_zh` | 规律作息和均衡饮食是保持身体健康的两个关键。 | 每天早睡早起、多运动，身体就会很健康。 |
| 820256 | HSK 3 | `健康` | `example_pinyin` | Guīlǜ zuòxī hé jūnhéng yǐnshí shì bǎochí shēntǐ jiànkāng de liǎng gè guānjiàn. | Měitiān zǎo shuì zǎo qǐ, duō yùndòng, shēntǐ jiù huì hěn jiànkāng. |
| 820256 | HSK 3 | `健康` | `example_vi` | Sinh hoạt điều độ và ăn uống cân bằng là hai chìa khóa giữ gìn sức khỏe. | Mỗi ngày ngủ sớm dậy sớm và chăm vận động thì cơ thể sẽ rất khỏe mạnh. |
| 820260 | HSK 1 | `三` | `example_zh` | 桌子上有三个新鲜的红苹果。 | 我有三本中文书，弟弟有两本。 |
| 820260 | HSK 1 | `三` | `example_pinyin` | Zhuōzi shàng yǒu sān gè xīnxiān de hóng píngguǒ. | Wǒ yǒu sān běn Zhōngwén shū, dìdi yǒu liǎng běn. |
| 820260 | HSK 1 | `三` | `example_vi` | Trên bàn có ba quả táo đỏ tươi. | Tôi có ba cuốn sách tiếng Trung, em trai có hai cuốn. |
| 820261 | HSK 1 | `到` | `example_zh` | 弟弟今天早上八点就已经到校了。 | 昨天晚上九点我到北京了。 |
| 820261 | HSK 1 | `到` | `example_pinyin` | Dìdi jīntiān zǎoshang bā diǎn jiù yǐjīng dào xiào le. | Zuótiān wǎnshang jiǔ diǎn wǒ dào Běijīng le. |
| 820261 | HSK 1 | `到` | `example_vi` | Sáng nay tám giờ em trai đã tới trường rồi. | Tối qua chín giờ tôi đã đến Bắc Kinh rồi. |
| 820262 | HSK 2 | `右边` | `example_zh` | 电梯门右边有一张整栋大楼的地图。 | 医院的右边是一家很大的书店。 |
| 820262 | HSK 2 | `右边` | `example_pinyin` | Diàntī mén yòubian yǒu yì zhāng zhěng dòng dàlóu de dìtú. | Yīyuàn de yòubian shì yì jiā hěn dà de shūdiàn. |
| 820262 | HSK 2 | `右边` | `example_vi` | Bên phải cửa thang máy có một tấm sơ đồ của cả tòa nhà. | Bên phải bệnh viện là một hiệu sách rất lớn. |
| 820263 | HSK 1 | `先生` | `example_zh` | 王先生，您点的咖啡好了。 | 张先生，这是您的热茶，请喝。 |
| 820263 | HSK 1 | `先生` | `example_pinyin` | Wáng xiānsheng, nín diǎn de kāfēi hǎo le. | Zhāng xiānsheng, zhè shì nín de rè chá, qǐng hē. |
| 820263 | HSK 1 | `先生` | `example_vi` | Thưa ông Vương, cà phê ông gọi xong rồi ạ. | Thưa ông Trương, đây là trà nóng của ngài, xin mời dùng. |
| 820266 | HSK 3 | `自行车` | `example_zh` | 上下班短距离出行，骑共享自行车既环保又能锻炼身体。 | 学校离我家不太远，我每天早上骑自行车去上课。 |
| 820266 | HSK 3 | `自行车` | `example_pinyin` | Shàngxiàbān duǎn jùlí chūxíng, qí gòngxiǎng zìxíngchē jì huánbǎo yòu néng duànliàn shēntǐ. | Xuéxiào lí wǒ jiā bú tài yuǎn, wǒ měitiān zǎoshang qí zìxíngchē qù shàngkè. |
| 820266 | HSK 3 | `自行车` | `example_vi` | Đi làm quãng ngắn bằng xe đạp công cộng vừa bảo vệ môi trường vừa rèn sức khỏe. | Trường học không cách nhà tôi quá xa, sáng nào tôi cũng đạp xe đi học. |
| 820267 | HSK 2 | `题` | `example_zh` | 今天这张试卷的最后两道题有点儿难。 | 这个考试题有点儿多，我们一起看一看吧。 |
| 820267 | HSK 2 | `题` | `example_pinyin` | Jīntiān zhè zhāng shìjuàn de zuìhòu liǎng dào tí yǒudiǎnr nán. | Zhège kǎoshì tí yǒudiǎnr duō, wǒmen yìqǐ kàn yi kàn ba. |
| 820267 | HSK 2 | `题` | `example_vi` | Hai câu cuối trong đề thi hôm nay hơi khó một chút. | Câu hỏi thi này hơi nhiều một chút, tụi mình cùng xem qua đi. |
| 820270 | HSK 3 | `重要` | `example_zh` | 在陌生环境中保持冷静和礼貌是非常重要的品质。 | 学习外语时，每天练习听和说非常重要。 |
| 820270 | HSK 3 | `重要` | `example_pinyin` | Zài mòshēng huánjìng zhōng bǎochí lěngjìng hé lǐmào shì fēicháng zhòngyào de pǐnzhì. | Xuéxí wàiyǔ shí, měitiān liànxí tīng hé shuō fēicháng zhòngyào. |
| 820270 | HSK 3 | `重要` | `example_vi` | Giữ bình tĩnh và lịch sự trong môi trường xa lạ là phẩm chất hết sức quan trọng. | Khi học ngoại ngữ, việc luyện nghe và nói hằng ngày rất quan trọng. |
| 820271 | HSK 1 | `上班` | `example_zh` | 为了不迟到，她每天提前二十分钟出门上班。 | 今天上午八点我到公司上班。 |
| 820271 | HSK 1 | `上班` | `example_pinyin` | Wèile bù chídào, tā měitiān tíqián èrshí fēnzhōng chūmén shàngbān. | Jīntiān shàngwǔ bā diǎn wǒ dào gōngsī shàngbān. |
| 820271 | HSK 1 | `上班` | `example_vi` | Để không đi muộn, ngày nào cô ấy cũng ra khỏi nhà đi làm sớm hai mươi phút. | Sáng nay tám giờ tôi đến công ty làm việc. |
| 820275 | HSK 1 | `那` | `example_zh` | 既然明天不下雨，那我们骑自行车去吧。 | 今天下雨了，那我们明天再去吧。 |
| 820275 | HSK 1 | `那` | `example_pinyin` | Jìrán míngtiān bú xià yǔ, nà wǒmen qí zìxíngchē qù ba. | Jīntiān xià yǔ le, nà wǒmen míngtiān zài qù ba. |
| 820275 | HSK 1 | `那` | `example_vi` | Đã vậy ngày mai không mưa thì chúng ta đạp xe đi nhé. | Hôm nay trời mưa rồi, vậy ngày mai chúng ta hãy đi nhé. |
| 820278 | HSK 1 | `穿` | `example_zh` | 今天刮风了，出门要穿件厚外套。 | 今天很冷，多穿一件衣服吧。 |
| 820278 | HSK 1 | `穿` | `example_pinyin` | Jīntiān guāfēng le, chūmén yào chuān jiàn hòu wàitào. | Jīntiān hěn lěng, duō chuān yí jiàn yīfu ba. |
| 820278 | HSK 1 | `穿` | `example_vi` | Hôm nay nổi gió rồi, ra ngoài phải mặc thêm chiếc áo khoác dày. | Hôm nay lạnh lắm, mặc thêm một chiếc áo đi nhé. |
| 820279 | HSK 1 | `和` | `example_zh` | 我每天早上都吃鸡蛋和面包。 | 爸爸和妈妈都是学校老师。 |
| 820279 | HSK 1 | `和` | `example_pinyin` | Wǒ měitiān zǎoshang dōu chī jīdàn hé miànbāo. | Bàba hé māma dōu shì xuéxiào lǎoshī. |
| 820279 | HSK 1 | `和` | `example_vi` | Sáng nào tôi cũng ăn trứng gà và bánh mì. | Bố và mẹ tôi đều là giáo viên ở trường. |
| 820281 | HSK 3 | `终于` | `example_zh` | 努力复习了一个学期以后，他终于顺利通过了全部科目考试。 | 努力复习了一个月以后，他终于考上了好大学。 |
| 820281 | HSK 3 | `终于` | `example_pinyin` | Nǔlì fùxí le yí gè xuéqī yǐhòu, tā zhōngyú shùnlì tōngguò le quánbù kēmù kǎoshì. | Nǔlì fùxí le yí gè yuè yǐhòu, tā zhōngyú kǎoshàng le hǎo dàxué. |
| 820281 | HSK 3 | `终于` | `example_vi` | Sau một học kỳ miệt mài ôn tập, cuối cùng cậu ấy đã thi đỗ trót lọt toàn bộ các môn. | Sau một tháng chăm chỉ ôn tập, cuối cùng cậu ấy cũng thi đỗ đại học tốt. |
| 820284 | HSK 3 | `地图` | `example_zh` | 旅游前用手机地图先查好路线会省心很多。 | 去外地旅游以前，我用手机地图查了一下路怎么走。 |
| 820284 | HSK 3 | `地图` | `example_pinyin` | Lǚyóu qián yòng shǒujī dìtú xiān cháhǎo lùxiàn huì shěngxīn hěn duō. | Qù wàidì lǚyóu yǐqián, wǒ yòng shǒujī dìtú chá le yíxià lù zěnme zǒu. |
| 820284 | HSK 3 | `地图` | `example_vi` | Trước khi du lịch dùng bản đồ điện thoại tra sẵn lộ trình sẽ đỡ lo rất nhiều. | Trước khi đi du lịch tỉnh khác, tôi dùng bản đồ trên điện thoại tra qua đường đi thế nào. |
| 820285 | HSK 2 | `介绍` | `example_zh` | 请允许我给大家介绍一下新来的同事。 | 同学们好，我给大家介绍一下我的好朋友小兰。 |
| 820285 | HSK 2 | `介绍` | `example_pinyin` | Qǐng yǔnxǔ wǒ gěi dàjiā jièshào yíxià xīn lái de tóngshì. | Tóngxuémen hǎo, wǒ gěi dàjiā jièshào yíxià wǒ de hǎo péngyou Xiǎolán. |
| 820285 | HSK 2 | `介绍` | `example_vi` | Xin cho phép tôi giới thiệu với mọi người đồng nghiệp mới đến. | Chào các bạn học, mình xin giới thiệu với mọi người bạn thân của mình là Tiểu Lan. |
| 820290 | HSK 1 | `晚上` | `example_zh` | 每天晚上我都习惯喝一杯温水再睡。 | 今天晚上八点我想在家里看电视。 |
| 820290 | HSK 1 | `晚上` | `example_pinyin` | Měitiān wǎnshang wǒ dōu xíguàn hē yì bēi wēnshuǐ zài shuì. | Jīntiān wǎnshang bā diǎn wǒ xiǎng zài jiālǐ kàn diànshì. |
| 820290 | HSK 1 | `晚上` | `example_vi` | Tối nào mình cũng quen uống một cốc nước ấm rồi mới đi ngủ. | Tối nay tám giờ tôi muốn ở nhà xem tivi. |
| 820291 | HSK 3 | `解决` | `example_zh` | 售后服务很快帮客户解决了电脑无法联网的问题。 | 李老师很快就帮助同学解决了这个难题。 |
| 820291 | HSK 3 | `解决` | `example_pinyin` | Shòuhòu fúwù hěn kuài bāng kèhù jiějué le diànnǎo wúfǎ liánwǎng de wèntí. | Lǐ lǎoshī hěn kuài jiù bāngzhù tóngxué jiějué le zhège nántí. |
| 820291 | HSK 3 | `解决` | `example_vi` | Bộ phận chăm sóc sau bán đã nhanh chóng xử lý giúp khách lỗi máy tính không vào mạng được. | Cô Lý rất nhanh đã giúp bạn học giải quyết bài toán khó này. |
| 820293 | HSK 2 | `离` | `example_zh` | 飞机场离市中心比较远，建议坐机场快线去。 | 飞机场离医院很远，坐地铁要一个小时。 |
| 820293 | HSK 2 | `离` | `example_pinyin` | Fēijīchǎng lí shìzhōngxīn bǐjiào yuǎn, jiànyì zuò jīchǎng kuàixiàn qù. | Fēijīchǎng lí yīyuàn hěn yuǎn, zuò dìtiě yào yí gè xiǎoshí. |
| 820293 | HSK 2 | `离` | `example_vi` | Sân bay cách trung tâm thành phố khá xa, nên đi tuyến nhanh sân bay. | Sân bay cách bệnh viện rất xa, đi tàu điện ngầm mất một tiếng đồng hồ. |
| 820294 | HSK 3 | `回答` | `example_zh` | 面对老师的提问，他思考了片刻后从容回答了出来。 | 小明认真想了半天，才回答了老师的问题。 |
| 820294 | HSK 3 | `回答` | `example_pinyin` | Miànduì lǎoshī de tíwèn, tā sīkǎo le piànkè hòu cóngróng huídá le chūlái. | Xiǎomíng rènzhēn xiǎng le bàntiān, cái huídá le lǎoshī de wèntí. |
| 820294 | HSK 3 | `回答` | `example_vi` | Trước câu hỏi của thầy giáo, cậu ấy suy nghĩ một lát rồi bình tĩnh trả lời. | Tiểu Minh suy nghĩ kỹ một hồi lâu rồi mới trả lời câu hỏi của thầy giáo. |
| 820298 | HSK 3 | `借` | `example_zh` | 我忘了带水笔，先跟你借支笔填一下表格好吗？ | 我忘带笔了，能借你的用一下吗？ |
| 820298 | HSK 3 | `借` | `example_pinyin` | Wǒ wàng le dài shuǐbǐ, xiān gēn nǐ jiè zhī bǐ tián yíxià biǎogé hǎo ma? | Wǒ wàng dài bǐ le, néng jiè nǐ de yòng yíxià ma? |
| 820298 | HSK 3 | `借` | `example_vi` | Mình quên mang bút nước rồi, cho mình mượn cây bút điền tờ đơn này chút nhé? | Mình quên mang bút rồi, có thể mượn bút của bạn dùng một lát không? |
| 820299 | HSK 3 | `成绩` | `example_zh` | 经过半年的努力复习，这次她的考试成绩明显提高了。 | 她每天都很努力复习，这次考试成绩非常好。 |
| 820299 | HSK 3 | `成绩` | `example_pinyin` | Jīngguò bàn nián de nǔlì fùxí, zhè cì tā de kǎoshì chéngjì míngxiǎn tígāo le. | Tā měitiān dōu hěn nǔlì fùxí, zhè cì kǎoshì chéngjì fēicháng hǎo. |
| 820299 | HSK 3 | `成绩` | `example_vi` | Sau nửa năm nỗ lực ôn luyện, lần này điểm thi của cô ấy tăng lên rõ rệt. | Ngày nào cô ấy cũng chăm chỉ ôn tập, lần thi này kết quả rất cao. |
| 820300 | HSK 2 | `出` | `example_zh` | 下了地铁以后，请从东北口出站。 | 坐地铁的时候，请从前面那个门出站。 |
| 820300 | HSK 2 | `出` | `example_pinyin` | Xià le dìtiě yǐhòu, qǐng cóng dōngběikǒu chū zhàn. | Zuò dìtiě de shíhou, qǐng cóng qiánmiàn nàge mén chū zhàn. |
| 820300 | HSK 2 | `出` | `example_vi` | Xuống tàu điện ngầm xong, xin vui lòng ra ga theo cửa Đông Bắc. | Khi đi tàu điện ngầm, xin hãy ra ga theo cửa phía trước kia. |
| 820302 | HSK 3 | `报纸` | `example_zh` | 爷爷每天早饭后喜欢戴上老花镜看看当天的报纸。 | 爷爷每天早饭后喜欢一边喝绿茶，一边看报纸。 |
| 820302 | HSK 3 | `报纸` | `example_pinyin` | Yéye měitiān zǎofàn hòu xǐhuan dàishàng lǎohuājìng kànkan dāngtiān de bàozhǐ. | Yéye měitiān zǎofàn hòu xǐhuan yìbiān hē lǜchá, yìbiān kàn bàozhǐ. |
| 820302 | HSK 3 | `报纸` | `example_vi` | Ông nội mỗi sáng sau bữa điểm tâm thích đeo kính lão đọc tờ báo trong ngày. | Ông nội mỗi sáng sau bữa điểm tâm thích vừa uống trà xanh vừa đọc báo. |
| 820304 | HSK 2 | `累` | `example_zh` | 爬到山顶虽然有点儿累，但是看到风景就值了。 | 哥哥今天上班太累了，晚上九点就去睡觉了。 |
| 820304 | HSK 2 | `累` | `example_pinyin` | Pádào shāndǐng suīrán yǒudiǎnr lèi, dànshì kàndào fēngjǐng jiù zhí le. | Gēge jīntiān shàngbān tài lèi le, wǎnshang jiǔ diǎn jiù qù shuìjiào le. |
| 820304 | HSK 2 | `累` | `example_vi` | Leo tới đỉnh núi tuy hơi mệt, nhưng ngắm được cảnh đẹp thì rất đáng công. | Hôm nay anh trai đi làm mệt quá, chín giờ tối đã đi ngủ rồi. |
| 820305 | HSK 2 | `懂` | `example_zh` | 这段话的意思我已经完全听懂了。 | 老师写的这几个汉字我都看懂了。 |
| 820305 | HSK 2 | `懂` | `example_pinyin` | Zhè duàn huà de yìsi wǒ yǐjīng wánquán tīngdǒng le. | Lǎoshī xiě de zhè jǐ gè Hànzì wǒ dōu kàndǒng le. |
| 820305 | HSK 2 | `懂` | `example_vi` | Ý của đoạn nói này tôi đã nghe hiểu hoàn toàn rồi. | Mấy chữ Hán thầy viết tôi đều đọc hiểu hết rồi. |
| 820307 | HSK 1 | `知道` | `example_zh` | 你知道明天考试的具体时间吗？ | 你知道王老师现在在哪里吗？ |
| 820307 | HSK 1 | `知道` | `example_pinyin` | Nǐ zhīdào míngtiān kǎoshì de jùtǐ shíjiān ma? | Nǐ zhīdào Wáng lǎoshī xiànzài zài nǎlǐ ma? |
| 820307 | HSK 1 | `知道` | `example_vi` | Bạn có biết thời gian cụ thể của kỳ thi ngày mai không? | Bạn có biết hiện giờ thầy Vương đang ở đâu không? |
| 820308 | HSK 3 | `影响` | `example_zh` | 长期睡眠不足不仅影响工作效率，还会伤害身体健康。 | 如果晚上睡得太晚，就会影响明天的工作和学习。 |
| 820308 | HSK 3 | `影响` | `example_pinyin` | Chángqī shuìmián bùzú bùjǐn yǐngxiǎng gōngzuò xiàolǜ, hái huì shānghài shēntǐ jiànkāng. | Rúguǒ wǎnshang shuì de tài wǎn, jiù huì yǐngxiǎng míngtiān de gōngzuò hé xuéxí. |
| 820308 | HSK 3 | `影响` | `example_vi` | Thiếu ngủ kéo dài không chỉ ảnh hưởng hiệu suất làm việc mà còn hại sức khỏe. | Nếu buổi tối ngủ muộn quá thì sẽ ảnh hưởng đến công việc và học tập ngày mai. |
| 820310 | HSK 6 | `履行` | `han_viet` | Lữ hành | Lý hành |
| 820315 | HSK 3 | `环境` | `example_zh` | 保护自然环境需要我们每个人的点滴行动。 | 我们学校的环境非常干净、安静，我很喜欢在这里读书。 |
| 820315 | HSK 3 | `环境` | `example_pinyin` | Bǎohù zìrán huánjìng xūyào wǒmen měi gè rén de diǎndī xíngdòng. | Wǒmen xuéxiào de huánjìng fēicháng gānjìng, ānjìng, wǒ hěn xǐhuan zài zhèlǐ dúshū. |
| 820315 | HSK 3 | `环境` | `example_vi` | Bảo vệ môi trường tự nhiên đòi hỏi từng hành động nhỏ của mỗi chúng ta. | Môi trường trường học của chúng tôi rất sạch sẽ và yên tĩnh, tôi rất thích học ở đây. |
| 820316 | HSK 1 | `我们` | `example_zh` | 我们明天上午一起去书店吧。 | 今天中午我们都在学校吃饭。 |
| 820316 | HSK 1 | `我们` | `example_pinyin` | Wǒmen míngtiān shàngwǔ yìqǐ qù shūdiàn ba. | Jīntiān zhōngwǔ wǒmen dōu zài xuéxiào chīfàn. |
| 820316 | HSK 1 | `我们` | `example_vi` | Sáng mai chúng ta cùng đi hiệu sách nhé. | Trưa nay chúng tôi đều ăn cơm ở trường. |
| 820319 | HSK 1 | `可以` | `example_zh` | 请问，教室里可以使用词典吗？ | 我可以坐在这里看书吗？ |
| 820319 | HSK 1 | `可以` | `example_pinyin` | Qǐngwèn, jiàoshì lǐ kěyǐ shǐyòng cídiǎn ma? | Wǒ kěyǐ zuò zài zhèlǐ kànshū ma? |
| 820319 | HSK 1 | `可以` | `example_vi` | Xin hỏi, trong lớp có được phép sử dụng từ điển không ạ? | Tôi có thể ngồi ở đây đọc sách không? |
| 820322 | HSK 2 | `错` | `example_zh` | 发现自己算错账以后，他立刻向客户道了歉。 | 对不起，我今天来错教室了。 |
| 820322 | HSK 2 | `错` | `example_pinyin` | Fāxiàn zìjǐ suàncuò zhàng yǐhòu, tā lìkè xiàng kèhù dào le qiàn. | Duìbuqǐ, wǒ jīntiān lái cuò jiàoshì le. |
| 820322 | HSK 2 | `错` | `example_vi` | Khi phát hiện bản thân tính nhầm tiền, anh ấy lập tức xin lỗi khách hàng. | Xin lỗi, hôm nay em vào nhầm phòng học rồi. |
| 820327 | HSK 1 | `真` | `example_zh` | 你写的这篇游记真生动，看完了我也想去旅游。 | 这个电影院非常大，真漂亮！ |
| 820327 | HSK 1 | `真` | `example_pinyin` | Nǐ xiě de zhè piān yóujì zhēn shēngdòng, kànwán le wǒ yě xiǎng qù lǚyóu. | Zhège diànyǐngyuàn fēicháng dà, zhēn piàoliang! |
| 820327 | HSK 1 | `真` | `example_vi` | Bài du ký bạn viết thật sinh động, đọc xong tôi cũng muốn đi du lịch. | Rạp chiếu phim này rất rộng, đẹp thật đấy! |
| 820328 | HSK 3 | `搬` | `example_zh` | 这张实木书柜太沉了，咱们两个人一起搬吧。 | 这张大桌子太大了，咱们两个人一起搬吧。 |
| 820328 | HSK 3 | `搬` | `example_pinyin` | Zhè zhāng shímù shūguì tài chén le, zánmen liǎng gè rén yìqǐ bān ba. | Zhè zhāng dà zhuōzi tài dà le, zánmen liǎng gè rén yìqǐ bān ba. |
| 820328 | HSK 3 | `搬` | `example_vi` | Chiếc tủ sách gỗ thịt này nặng lắm, hai chúng mình cùng khiêng nhé. | Chiếc bàn lớn này to quá, hai tụi mình cùng nhau khiêng nhé. |
| 820329 | HSK 1 | `九` | `example_zh` | 图书馆晚上九点才关门。 | 晚上九点半弟弟去睡觉了。 |
| 820329 | HSK 1 | `九` | `example_pinyin` | Túshūguǎn wǎnshang jiǔ diǎn cái guānmén. | Wǎnshang jiǔ diǎn bàn dìdi qù shuìjiào le. |
| 820329 | HSK 1 | `九` | `example_vi` | Thư viện đến chín giờ tối mới đóng cửa. | Chín giờ rưỡi tối em trai đi ngủ rồi. |
| 820331 | HSK 2 | `洗` | `example_zh` | 买回来的葡萄先用清水洗干净再吃。 | 这些新苹果我昨天已经洗好了，现在就吃吧。 |
| 820331 | HSK 2 | `洗` | `example_pinyin` | Mǎi huílai de pútao xiān yòng qīngshuǐ xǐ gānjìng zài chī. | Zhèxiē xīn píngguǒ wǒ zuótiān yǐjīng xǐhǎo le, xiànzài jiù chī ba. |
| 820331 | HSK 2 | `洗` | `example_vi` | Nho mua về rửa sạch bằng nước trước rồi hãy ăn. | Chỗ táo mới này hôm qua mình đã rửa sạch rồi, bây giờ ăn luôn đi. |
| 820332 | HSK 1 | `这` | `example_zh` | 这是我朋友从中国寄来的茶叶。 | 这是我的新手机，那是姐姐的。 |
| 820332 | HSK 1 | `这` | `example_pinyin` | Zhè shì wǒ péngyou cóng Zhōngguó jì lái de cháyè. | Zhè shì wǒ de xīn shǒujī, nà shì jiějie de. |
| 820332 | HSK 1 | `这` | `example_vi` | Đây là lá trà bạn mình gửi từ Trung Quốc sang. | Đây là điện thoại mới của tôi, kia là của chị gái. |
| 820333 | HSK 1 | `一` | `example_zh` | 每天早上我喝一杯热牛奶。 | 哥哥买了一本新书和两个包子。 |
| 820333 | HSK 1 | `一` | `example_pinyin` | Měitiān zǎoshang wǒ hē yì bēi rè niúnǎi. | Gēge mǎi le yì běn xīn shū hé liǎng gè bāozi. |
| 820333 | HSK 1 | `一` | `example_vi` | Mỗi sáng tôi uống một ly sữa bò nóng. | Anh trai đã mua một quyển sách mới và hai cái bánh bao. |
| 820334 | HSK 3 | `女人` | `example_zh` | 独立自信的女人往往最有魅力。 | 那个穿黄色上衣的女人是我阿姨的同事。 |
| 820334 | HSK 3 | `女人` | `example_pinyin` | Dúlì zìxìn de nǚrén wǎngwǎng zuì yǒu mèilì. | Nàge chuān huángsè shàngyī de nǚrén shì wǒ āyí de tóngshì. |
| 820334 | HSK 3 | `女人` | `example_vi` | Người phụ nữ độc lập và tự tin thường cuốn hút nhất. | Người phụ nữ mặc áo màu vàng kia là đồng nghiệp của dì tôi. |
| 820335 | HSK 1 | `多` | `example_zh` | 平时多听多说，你的口语很快就会进步。 | 今天来商店买东西的人真多。 |
| 820335 | HSK 1 | `多` | `example_pinyin` | Píngshí duō tīng duō shuō, nǐ de kǒuyǔ hěn kuài jiù huì jìnbù. | Jīntiān lái shāngdiàn mǎi dōngxi de rén zhēn duō. |
| 820335 | HSK 1 | `多` | `example_vi` | Ngày thường nghe nhiều nói nhiều, khẩu ngữ của bạn sẽ tiến bộ nhanh thôi. | Hôm nay người đến cửa hàng mua đồ đông thật đấy. |
| 820336 | HSK 1 | `正在` | `example_zh` | 妈妈正在厨房里准备今晚的菜。 | 妈妈正在房间里做饭呢。 |
| 820336 | HSK 1 | `正在` | `example_pinyin` | Māma zhèngzài chúfáng lǐ zhǔnbèi jīnwǎn de cài. | Māma zhèngzài fángjiān lǐ zuò fàn ne. |
| 820336 | HSK 1 | `正在` | `example_vi` | Mẹ đang ở trong bếp chuẩn bị món ăn cho tối nay. | Mẹ đang nấu cơm trong phòng đấy. |
| 820343 | HSK 3 | `而且` | `example_zh` | 这家社区食堂的饭菜不仅健康卫生，而且价格十分亲民。 | 这家饭馆的菜不但便宜，而且非常好吃、干净。 |
| 820343 | HSK 3 | `而且` | `example_pinyin` | Zhè jiā shèqū shítáng de fàncài bùjǐn jiànkāng wèishēng, érqiě jiàgé shífēn qīnmín. | Zhè jiā fànguǎn de cài búdàn piányi, érqiě fēicháng hǎochī, gānjìng. |
| 820343 | HSK 3 | `而且` | `example_vi` | Cơm ở nhà ăn cộng đồng này không những sạch sẽ lành mạnh mà giá cả còn rất phải chăng. | Món ăn của quán cơm này không những rẻ mà còn rất ngon và sạch sẽ. |
| 820344 | HSK 1 | `件` | `example_zh` | 姐姐今天穿的那件新大衣很漂亮。 | 我买了一件新衣服，真好看！ |
| 820344 | HSK 1 | `件` | `example_pinyin` | Jiějie jīntiān chuān de nà jiàn xīn dàyī hěn piàoliang. | Wǒ mǎi le yí jiàn xīn yīfu, zhēn hǎokàn! |
| 820344 | HSK 1 | `件` | `example_vi` | Chiếc áo khoác mới chị gái mặc hôm nay thật đẹp. | Tôi mới mua một chiếc áo mới, đẹp thật đấy! |
| 820345 | HSK 3 | `聪明` | `example_zh` | 这孩子不仅聪明伶俐，而且懂得尊重关心长辈。 | 这个小男孩儿不但非常聪明，而且很爱帮助别人。 |
| 820345 | HSK 3 | `聪明` | `example_pinyin` | Zhè háizi bùjǐn cōngmíng línglì, érqiě dǒngde zūnzhòng guānxīn zhǎngbèi. | Zhège xiǎo nánháir búdàn fēicháng cōngmíng, érqiě hěn ài bāngzhù biérén. |
| 820345 | HSK 3 | `聪明` | `example_vi` | Đứa bé này không chỉ thông minh lanh lợi mà còn biết kính trọng quan tâm người lớn. | Cậu bé này không chỉ rất thông minh mà còn hay giúp đỡ người khác. |
| 820346 | HSK 3 | `被` | `example_zh` | 桌上的蛋糕还没来得及拍照就被弟弟吃了一大块。 | 桌子上的蛋糕刚才被弟弟吃了一大块。 |
| 820346 | HSK 3 | `被` | `example_pinyin` | Zhuō shàng de dàngāo hái méi láidejí pāizhào jiù bèi dìdi chī le yí dà kuài. | Zhuōzi shàng de dàngāo gāngcái bèi dìdi chī le yí dà kuài. |
| 820346 | HSK 3 | `被` | `example_vi` | Chiếc bánh kem trên bàn còn chưa kịp chụp hình đã bị em trai ăn mất một miếng to. | Chiếc bánh kem trên bàn lúc nãy đã bị em trai ăn mất một miếng to. |
| 820347 | HSK 1 | `课` | `example_zh` | 今天上午我有两节汉语口语课。 | 明天上午九点我们有汉字课。 |
| 820347 | HSK 1 | `课` | `example_pinyin` | Jīntiān shàngwǔ wǒ yǒu liǎng jié Hànyǔ kǒuyǔ kè. | Míngtiān shàngwǔ jiǔ diǎn wǒmen yǒu Hànzì kè. |
| 820347 | HSK 1 | `课` | `example_vi` | Sáng nay tôi có hai tiết khẩu ngữ tiếng Trung. | Chín giờ sáng mai chúng ta có tiết chữ Hán. |
| 820350 | HSK 3 | `船` | `example_zh` | 我们在湖边租了一条小船慢慢划到对岸。 | 今天天气很好，我们坐小船去公园玩一会儿吧。 |
| 820350 | HSK 3 | `船` | `example_pinyin` | Wǒmen zài húbiān zū le yì tiáo xiǎochuán mànmàn huádào duì'àn. | Jīntiān tiānqì hěn hǎo, wǒmen zuò xiǎochuán qù gōngyuán wán yíhuìr ba. |
| 820350 | HSK 3 | `船` | `example_vi` | Chúng tôi thuê một chiếc thuyền nhỏ bên hồ từ từ chèo sang bờ bên kia. | Hôm nay thời tiết đẹp lắm, tụi mình đi thuyền nhỏ ra công viên chơi một lát nhé. |
| 820351 | HSK 3 | `热情` | `example_zh` | 这家农家乐的老板非常热情，招待客人就像自家人一样。 | 新来的邻居非常热情，常常请我们到她家做客。 |
| 820351 | HSK 3 | `热情` | `example_pinyin` | Zhè jiā nóngjiālè de lǎobǎn fēicháng rèqíng, zhāodài kèrén jiù xiàng zìjiārén yíyàng. | Xīn lái de línjū fēicháng rèqíng, chángcháng qǐng wǒmen dào tā jiā zuòkè. |
| 820351 | HSK 3 | `热情` | `example_vi` | Ông chủ quán miệt vườn này rất niềm nở, đón tiếp khách như người nhà vậy. | Hàng xóm mới tới rất nhiệt tình, hay mời chúng tôi sang nhà chơi. |
| 820352 | HSK 3 | `除了` | `example_zh` | 除了周末加班以外，他平时下班后总去体育馆游泳。 | 除了周末有事以外，他平时下班后总去体育馆游泳。 |
| 820352 | HSK 3 | `除了` | `example_pinyin` | Chúle zhōumò jiābān yǐwài, tā píngshí xiàbān hòu zǒng qù tǐyùguǎn yóuyǒng. | Chúle zhōumò yǒushì yǐwài, tā píngshí xiàbān hòu zǒng qù tǐyùguǎn yóuyǒng. |
| 820352 | HSK 3 | `除了` | `example_vi` | Trừ những hôm tăng ca cuối tuần, ngày thường tan làm anh ấy luôn đi bơi ở nhà thi đấu. | Trừ những hôm cuối tuần có việc bận, ngày thường tan làm anh ấy luôn đi bơi ở nhà thi đấu. |
| 820355 | HSK 1 | `好吃` | `example_zh` | 这家店做的北京烤鸭特别好吃。 | 这家饭店的饺子非常好吃！ |
| 820355 | HSK 1 | `好吃` | `example_pinyin` | Zhè jiā diàn zuò de Běijīng kǎoyā tèbié hǎochī. | Zhè jiā fàndiàn de jiǎozi fēicháng hǎochī! |
| 820355 | HSK 1 | `好吃` | `example_vi` | Vịt quay Bắc Kinh ở quán này làm ngon đặc biệt. | Sủi cảo ở nhà hàng này ngon tuyệt vời! |
| 820361 | HSK 3 | `城市` | `example_zh` | 这是一座交通便利又充满活力的海滨城市。 | 这是一个很大的城市，地铁和公交车都很方便。 |
| 820361 | HSK 3 | `城市` | `example_pinyin` | Zhè shì yí zuò jiāotōng biànlì yòu chōngmǎn huólì de hǎibīn chéngshì. | Zhè shì yí gè hěn dà de chéngshì, dìtiě hé gōngjiāochē dōu hěn fāngbiàn. |
| 820361 | HSK 3 | `城市` | `example_vi` | Đây là một thành phố ven biển giao thông thuận tiện và tràn đầy sức sống. | Đây là một thành phố rất lớn, tàu điện ngầm và xe buýt đều rất thuận tiện. |
| 820362 | HSK 3 | `参加` | `example_zh` | 下个月学校举办汉语演讲比赛，你想报名参加吗？ | 下个月学校有运动会，你想参加什么比赛？ |
| 820362 | HSK 3 | `参加` | `example_pinyin` | Xià gè yuè xuéxiào jǔbàn Hànyǔ yǎnjiǎng bǐsài, nǐ xiǎng bàomíng cānjiā ma? | Xià gè yuè xuéxiào yǒu yùndònghuì, nǐ xiǎng cānjiā shénme bǐsài? |
| 820362 | HSK 3 | `参加` | `example_vi` | Tháng sau trường tổ chức thi hùng biện tiếng Trung, bạn có muốn đăng ký tham gia không? | Tháng sau trường có hội thao, bạn muốn tham gia thi đấu môn gì? |
| 820367 | HSK 3 | `不但` | `example_zh` | 她不但汉语口语流利，而且还能工整地写一笔漂亮汉字。 | 她不但汉语说得好，而且写字也很干净、好看。 |
| 820367 | HSK 3 | `不但` | `example_pinyin` | Tā búdàn Hànyǔ kǒuyǔ liúlì, érqiě hái néng gōngzhěng de xiě yì bǐ piàoliang Hànzì. | Tā búdàn Hànyǔ shuō de hǎo, érqiě xiězì yě hěn gānjìng, hǎokàn. |
| 820367 | HSK 3 | `不但` | `example_vi` | Cô ấy không chỉ nói tiếng Trung lưu loát mà còn viết được chữ Hán rất ngay ngắn đẹp đẽ. | Cô ấy không chỉ nói tiếng Hán giỏi mà viết chữ cũng rất sạch đẹp. |
| 820368 | HSK 3 | `努力` | `example_zh` | 世界上很少有一步登天的事，成绩往往来自平时的努力。 | 只要平时每天努力学习，下一次考试就一定能做好。 |
| 820368 | HSK 3 | `努力` | `example_pinyin` | Shìjiè shàng hěn shǎo yǒu yíbù-dēngtiān de shì, chéngjì wǎngwǎng láizì píngshí de nǔlì. | Zhǐyào píngshí měitiān nǔlì xuéxí, xià yí cì kǎoshì jiù yídìng néng zuòhǎo. |
| 820368 | HSK 3 | `努力` | `example_vi` | Trên đời hiếm có thành công tự nhiên mà đến, kết quả thường bắt nguồn từ sự nỗ lực hằng ngày. | Chỉ cần ngày thường chăm chỉ học tập mỗi ngày thì kỳ thi tới nhất định sẽ làm tốt. |
| 820369 | HSK 1 | `大` | `example_zh` | 这间教室又大又亮，能坐五十个学生。 | 这个大医院有很多好医生。 |
| 820369 | HSK 1 | `大` | `example_pinyin` | Zhè jiān jiàoshì yòu dà yòu liàng, néng zuò wǔshí gè xuéshēng. | Zhège dà yīyuàn yǒu hěn duō hǎo yīshēng. |
| 820369 | HSK 1 | `大` | `example_vi` | Phòng học này vừa rộng vừa sáng, có thể chứa năm mươi học sinh. | Bệnh viện lớn này có rất nhiều bác sĩ giỏi. |
| 820371 | HSK 2 | `进` | `example_zh` | 请进教室，课马上就要开始了。 | 时间不早了，请同学们进教室上课吧。 |
| 820371 | HSK 2 | `进` | `example_pinyin` | Qǐng jìn jiàoshì, kè mǎshàng jiù yào kāishǐ le. | Shíjiān bù zǎo le, qǐng tóngxuémen jìn jiàoshì shàngkè ba. |
| 820371 | HSK 2 | `进` | `example_vi` | Mời vào lớp học, tiết học sắp bắt đầu rồi. | Không còn sớm nữa đâu, mời các bạn học vào lớp học đi. |
| 820374 | HSK 1 | `桌子` | `example_zh` | 哥哥买了一张宽大的木头桌子放在书房。 | 小猫正在大桌子下睡觉呢。 |
| 820374 | HSK 1 | `桌子` | `example_pinyin` | Gēge mǎi le yì zhāng kuāndà de mùtou zhuōzi fàng zài shūfáng. | Xiǎo māo zhèngzài dà zhuōzi xià shuìjiào ne. |
| 820374 | HSK 1 | `桌子` | `example_vi` | Anh trai mua một chiếc bàn gỗ rộng đặt trong phòng đọc sách. | Chú mèo con đang ngủ dưới chiếc bàn lớn kia kìa. |
| 820379 | HSK 3 | `男人` | `example_zh` | 那个站在窗边抽烟的男人是我表哥的同事。 | 站在学校门口那边的那个男人是我爸爸的朋友。 |
| 820379 | HSK 3 | `男人` | `example_pinyin` | Nàge zhàn zài chuāngbiān chōuyān de nánrén shì wǒ biǎogē de tóngshì. | Zhàn zài xuéxiào ménkǒu nàbian de nàge nánrén shì wǒ bàba de péngyou. |
| 820379 | HSK 3 | `男人` | `example_vi` | Người đàn ông đứng bên cửa sổ kia là đồng nghiệp của anh họ tôi. | Người đàn ông đứng bên cổng trường kia là bạn của bố tôi. |
| 820383 | HSK 1 | `零` | `example_zh` | 现在是十点零五分，我们快走吧。 | 现在是九点零五分，我们去上学吧。 |
| 820383 | HSK 1 | `零` | `example_pinyin` | Xiànzài shì shí diǎn líng wǔ fēn, wǒmen kuài zǒu ba. | Xiànzài shì jiǔ diǎn líng wǔ fēn, wǒmen qù shàngxué ba. |
| 820383 | HSK 1 | `零` | `example_vi` | Bây giờ là mười giờ năm phút, chúng ta đi nhanh thôi. | Bây giờ là chín giờ năm phút, chúng ta đi học thôi. |
| 820385 | HSK 1 | `字` | `example_zh` | 他的毛笔字写得非常漂亮。 | 我今天学会了三个新字。 |
| 820385 | HSK 1 | `字` | `example_pinyin` | Tā de máobǐzì xiě de fēicháng piàoliang. | Wǒ jīntiān xuéhuì le sān gè xīn zì. |
| 820385 | HSK 1 | `字` | `example_vi` | Chữ thư pháp bằng bút lông của anh ấy viết cực kỳ đẹp. | Hôm nay mình đã học được ba chữ mới rồi. |
| 820388 | HSK 3 | `办公室` | `example_zh` | 财务办公室在二楼东侧，进门左手第一间就是。 | 老师正在办公室里看学生的作业呢。 |
| 820388 | HSK 3 | `办公室` | `example_pinyin` | Cáiwù bàngōngshì zài èr lóu dōngcè, jìnmén zuǒshǒu dì yī jiān jiùshì. | Lǎoshī zhèngzài bàngōngshì lǐ kàn xuéshēng de zuòyè ne. |
| 820388 | HSK 3 | `办公室` | `example_vi` | Phòng kế toán ở phía đông tầng hai, vừa bước vào là phòng đầu tiên bên tay trái. | Thầy giáo đang xem bài tập của học sinh trong văn phòng đấy. |
| 820389 | HSK 1 | `吧` | `example_zh` | 天气这么冷，我们回家喝杯热茶吧。 | 外边下雨了，我们在家里看电影吧！ |
| 820389 | HSK 1 | `吧` | `example_pinyin` | Tiānqì zhème lěng, wǒmen huíjiā hē bēi rè chá ba. | Wàibian xià yǔ le, wǒmen zài jiālǐ kàn diànyǐng ba! |
| 820389 | HSK 1 | `吧` | `example_vi` | Trời lạnh thế này, chúng ta về nhà uống cốc trà nóng đi nhé. | Bên ngoài trời mưa rồi, tụi mình ở nhà xem phim đi! |
| 820392 | HSK 1 | `给` | `example_zh` | 请帮我把这份通知发给每一位同事。 | 爸爸给我买了一本新书！ |
| 820392 | HSK 1 | `给` | `example_pinyin` | Qǐng bāng wǒ bǎ zhè fèn tōngzhī fā gěi měi yí wèi tóngshì. | Bàba gěi wǒ mǎi le yì běn xīn shū! |
| 820392 | HSK 1 | `给` | `example_vi` | Vui lòng giúp tôi gửi thông báo này tới từng đồng nghiệp. | Bố đã mua cho tôi một quyển sách mới! |
| 820394 | HSK 2 | `鱼` | `example_zh` | 弟弟最喜欢吃爸爸做的糖醋鱼。 | 妈妈做的鱼非常好吃，哥哥也很爱吃。 |
| 820394 | HSK 2 | `鱼` | `example_pinyin` | Dìdi zuì xǐhuan chī bàba zuò de tángcùyú. | Māma zuò de yú fēicháng hǎochī, gēge yě hěn ài chī. |
| 820394 | HSK 2 | `鱼` | `example_vi` | Em trai thích ăn nhất món cá sốt chua ngọt bố nấu. | Món cá mẹ nấu rất ngon, anh trai cũng rất thích ăn. |
| 820399 | HSK 1 | `元` | `example_zh` | 一张火车票要两百元。 | 这件衣服两百元，太贵了！ |
| 820399 | HSK 1 | `元` | `example_pinyin` | Yì zhāng huǒchēpiào yào liǎng bǎi yuán. | Zhè jiàn yīfu liǎng bǎi yuán, tài guì le! |
| 820399 | HSK 1 | `元` | `example_vi` | Một tấm vé tàu hỏa giá hai trăm tệ. | Chiếc áo này hai trăm tệ, đắt quá đi! |
| 820403 | HSK 1 | `呢` | `example_zh` | 我的词典放在书包里，你的呢？ | 我有两只小狗，你呢？你喜欢小狗吗？ |
| 820403 | HSK 1 | `呢` | `example_pinyin` | Wǒ de cídiǎn fàng zài shūbāo lǐ, nǐ de ne? | Wǒ yǒu liǎng zhī xiǎo gǒu, nǐ ne? Nǐ xǐhuan xiǎo gǒu ma? |
| 820403 | HSK 1 | `呢` | `example_vi` | Từ điển của mình để trong cặp sách, còn của bạn đâu? | Mình có hai chú cún con, còn bạn thì sao? Bạn có thích cún con không? |
| 820404 | HSK 3 | `空调` | `example_zh` | 夏天开空调时把温度调到二十六度既舒服又省电。 | 夏天天气很热，在房间里开一会儿空调真舒服。 |
| 820404 | HSK 3 | `空调` | `example_pinyin` | Xiàtiān kāi kōngtiáo shí bǎ wēndù tiáodào èrshíliù dù jì shūfu yòu shěngdiàn. | Xiàtiān tiānqì hěn rè, zài fángjiān lǐ kāi yíhuìr kōngtiáo zhēn shūfu. |
| 820404 | HSK 3 | `空调` | `example_vi` | Mùa hè bật điều hòa để nhiệt độ 26 độ vừa dễ chịu vừa tiết kiệm điện. | Mùa hè trời nóng lắm, bật điều hòa một lát trong phòng thật dễ chịu. |
| 820405 | HSK 3 | `照顾` | `example_zh` | 妈妈生病住院期间，姐姐每天下班后都在病床前照顾她。 | 奶奶最近生病住院了，妈妈天天去医院照顾她。 |
| 820405 | HSK 3 | `照顾` | `example_pinyin` | Māma shēngbìng zhùyuàn qījiān, jiějie měitiān xiàbān hòu dōu zài bìngchuáng qián zhàogù tā. | Nǎinai zuìjìn shēngbìng zhùyuàn le, māma tiāntiān qù yīyuàn zhàogù tā. |
| 820405 | HSK 3 | `照顾` | `example_vi` | Suốt thời gian mẹ nằm viện, chị gái ngày nào tan làm cũng túc trực chăm sóc bên giường. | Dạo này bà nội bị ốm phải nằm viện, ngày nào mẹ cũng tới bệnh viện chăm sóc bà. |
| 820406 | HSK 1 | `会` | `example_zh` | 妹妹刚学两个月，就会自己包饺子了。 | 我会说汉语，也会做中国菜。 |
| 820406 | HSK 1 | `会` | `example_pinyin` | Mèimei gāng xué liǎng gè yuè, jiù huì zìjǐ bāo jiǎozi le. | Wǒ huì shuō Hànyǔ, yě huì zuò Zhōngguó cài. |
| 820406 | HSK 1 | `会` | `example_vi` | Em gái mới học hai tháng mà đã biết tự gói sủi cảo rồi. | Tôi biết nói tiếng Hán, cũng biết nấu món Trung Quốc nữa. |
| 820407 | HSK 1 | `外` | `example_zh` | 下雪的时候，窗外一片雪白。 | 我在房间里看书，弟弟在房间外玩。 |
| 820407 | HSK 1 | `外` | `example_pinyin` | Xià xuě de shíhou, chuāng wài yí piàn xuěbái. | Wǒ zài fángjiān lǐ kànshū, dìdi zài fángjiān wài wán. |
| 820407 | HSK 1 | `外` | `example_vi` | Khi tuyết rơi, bên ngoài cửa sổ trắng xóa một màu. | Mình đọc sách trong phòng, còn em trai chơi ở bên ngoài phòng. |
| 820408 | HSK 1 | `十` | `example_zh` | 他已经学习汉语十个月了。 | 这本汉语书要十块钱。 |
| 820408 | HSK 1 | `十` | `example_pinyin` | Tā yǐjīng xuéxí Hànyǔ shí gè yuè le. | Zhè běn Hànyǔ shū yào shí kuài qián. |
| 820408 | HSK 1 | `十` | `example_vi` | Anh ấy đã học tiếng Trung được mười tháng rồi. | Quyển sách tiếng Hán này giá mười tệ. |
| 820409 | HSK 3 | `护照` | `example_zh` | 去国外旅游前一定要检查护照和签证是不是还在有效期内。 | 出国旅游以前，一定要检查护照和机票拿好了没有。 |
| 820409 | HSK 3 | `护照` | `example_pinyin` | Qù guówài lǚyóu qián yídìng yào jiǎnchá hùzhào hé qiānzhèng shì bu shì hái zài yǒuxiàoqī nèi. | Chūguó lǚyóu yǐqián, yídìng yào jiǎnchá hùzhào hé jīpiào náhǎo le méiyǒu. |
| 820409 | HSK 3 | `护照` | `example_vi` | Trước khi du lịch nước ngoài nhớ kiểm tra hộ chiếu và thị thực xem còn hạn hay không. | Trước khi đi du lịch nước ngoài, nhất định phải kiểm tra xem đã cầm hộ chiếu và vé máy bay chưa. |
| 820410 | HSK 1 | `五` | `example_zh` | 从我家到学校坐车只要五分钟。 | 我家有五口人，我们都很高兴。 |
| 820410 | HSK 1 | `五` | `example_pinyin` | Cóng wǒ jiā dào xuéxiào zuòchē zhǐ yào wǔ fēnzhōng. | Wǒ jiā yǒu wǔ kǒu rén, wǒmen dōu hěn gāoxìng. |
| 820410 | HSK 1 | `五` | `example_vi` | Từ nhà tôi đến trường đi xe chỉ mất năm phút. | Nhà tôi có năm người, chúng tôi đều rất vui vẻ. |
| 820414 | HSK 2 | `从` | `example_zh` | 从下周一开始，图书馆的开放时间会延长一小时。 | 我每天上午八点从家里坐公交车去上班。 |
| 820414 | HSK 2 | `从` | `example_pinyin` | Cóng xià zhōuyī kāishǐ, túshūguǎn de kāifàng shíjiān huì yáncháng yì xiǎoshí. | Wǒ měitiān shàngwǔ bā diǎn cóng jiālǐ zuò gōngjiāochē qù shàngbān. |
| 820414 | HSK 2 | `从` | `example_vi` | Bắt đầu từ thứ Hai tuần sau, giờ mở cửa thư viện sẽ kéo dài thêm một tiếng. | Mỗi ngày tám giờ sáng tôi đi xe buýt từ nhà tới chỗ làm. |
| 820416 | HSK 1 | `吗` | `example_zh` | 请问这附近有公共汽车站吗？ | 你明天上午要去商店买东西吗？ |
| 820416 | HSK 1 | `吗` | `example_pinyin` | Qǐngwèn zhè fùjìn yǒu gōnggòng qìchēzhàn ma? | Nǐ míngtiān shàngwǔ yào qù shāngdiàn mǎi dōngxi ma? |
| 820416 | HSK 1 | `吗` | `example_vi` | Xin hỏi quanh đây có bến xe buýt không ạ? | Sáng mai bạn có đi cửa hàng mua đồ không? |
| 820417 | HSK 3 | `检查` | `example_zh` | 爷爷每年秋天都会按预约去医院做一次全面体检检查。 | 今天下午王老师要检查大家的汉语笔记本和作业。 |
| 820417 | HSK 3 | `检查` | `example_pinyin` | Yéye měinián qiūtiān dōu huì àn yùyuē qù yīyuàn zuò yí cì quánmiàn tǐjiǎn jiǎnchá. | Jīntiān xiàwǔ Wáng lǎoshī yào jiǎnchá dàjiā de Hànyǔ bǐjìběn hé zuòyè. |
| 820417 | HSK 3 | `检查` | `example_vi` | Mỗi mùa thu ông nội đều tới bệnh viện kiểm tra sức khỏe tổng quát theo lịch hẹn. | Chiều nay thầy Vương sẽ kiểm tra vở ghi tiếng Hán và bài tập của mọi người. |
| 820418 | HSK 3 | `兴趣` | `example_zh` | 兴趣是最好的老师，找到热爱能让人学习更有动力。 | 弟弟从小就对历史和体育非常感兴趣。 |
| 820418 | HSK 3 | `兴趣` | `example_pinyin` | Xìngqù shì zuìhǎo de lǎoshī, zhǎodào rè'ài néng ràng rén xuéxí gèng yǒu dònglì. | Dìdi cóngxiǎo jiù duì lìshǐ hé tǐyù fēicháng gǎn xìngqù. |
| 820418 | HSK 3 | `兴趣` | `example_vi` | Hứng thú là người thầy tốt nhất, tìm thấy đam mê sẽ giúp việc học có thêm động lực. | Em trai từ nhỏ đã rất có hứng thú với lịch sử và thể thao. |
| 820419 | HSK 1 | `在` | `example_zh` | 爸爸不在客厅，他在阳台给花浇水呢。 | 小李现在不在家，他在学校看书呢。 |
| 820419 | HSK 1 | `在` | `example_pinyin` | Bàba bú zài kètīng, tā zài yángtái gěi huā jiāoshuǐ ne. | Xiǎo Lǐ xiànzài bú zài jiā, tā zài xuéxiào kànshū ne. |
| 820419 | HSK 1 | `在` | `example_vi` | Bố không ở phòng khách, bố đang tưới hoa ngoài ban công. | Tiểu Lý hiện giờ không có ở nhà, cậu ấy đang đọc sách ở trường đấy. |
| 820420 | HSK 2 | `踢` | `example_zh` | 周末下午男生们常约在草地上踢足球。 | 下午下课后，小明经常和同学一起去踢足球。 |
| 820420 | HSK 2 | `踢` | `example_pinyin` | Zhōumò xiàwǔ nánshēngmen cháng yuē zài cǎodì shàng tī zúqiú. | Xiàwǔ xiàkè hòu, Xiǎomíng jīngcháng hé tóngxué yìqǐ qù tī zúqiú. |
| 820420 | HSK 2 | `踢` | `example_vi` | Chiều cuối tuần các bạn nam hay hẹn nhau ra sân cỏ đá bóng. | Buổi chiều sau khi tan học, Tiểu Minh hay cùng bạn học đi đá bóng. |
| 820421 | HSK 1 | `要` | `example_zh` | 明天早上我要去机场接一位老朋友。 | 明天我要坐火车去北京看朋友。 |
| 820421 | HSK 1 | `要` | `example_pinyin` | Míngtiān zǎoshang wǒ yào qù jīchǎng jiē yí wèi lǎo péngyou. | Míngtiān wǒ yào zuò huǒchē qù Běijīng kàn péngyou. |
| 820421 | HSK 1 | `要` | `example_vi` | Sáng mai tôi phải ra sân bay đón một người bạn cũ. | Ngày mai tôi phải đi tàu hỏa tới Bắc Kinh thăm bạn. |
| 820422 | HSK 2 | `可能` | `example_zh` | 看天色这么暗，下午很可能会有一场大雨。 | 外面的天这么阴，今天下午可能会下大雨。 |
| 820422 | HSK 2 | `可能` | `example_pinyin` | Kàn tiānsè zhème àn, xiàwǔ hěn kěnéng huì yǒu yì chǎng dàyǔ. | Wàimiàn de tiān zhème yīn, jīntiān xiàwǔ kěnéng huì xià dàyǔ. |
| 820422 | HSK 2 | `可能` | `example_vi` | Nhìn trời tối sầm thế kia, chiều nay rất có khả năng sẽ mưa to. | Ngoài trời âm u thế này, chiều nay có lẽ sẽ mưa to đấy. |
| 820423 | HSK 1 | `找` | `example_zh` | 我在房间找了半天，终于在床边找到了眼镜。 | 我找不到我的新手机了，你知道在哪里吗？ |
| 820423 | HSK 1 | `找` | `example_pinyin` | Wǒ zài fángjiān zhǎo le bàntiān, zhōngyú zài chuángbiān zhǎodào le yǎnjìng. | Wǒ zhǎo bú dào wǒ de xīn shǒujī le, nǐ zhīdào zài nǎlǐ ma? |
| 820423 | HSK 1 | `找` | `example_vi` | Mình tìm trong phòng cả buổi, cuối cùng cũng thấy kính ở cạnh giường. | Mình tìm không thấy điện thoại mới của mình đâu cả, bạn biết ở đâu không? |
| 820424 | HSK 1 | `椅子` | `example_zh` | 房间里多放了两把椅子，方便客人坐。 | 这个大房间里有四个新椅子。 |
| 820424 | HSK 1 | `椅子` | `example_pinyin` | Fángjiān lǐ duō fàng le liǎng bǎ yǐzi, fāngbiàn kèrén zuò. | Zhège dà fángjiān lǐ yǒu sì gè xīn yǐzi. |
| 820424 | HSK 1 | `椅子` | `example_vi` | Trong phòng đặt thêm hai chiếc ghế cho khách tiện ngồi. | Trong căn phòng lớn này có bốn chiếc ghế mới. |
| 820425 | HSK 1 | `了` | `example_zh` | 外面的雨已经停了，太阳出来了。 | 我今天买了十个大苹果。 |
| 820425 | HSK 1 | `了` | `example_pinyin` | Wàimiàn de yǔ yǐjīng tíng le, tàiyáng chūlái le. | Wǒ jīntiān mǎi le shí gè dà píngguǒ. |
| 820425 | HSK 1 | `了` | `example_vi` | Mưa bên ngoài đã tạnh rồi, mặt trời ló ra rồi. | Hôm nay tôi đã mua mười quả táo to. |
| 820427 | HSK 1 | `爱` | `example_zh` | 爸爸妈妈都很爱自己的孩子。 | 我们都爱爸爸妈妈。 |
| 820427 | HSK 1 | `爱` | `example_pinyin` | Bàba māma dōu hěn ài zìjǐ de háizi. | Wǒmen dōu ài bàba māma. |
| 820427 | HSK 1 | `爱` | `example_vi` | Bố mẹ đều rất yêu thương con cái của mình. | Chúng tôi đều rất yêu bố mẹ. |
| 820428 | HSK 3 | `感冒` | `example_zh` | 秋天风大，穿得太单薄很容易着凉感冒。 | 秋天外面风大，少穿衣服很容易感冒。 |
| 820428 | HSK 3 | `感冒` | `example_pinyin` | Qiūtiān fēng dà, chuān de tài dānbó hěn róngyì zháoliáng gǎnmào. | Qiūtiān wàimiàn fēng dà, shǎo chuān yīfu hěn róngyì gǎnmào. |
| 820428 | HSK 3 | `感冒` | `example_vi` | Mùa thu gió lớn, mặc phong phanh rất dễ nhiễm lạnh bị cảm. | Mùa thu ngoài trời gió to, mặc ít áo rất dễ bị cảm lạnh. |
| 820429 | HSK 3 | `以外` | `example_zh` | 除了每天必修的专业课以外，她还选修了中国书法。 | 除了星期天以外，我每天早上都七点半去上班。 |
| 820429 | HSK 3 | `以外` | `example_pinyin` | Chúle měitiān bìxiū de zhuānyèkè yǐwài, tā hái xuǎnxiū le Zhōngguó shūfǎ. | Chúle xīngqītiān yǐwài, wǒ měitiān zǎoshang dōu qī diǎn bàn qù shàngbān. |
| 820429 | HSK 3 | `以外` | `example_vi` | Ngoài các môn chuyên ngành bắt buộc mỗi ngày, cô ấy còn chọn học thêm thư pháp Trung Quốc. | Ngoài Chủ nhật ra, sáng nào tôi cũng đi làm lúc bảy giờ rưỡi. |
| 820436 | HSK 1 | `去年` | `example_zh` | 去年冬天北方下了一场很大的雪。 | 去年十月我去了中国北京。 |
| 820436 | HSK 1 | `去年` | `example_pinyin` | Qùnián dōngtiān běifāng xià le yì chǎng hěn dà de xuě. | Qùnián shí yuè wǒ qù le Zhōngguó Běijīng. |
| 820436 | HSK 1 | `去年` | `example_vi` | Mùa đông năm ngoái miền Bắc đã có một trận tuyết rất lớn. | Tháng Mười năm ngoái tôi đã đi Bắc Kinh, Trung Quốc. |
| 820437 | HSK 3 | `决定` | `example_zh` | 思考再三之后，他决定先工作两年再去读研究生。 | 学完这学期以后，她决定明年来中国留学。 |
| 820437 | HSK 3 | `决定` | `example_pinyin` | Sīkǎo zàisān zhīhòu, tā juédìng xiān gōngzuò liǎng nián zài qù dú yánjiūshēng. | Xuéwán zhè xuéqī yǐhòu, tā juédìng míngnián lái Zhōngguó liúxué. |
| 820437 | HSK 3 | `决定` | `example_vi` | Sau khi suy nghĩ kỹ, cậu ấy quyết định đi làm hai năm trước rồi mới học tiếp thạc sĩ. | Sau khi học xong học kỳ này, cô ấy quyết định sang năm tới Trung Quốc du học. |
| 820441 | HSK 3 | `帮助` | `example_zh` | 非常感谢你这段时间给予我的耐心帮助和指导。 | 非常谢谢你这几天一直在学习上帮助我！ |
| 820441 | HSK 3 | `帮助` | `example_pinyin` | Fēicháng gǎnxiè nǐ zhè duàn shíjiān jǐyǔ wǒ de nàixīn bāngzhù hé zhǐdǎo. | Fēicháng xièxie nǐ zhè jǐ tiān yìzhí zài xuéxí shàng bāngzhù wǒ! |
| 820441 | HSK 3 | `帮助` | `example_vi` | Vô cùng cảm ơn sự giúp đỡ và chỉ dẫn tận tình của bạn suốt thời gian qua. | Rất cảm ơn bạn mấy hôm nay vẫn luôn giúp đỡ mình trong việc học! |
| 820444 | HSK 3 | `公斤` | `example_zh` | 机场规定每件免费托运行李不能超过二十公斤。 | 坐飞机时，每个人带的箱子不能比二十公斤多。 |
| 820444 | HSK 3 | `公斤` | `example_pinyin` | Jīchǎng guīdìng měi jiàn miǎnfèi tuōyùn xíngli bù néng chāoguò èrshí gōngjīn. | Zuò fēijī shí, měi gè rén dài de xiāngzi bù néng bǐ èrshí gōngjīn duō. |
| 820444 | HSK 3 | `公斤` | `example_vi` | Sân bay quy định mỗi kiện hành lý ký gửi miễn phí không được vượt quá hai mươi ki-lô-gam. | Khi đi máy bay, vali mỗi người mang theo không được nặng quá hai mươi ki-lô-gam. |
| 820445 | HSK 5 | `总之` | `example_zh` | 他既熟悉专业技术又擅长跨部门沟通，总之，她是担任项目组长的合适人选。 | 她既熟悉专业技术又擅长跨部门沟通，总之，她是担任项目组长的合适人选。 |
| 820445 | HSK 5 | `总之` | `example_pinyin` | Tā jì shúxī zhuānyè jìshù yòu shàncháng kuàbùmén gōutōng, zǒngzhī, tā shì dānrèn xiàngmù zǔzhǎng de héshì rénxuǎn. | Tā jì shúxī zhuānyè jìshù yòu shàncháng kuà bùmén gōutōng, zǒngzhī, tā shì dānrèn xiàngmù zǔzhǎng de héshì rénxuǎn. |
| 820445 | HSK 5 | `总之` | `example_vi` | Cô ấy vừa thạo chuyên môn vừa giỏi phối hợp liên phòng ban, tóm lại, cô ấy rất hợp làm trưởng nhóm dự án. | Cô ấy vừa nắm vững kỹ thuật chuyên môn vừa giỏi giao tiếp liên phòng ban, nói chung là người phù hợp đảm nhiệm vị trí trưởng nhóm dự án. |
| 820447 | HSK 3 | `奇怪` | `example_zh` | 奇怪，平时准时到达的这路公交车今天怎么还没来？ | 真奇怪，平时他七点就来了，今天怎么还没有到呢？ |
| 820447 | HSK 3 | `奇怪` | `example_pinyin` | Qíguài, píngshí zhǔnshí dàodá de zhè lù gōngjiāochē jīntiān zěnme hái méi lái? | Zhēn qíguài, píngshí tā qī diǎn jiù lái le, jīntiān zěnme hái méiyǒu dào ne? |
| 820447 | HSK 3 | `奇怪` | `example_vi` | Lạ thật, chuyến xe buýt mọi ngày vẫn tới đúng giờ hôm nay sao mãi chưa thấy đâu nhỉ? | Lạ thật đấy, bình thường bảy giờ cậu ấy đã tới rồi, sao hôm nay vẫn chưa đến nhỉ? |
| 820449 | HSK 2 | `完` | `example_zh` | 作业写完以后，你可以出去和同学玩一会儿。 | 今天上午的汉语书我已经看完了。 |
| 820449 | HSK 2 | `完` | `example_pinyin` | Zuòyè xiěwán yǐhòu, nǐ kěyǐ chūqù hé tóngxué wán yíhuìr. | Jīntiān shàngwǔ de Hànyǔ shū wǒ yǐjīng kànwán le. |
| 820449 | HSK 2 | `完` | `example_vi` | Làm xong bài tập rồi, con có thể ra ngoài chơi với bạn một lát. | Quyển sách tiếng Hán sáng nay tôi đã đọc xong rồi. |
| 820450 | HSK 1 | `问` | `example_zh` | 遇到不懂的语法，随时可以问我。 | 我想问王老师两个汉语问题。 |
| 820450 | HSK 1 | `问` | `example_pinyin` | Yùdào bù dǒng de yǔfǎ, suíshí kěyǐ wèn wǒ. | Wǒ xiǎng wèn Wáng lǎoshī liǎng gè Hànyǔ wèntí. |
| 820450 | HSK 1 | `问` | `example_vi` | Gặp phần ngữ pháp chưa hiểu, bạn có thể hỏi tôi bất cứ lúc nào. | Em muốn hỏi thầy Vương hai câu hỏi tiếng Hán ạ. |
| 820453 | HSK 1 | `本` | `example_zh` | 桌子上放着两本很有用的中文词典。 | 桌子上这三本汉语书都是我的。 |
| 820453 | HSK 1 | `本` | `example_pinyin` | Zhuōzi shàng fàngzhe liǎng běn hěn yǒuyòng de Zhōngwén cídiǎn. | Zhuōzi shàng zhè sān běn Hànyǔ shū dōu shì wǒ de. |
| 820453 | HSK 1 | `本` | `example_vi` | Trên bàn có đặt hai cuốn từ điển tiếng Trung rất hữu ích. | Ba quyển sách tiếng Hán trên bàn này đều là của tôi. |
| 820454 | HSK 2 | `左边` | `example_zh` | 拍照时，坐在老师左边的是我同桌。 | 王老师的左边坐着小兰，右边坐着小明。 |
| 820454 | HSK 2 | `左边` | `example_pinyin` | Pāizhào shí, zuò zài lǎoshī zuǒbian de shì wǒ tóngzhuō. | Wáng lǎoshī de zuǒbian zuòzhe Xiǎolán, yòubian zuòzhe Xiǎomíng. |
| 820454 | HSK 2 | `左边` | `example_vi` | Lúc chụp ảnh, người ngồi bên trái thầy giáo là bạn cùng bàn của tôi. | Bên trái thầy Vương là Tiểu Lan ngồi, bên phải là Tiểu Minh ngồi. |
| 820456 | HSK 1 | `能` | `example_zh` | 今天天气不错，我们下午能按时出发。 | 今天下午你能来我家玩吗？ |
| 820456 | HSK 1 | `能` | `example_pinyin` | Jīntiān tiānqì búcuò, wǒmen xiàwǔ néng ànshí chūfā. | Jīntiān xiàwǔ nǐ néng lái wǒ jiā wán ma? |
| 820456 | HSK 1 | `能` | `example_vi` | Hôm nay thời tiết đẹp, chiều nay chúng ta có thể khởi hành đúng giờ. | Chiều nay bạn có thể qua nhà mình chơi được không? |
| 820457 | HSK 3 | `发烧` | `example_zh` | 昨晚孩子突然发烧到三十九度，爸妈赶紧送他去医院。 | 昨天晚上孩子发烧了，爸爸妈妈马上带他去医院看病。 |
| 820457 | HSK 3 | `发烧` | `example_pinyin` | Zuówǎn háizi tūrán fāshāo dào sānshíjiǔ dù, bàmā gǎnjǐn sòng tā qù yīyuàn. | Zuótiān wǎnshang háizi fāshāo le, bàba māma mǎshàng dài tā qù yīyuàn kànbìng. |
| 820457 | HSK 3 | `发烧` | `example_vi` | Tối qua bé đột nhiên sốt cao tới 39 độ, bố mẹ vội đưa con đi bệnh viện. | Tối qua em bé bị sốt, bố mẹ lập tức đưa con đi bệnh viện khám bệnh. |
| 820461 | HSK 3 | `认真` | `example_zh` | 不管做多么简单的小事，他总是用认真的态度去完成。 | 小兰每天都认真听课、写作业，所以成绩一直很好。 |
| 820461 | HSK 3 | `认真` | `example_pinyin` | Bùguǎn zuò duōme jiǎndān de xiǎoshì, tā zǒngshì yòng rènzhēn de tàidù qù wánchéng. | Xiǎolán měitiān dōu rènzhēn tīngkè, xiě zuòyè, suǒyǐ chéngjì yìzhí hěn hǎo. |
| 820461 | HSK 3 | `认真` | `example_vi` | Dù làm việc nhỏ đơn giản đến đâu, cậu ấy luôn dùng thái độ nghiêm túc để hoàn thành. | Tiểu Lan ngày nào cũng chăm chú nghe giảng và làm bài tập nên thành tích luôn rất tốt. |
| 820462 | HSK 1 | `她` | `example_zh` | 她汉语说得非常好听。 | 她是我妹妹的好同学，叫小兰。 |
| 820462 | HSK 1 | `她` | `example_pinyin` | Tā Hànyǔ shuō de fēicháng hǎotīng. | Tā shì wǒ mèimei de hǎo tóngxué, jiào Xiǎolán. |
| 820462 | HSK 1 | `她` | `example_vi` | Cô ấy nói tiếng Trung rất hay. | Cô ấy là bạn học thân của em gái mình, tên là Tiểu Lan. |
| 820464 | HSK 2 | `每` | `example_zh` | 每天坚持读十五分钟，你会发现明显的变化。 | 我每天早上六点半起床，七点吃早饭。 |
| 820464 | HSK 2 | `每` | `example_pinyin` | Měitiān jiānchí dú shíwǔ fēnzhōng, nǐ huì fāxiàn míngxiǎn de biànhuà. | Wǒ měitiān zǎoshang liù diǎn bàn qǐchuáng, qī diǎn chī zǎofàn. |
| 820464 | HSK 2 | `每` | `example_vi` | Mỗi ngày kiên trì đọc mười lăm phút, bạn sẽ nhận thấy sự thay đổi rõ rệt. | Mỗi sáng tôi dậy lúc sáu giờ rưỡi, bảy giờ ăn sáng. |
| 820465 | HSK 3 | `根据` | `example_zh` | 老师根据每位同学的不同基础安排了相应的阅读材料。 | 我们可以根据你自己的时间，选择合适的那天见面。 |
| 820465 | HSK 3 | `根据` | `example_pinyin` | Lǎoshī gēnjù měi wèi tóngxué de bùtóng jīchǔ ānpái le xiāngyìng de yuèdú cáiliào. | Wǒmen kěyǐ gēnjù nǐ zìjǐ de shíjiān, xuǎnzé héshì de nà tiān jiànmiàn. |
| 820465 | HSK 3 | `根据` | `example_vi` | Giáo viên dựa theo nền tảng khác nhau của từng bạn để sắp xếp tài liệu đọc phù hợp. | Chúng ta có thể căn cứ theo thời gian của riêng bạn để chọn ngày gặp mặt phù hợp. |
| 820469 | HSK 1 | `八` | `example_zh` | 八月的时候天气还是有点儿热。 | 八点我去学校上课，下午四点回家。 |
| 820469 | HSK 1 | `八` | `example_pinyin` | Bā yuè de shíhou tiānqì háishi yǒudiǎnr rè. | Bā diǎn wǒ qù xuéxiào shàngkè, xiàwǔ sì diǎn huíjiā. |
| 820469 | HSK 1 | `八` | `example_vi` | Vào tháng Tám thời tiết vẫn còn hơi nóng. | Tám giờ mình đến trường vào học, bốn giờ chiều về nhà. |
| 820473 | HSK 2 | `次` | `example_zh` | 这部经典的电影我已经看过好几次了。 | 这是我第一次坐飞机去中国北京。 |
| 820473 | HSK 2 | `次` | `example_pinyin` | Zhè bù jīngdiǎn de diànyǐng wǒ yǐjīng kànguò hǎo jǐ cì le. | Zhè shì wǒ dì yī cì zuò fēijī qù Zhōngguó Běijīng. |
| 820473 | HSK 2 | `次` | `example_vi` | Bộ phim kinh điển này tôi đã xem qua mấy lần rồi. | Đây là lần đầu tiên tôi đi máy bay tới Bắc Kinh, Trung Quốc. |
| 820474 | HSK 1 | `卖` | `example_zh` | 这家水果店卖的西瓜又甜又便宜。 | 这个小商店卖苹果，也卖牛奶。 |
| 820474 | HSK 1 | `卖` | `example_pinyin` | Zhè jiā shuǐguǒdiàn mài de xīguā yòu tián yòu piányi. | Zhège xiǎo shāngdiàn mài píngguǒ, yě mài niúnǎi. |
| 820474 | HSK 1 | `卖` | `example_vi` | Dưa hấu cửa hàng hoa quả này bán vừa ngọt vừa rẻ. | Cửa hàng nhỏ này có bán táo và bán cả sữa bò nữa. |
| 820475 | HSK 1 | `太` | `example_zh` | 这双鞋子太合适了，穿着走路一点儿也不累。 | 今天天气太热了，我只想喝水。 |
| 820475 | HSK 1 | `太` | `example_pinyin` | Zhè shuāng xiézi tài héshì le, chuānzhe zǒulù yìdiǎnr yě bú lèi. | Jīntiān tiānqì tài rè le, wǒ zhǐ xiǎng hē shuǐ. |
| 820475 | HSK 1 | `太` | `example_vi` | Đôi giày này vừa vặn quá, mang đi bộ chẳng thấy mệt chút nào. | Thời tiết hôm nay nóng quá, mình chỉ muốn uống nước thôi. |
| 820476 | HSK 1 | `也` | `example_zh` | 你喜欢喝茶，我也喜欢喝茶，咱们真有共同爱好。 | 你也喜欢看中国电影吗？ |
| 820476 | HSK 1 | `也` | `example_pinyin` | Nǐ xǐhuan hē chá, wǒ yě xǐhuan hē chá, zánmen zhēn yǒu gòngtóng àihào. | Nǐ yě xǐhuan kàn Zhōngguó diànyǐng ma? |
| 820476 | HSK 1 | `也` | `example_vi` | Bạn thích uống trà, mình cũng thích uống trà, tụi mình đúng là có chung sở thích. | Bạn cũng thích xem phim Trung Quốc à? |
| 820478 | HSK 6 | `酝酿` | `han_viet` | Uẩn nhưỡng | Uấn nhưỡng |
| 820480 | HSK 2 | `长` | `example_zh` | 这条小巷虽然很窄，但是非常长，一直通到河边。 | 妹妹买了一条很长的新裤子。 |
| 820480 | HSK 2 | `长` | `example_pinyin` | Zhè tiáo xiǎoxiàng suīrán hěn zhǎi, dànshì fēicháng cháng, yìzhí tōngdào hébiān. | Mèimei mǎi le yì tiáo hěn cháng de xīn kùzi. |
| 820480 | HSK 2 | `长` | `example_vi` | Con hẻm nhỏ này tuy hẹp nhưng rất dài, thông thẳng ra tận bờ sông. | Em gái đã mua một chiếc quần mới rất dài. |
| 820483 | HSK 1 | `早上` | `example_zh` | 早上空气特别新鲜，很适合散步。 | 今天早上七点，我在家喝牛奶吃面包。 |
| 820483 | HSK 1 | `早上` | `example_pinyin` | Zǎoshang kōngqì tèbié xīnxiān, hěn shìhé sànbù. | Jīntiān zǎoshang qī diǎn, wǒ zài jiā hē niúnǎi chī miànbāo. |
| 820483 | HSK 1 | `早上` | `example_vi` | Buổi sáng không khí cực kỳ trong lành, rất hợp đi dạo. | Bảy giờ sáng nay tôi uống sữa và ăn bánh mì ở nhà. |
| 820484 | HSK 2 | `旅游` | `example_zh` | 秋天去北方看红叶是我最难忘的一次旅游。 | 明年我想和家人一起去中国旅游。 |
| 820484 | HSK 2 | `旅游` | `example_pinyin` | Qiūtiān qù běifāng kàn hóngyè shì wǒ zuì nánwàng de yí cì lǚyóu. | Míngnián wǒ xiǎng hé jiārén yìqǐ qù Zhōngguó lǚyóu. |
| 820484 | HSK 2 | `旅游` | `example_vi` | Mùa thu đi miền Bắc ngắm lá đỏ là chuyến du lịch đáng nhớ nhất của tôi. | Sang năm tôi muốn đi du lịch Trung Quốc cùng gia đình. |
| 820486 | HSK 1 | `还` | `example_zh` | 现在已经十点了，他还在书桌前准备明天的内容。 | 现在十一点了，哥哥还在看书呢。 |
| 820486 | HSK 1 | `还` | `example_pinyin` | Xiànzài yǐjīng shí diǎn le, tā hái zài shūzhuō qián zhǔnbèi míngtiān de nèiróng. | Xiànzài shíyī diǎn le, gēge hái zài kànshū ne. |
| 820486 | HSK 1 | `还` | `example_vi` | Giờ đã mười giờ rồi mà cậu ấy vẫn ngồi trước bàn chuẩn bị nội dung cho ngày mai. | Mười một giờ rồi mà anh trai vẫn đang đọc sách kìa. |
| 820488 | HSK 3 | `为` | `example_zh` | 全班同学都在为他在比赛中拿到第一名而热烈鼓掌。 | 同学们都在为参加比赛的小李高兴呢！ |
| 820488 | HSK 3 | `为` | `example_pinyin` | Quánbān tóngxué dōu zài wèi tā zài bǐsài zhōng nádào dì yī míng ér rèliè gǔzhǎng. | Tóngxuémen dōu zài wèi cānjiā bǐsài de Xiǎo Lǐ gāoxìng ne! |
| 820488 | HSK 3 | `为` | `example_vi` | Cả lớp đều nồng nhiệt vỗ tay chúc mừng cậu ấy giành giải Nhất trong cuộc thi. | Các bạn học đều đang vui mừng cho Tiểu Lý sắp tham gia thi đấu đấy! |
| 820489 | HSK 3 | `打扫` | `example_zh` | 每年春节前家家户户都会把屋里屋外彻底打扫一遍。 | 过年以前，爸爸妈妈和我们一起打扫房间，让家里很干净。 |
| 820489 | HSK 3 | `打扫` | `example_pinyin` | Měinián Chūnjié qián jiājiāhùhù dōu huì bǎ wū lǐ wū wài chèdǐ dǎsǎo yí biàn. | Guònián yǐqián, bàba māma hé wǒmen yìqǐ dǎsǎo fángjiān, ràng jiālǐ hěn gānjìng. |
| 820489 | HSK 3 | `打扫` | `example_vi` | Mỗi năm trước Tết nhà nhà đều tổng vệ sinh sạch sẽ từ trong ra ngoài. | Trước Tết, bố mẹ và chúng tôi cùng nhau dọn dẹp nhà cửa cho sạch sẽ. |
| 820493 | HSK 1 | `两` | `example_zh` | 我在书店买了两本汉语词典。 | 我在书店买了两本汉语书。 |
| 820493 | HSK 1 | `两` | `example_pinyin` | Wǒ zài shūdiàn mǎi le liǎng běn Hànyǔ cídiǎn. | Wǒ zài shūdiàn mǎi le liǎng běn Hànyǔ shū. |
| 820493 | HSK 1 | `两` | `example_vi` | Tôi đã mua hai cuốn từ điển tiếng Hán ở hiệu sách. | Tôi đã mua hai quyển sách tiếng Hán ở hiệu sách. |
| 820494 | HSK 1 | `谁` | `example_zh` | 站在教室门口的那个人是谁？ | 请问，那个在看书的同学是谁？ |
| 820494 | HSK 1 | `谁` | `example_pinyin` | Zhàn zài jiàoshì ménkǒu de nàge rén shì shéi? | Qǐngwèn, nàge zài kànshū de tóngxué shì shéi? |
| 820494 | HSK 1 | `谁` | `example_vi` | Người đang đứng ở cửa lớp học kia là ai vậy? | Xin hỏi, bạn học đang đọc sách kia là ai vậy? |
| 820496 | HSK 3 | `其实` | `example_zh` | 看起来很高冷的他，其实内心非常热情善良。 | 其实学习汉字不太难，只要每天认真多写多读就行。 |
| 820496 | HSK 3 | `其实` | `example_pinyin` | Kàn qǐlái hěn gāolěng de tā, qíshí nèixīn fēicháng rèqíng shànliáng. | Qíshí xuéxí Hànzì bú tài nán, zhǐyào měitiān rènzhēn duō xiě duō dú jiù xíng. |
| 820496 | HSK 3 | `其实` | `example_vi` | Nhìn vẻ ngoài có vẻ lạnh lùng thế thôi chứ thực ra anh ấy rất nhiệt tình tốt bụng. | Thực ra học chữ Hán không khó lắm đâu, chỉ cần mỗi ngày chăm chỉ viết nhiều đọc nhiều là được. |
| 820498 | HSK 1 | `起床` | `example_zh` | 弟弟周末也要七点半起床去学画画。 | 弟弟今天早上六点半起床。 |
| 820498 | HSK 1 | `起床` | `example_pinyin` | Dìdi zhōumò yě yào qī diǎn bàn qǐchuáng qù xué huàhuà. | Dìdi jīntiān zǎoshang liù diǎn bàn qǐchuáng. |
| 820498 | HSK 1 | `起床` | `example_vi` | Em trai cuối tuần cũng phải bảy giờ rưỡi dậy đi học vẽ. | Sáng nay em trai thức dậy lúc sáu giờ rưỡi. |
| 820499 | HSK 3 | `感兴趣` | `example_zh` | 弟弟从小就对天文和自然动物百科非常感兴趣。 | 我对中国的历史和文化非常感兴趣。 |
| 820499 | HSK 3 | `感兴趣` | `example_pinyin` | Dìdi cóngxiǎo jiù duì tiānwén hé zìrán dòngwù bǎikē fēicháng gǎn xìngqù. | Wǒ duì Zhōngguó de lìshǐ hé wénhuà fēicháng gǎn xìngqù. |
| 820499 | HSK 3 | `感兴趣` | `example_vi` | Em trai từ nhỏ đã rất hứng thú với thiên văn học và bách khoa động vật tự nhiên. | Tôi rất có hứng thú với lịch sử và văn hóa Trung Quốc. |
| 820503 | HSK 3 | `安全` | `example_zh` | 骑电动车一定戴好头盔，平平安安出门，高高兴兴回家，安全第一。 | 外面下大雨时，骑自行车一定要注意安全。 |
| 820503 | HSK 3 | `安全` | `example_pinyin` | Qí diàndòngchē yídìng dài hǎo tóukuī, píngpíng'ān'ān chūmén, gāogāoxìngxìng huíjiā, ānquán dì yī. | Wàimiàn xià dàyǔ shí, qí zìxíngchē yídìng yào zhùyì ānquán. |
| 820503 | HSK 3 | `安全` | `example_vi` | Đi xe máy điện nhớ đội mũ bảo hiểm cẩn thận, đi bình an về vui vẻ, an toàn là trên hết. | Khi ngoài trời mưa to, đi xe đạp nhất định phải chú ý an toàn. |
| 820504 | HSK 3 | `简单` | `example_zh` | 这本入门教材把复杂的语法讲解得简单又清晰。 | 今天的汉语作业非常简单，我二十分钟就做完了。 |
| 820504 | HSK 3 | `简单` | `example_pinyin` | Zhè běn rùmén jiàocái bǎ fùzá de yǔfǎ jiǎngjiě de jiǎndān yòu qīngxī. | Jīntiān de Hànyǔ zuòyè fēicháng jiǎndān, wǒ èrshí fēnzhōng jiù zuòwán le. |
| 820504 | HSK 3 | `简单` | `example_vi` | Cuốn giáo trình nhập môn này giải thích ngữ pháp phức tạp thật đơn giản và rõ ràng. | Bài tập tiếng Hán hôm nay rất đơn giản, mình làm hai mươi phút là xong. |
| 820505 | HSK 1 | `二` | `example_zh` | 我住在二楼的那个房间。 | 我们星期二上午去书店。 |
| 820505 | HSK 1 | `二` | `example_pinyin` | Wǒ zhù zài èr lóu de nàge fángjiān. | Wǒmen xīngqī'èr shàngwǔ qù shūdiàn. |
| 820505 | HSK 1 | `二` | `example_vi` | Tôi ở căn phòng trên tầng hai. | Sáng thứ Ba chúng mình đi hiệu sách nhé. |
| 820508 | HSK 1 | `七` | `example_zh` | 我每天早上七点以前就起床了。 | 今天上午七点半我喝茶吃包子。 |
| 820508 | HSK 1 | `七` | `example_pinyin` | Wǒ měitiān zǎoshang qī diǎn yǐqián jiù qǐchuáng le. | Jīntiān shàngwǔ qī diǎn bàn wǒ hē chá chī bāozi. |
| 820508 | HSK 1 | `七` | `example_vi` | Sáng nào tôi cũng dậy trước bảy giờ. | Bảy giờ rưỡi sáng nay tôi uống trà ăn bánh bao. |
| 820509 | HSK 3 | `害怕` | `example_zh` | 小狗小时候一听见打雷的响声就害怕得躲到桌子底下。 | 妹妹非常害怕狗，所以她不愿意在家里养小狗。 |
| 820509 | HSK 3 | `害怕` | `example_pinyin` | Xiǎo gǒu xiǎoshíhou yì tīngjiàn dǎléi de xiǎngshēng jiù hàipà de duǒdào zhuōzi dǐxia. | Mèimei fēicháng hàipà gǒu, suǒyǐ tā bú yuànyì zài jiālǐ yǎng xiǎo gǒu. |
| 820509 | HSK 3 | `害怕` | `example_vi` | Chú cún hồi nhỏ hễ nghe tiếng sấm sét là sợ quá chui tọt xuống gầm bàn. | Em gái rất sợ chó nên không bằng lòng nuôi cún con trong nhà. |
| 820510 | HSK 1 | `都` | `example_zh` | 我们班的同学都很喜欢这位幽默的老师。 | 这些新水果都很好吃，请吃一点儿。 |
| 820510 | HSK 1 | `都` | `example_pinyin` | Wǒmen bān de tóngxué dōu hěn xǐhuan zhè wèi yōumò de lǎoshī. | Zhèxiē xīn shuǐguǒ dōu hěn hǎochī, qǐng chī yìdiǎnr. |
| 820510 | HSK 1 | `都` | `example_vi` | Các bạn trong lớp tôi ai cũng rất quý thầy giáo hài hước này. | Chỗ hoa quả mới này đều ngon cả đấy, mời ăn một chút đi. |
| 820513 | HSK 3 | `张` | `example_zh` | 他买回了两张前排的电影票准备和妹妹周末去看。 | 姐姐买了两张明天下午三点的电影票。 |
| 820513 | HSK 3 | `张` | `example_pinyin` | Tā mǎihuí le liǎng zhāng qiánpái de diànyǐngpiào zhǔnbèi hé mèimei zhōumò qù kàn. | Jiějie mǎi le liǎng zhāng míngtiān xiàwǔ sān diǎn de diànyǐngpiào. |
| 820513 | HSK 3 | `张` | `example_vi` | Anh ấy mua về hai tấm vé xem phim hàng ghế đầu để cuối tuần đi xem cùng em gái. | Chị gái đã mua hai tấm vé xem phim lúc ba giờ chiều mai. |
| 820517 | HSK 1 | `日` | `example_zh` | 我们定于五月八日坐火车去南方出差。 | 十月一日我在中国北京看朋友。 |
| 820517 | HSK 1 | `日` | `example_pinyin` | Wǒmen dìng yú wǔ yuè bā rì zuò huǒchē qù nánfāng chūchāi. | Shí yuè yī rì wǒ zài Zhōngguó Běijīng kàn péngyou. |
| 820517 | HSK 1 | `日` | `example_vi` | Chúng tôi dự định ngày 8 tháng 5 đi tàu hỏa vào miền Nam công tác. | Ngày 1 tháng 10 tôi đi thăm bạn ở Bắc Kinh, Trung Quốc. |
| 820521 | HSK 1 | `忙` | `example_zh` | 虽然平时工作很忙，她还是坚持每天锻炼身体。 | 爸爸今天非常忙，明天没有时间。 |
| 820521 | HSK 1 | `忙` | `example_pinyin` | Suīrán píngshí gōngzuò hěn máng, tā háishi jiānchí měitiān duànliàn shēntǐ. | Bàba jīntiān fēicháng máng, míngtiān méiyǒu shíjiān. |
| 820521 | HSK 1 | `忙` | `example_vi` | Tuy ngày thường công việc rất bận, cô ấy vẫn kiên trì tập thể dục hằng ngày. | Hôm nay bố bận lắm, ngày mai không có thời gian đâu. |
| 820527 | HSK 2 | `旁边` | `example_zh` | 银行旁边就是一家二十四小时营业的药店。 | 这家大超市的旁边是一家小饭馆。 |
| 820527 | HSK 2 | `旁边` | `example_pinyin` | Yínháng pángbiān jiùshì yì jiā èrshísì xiǎoshí yíngyè de yàodiàn. | Zhè jiā dà chāoshì de pángbiān shì yì jiā xiǎo fànguǎn. |
| 820527 | HSK 2 | `旁边` | `example_vi` | Ngay bên cạnh ngân hàng là một hiệu thuốc mở cửa 24 giờ. | Ngay bên cạnh siêu thị lớn này là một quán cơm nhỏ. |
| 820530 | HSK 3 | `把` | `example_zh` | 请把桌上那把蓝色的雨伞递给我，谢谢。 | 请把桌子上那把绿色的伞拿给我，谢谢。 |
| 820530 | HSK 3 | `把` | `example_pinyin` | Qǐng bǎ zhuō shàng nà bǎ lánsè de yǔsǎn dìgěi wǒ, xièxie. | Qǐng bǎ zhuōzi shàng nà bǎ lǜsè de sǎn nágěi wǒ, xièxie. |
| 820530 | HSK 3 | `把` | `example_vi` | Làm ơn đưa giúp tôi chiếc ô màu xanh trên bàn với, cảm ơn. | Làm ơn đưa giúp mình chiếc ô màu xanh lá trên bàn với, cảm ơn. |
| 820532 | HSK 1 | `雪` | `example_zh` | 孩子们在厚厚的雪地上堆起了一个雪人。 | 去年这里下了很大的雪，非常冷。 |
| 820532 | HSK 1 | `雪` | `example_pinyin` | Háizimen zài hòuhòu de xuědì shàng duīqǐ le yí gè xuěrén. | Qùnián zhèlǐ xià le hěn dà de xuě, fēicháng lěng. |
| 820532 | HSK 1 | `雪` | `example_vi` | Bọn trẻ đắp một người tuyết trên nền tuyết dày. | Năm ngoái ở đây có tuyết rơi rất lớn, trời lạnh lắm. |
| 820533 | HSK 1 | `小时` | `example_zh` | 从河内坐飞机到胡志明市大概要两个小时。 | 我今天下午学习了两个小时汉语。 |
| 820533 | HSK 1 | `小时` | `example_pinyin` | Cóng Hénèi zuò fēijī dào Húzhìmíngshì dàgài yào liǎng gè xiǎoshí. | Wǒ jīntiān xiàwǔ xuéxí le liǎng gè xiǎoshí Hànyǔ. |
| 820533 | HSK 1 | `小时` | `example_vi` | Từ Hà Nội bay vào Thành phố Hồ Chí Minh mất khoảng hai tiếng đồng hồ. | Chiều nay tôi đã học tiếng Hán được hai tiếng đồng hồ. |
| 820535 | HSK 3 | `坚持` | `example_zh` | 每天哪怕只学十分钟，只要长年坚持下来也很厉害。 | 只要每天坚持练习半个小时，你的外语水平就会提高。 |
| 820535 | HSK 3 | `坚持` | `example_pinyin` | Měitiān nǎpà zhǐ xué shí fēnzhōng, zhǐyào chángnián jiānchí xiàlái yě hěn lìhai. | Zhǐyào měitiān jiānchí liànxí bàn gè xiǎoshí, nǐ de wàiyǔ shuǐpíng jiù huì tígāo. |
| 820535 | HSK 3 | `坚持` | `example_vi` | Mỗi ngày dù chỉ học mười phút, hễ kiên trì suốt nhiều năm thì kết quả cũng rất đáng nể. | Chỉ cần kiên trì luyện tập nửa tiếng mỗi ngày, trình độ ngoại ngữ của bạn sẽ nâng cao. |
| 820536 | HSK 1 | `不` | `example_zh` | 姐姐今天不舒服，决定请假在家休息。 | 今天不冷，我不想穿这件衣服。 |
| 820536 | HSK 1 | `不` | `example_pinyin` | Jiějie jīntiān bù shūfu, juédìng qǐngjià zài jiā xiūxi. | Jīntiān bù lěng, wǒ bù xiǎng chuān zhè jiàn yīfu. |
| 820536 | HSK 1 | `不` | `example_vi` | Hôm nay chị gái thấy không khỏe nên quyết định xin nghỉ ở nhà dưỡng sức. | Hôm nay không lạnh, tôi không muốn mặc chiếc áo này đâu. |
| 820542 | HSK 2 | `笑` | `example_zh` | 那位新同事说话总是带着微笑，让人很亲切。 | 听到这个好玩儿的事情，大家都笑了。 |
| 820542 | HSK 2 | `笑` | `example_pinyin` | Nà wèi xīn tóngshì shuōhuà zǒngshì dàizhe wēixiào, ràng rén hěn qīnqiè. | Tīngdào zhège hǎowánr de shìqing, dàjiā dōu xiào le. |
| 820542 | HSK 2 | `笑` | `example_vi` | Đồng nghiệp mới kia nói chuyện luôn nở nụ cười khiến ai cũng thấy gần gũi. | Nghe thấy chuyện vui nhộn này, mọi người ai cũng bật cười. |
| 820543 | HSK 2 | `走` | `example_zh` | 从路口一直往前走，第二个红绿灯右转。 | 从火车站往前面走，就能看见那个大酒店了。 |
| 820543 | HSK 2 | `走` | `example_pinyin` | Cóng lùkǒu yìzhí wǎng qián zǒu, dì èr gè hónglǜdēng yòu zhuǎn. | Cóng huǒchēzhàn wǎng qiánmiàn zǒu, jiù néng kànjiàn nàge dà jiǔdiàn le. |
| 820543 | HSK 2 | `走` | `example_vi` | Từ ngã tư cứ đi thẳng về phía trước, qua đèn giao thông thứ hai thì rẽ phải. | Từ ga tàu hỏa đi thẳng về phía trước là sẽ thấy khách sạn lớn kia. |
| 820549 | HSK 2 | `路` | `example_zh` | 这条新修的路又宽又平，开车很安全。 | 从我家到地铁站的路不远，走路五分钟就到了。 |
| 820549 | HSK 2 | `路` | `example_pinyin` | Zhè tiáo xīn xiū de lù yòu kuān yòu píng, kāichē hěn ānquán. | Cóng wǒ jiā dào dìtiězhàn de lù bù yuǎn, zǒulù wǔ fēnzhōng jiù dào le. |
| 820549 | HSK 2 | `路` | `example_vi` | Con đường mới làm này vừa rộng vừa phẳng, lái xe rất an toàn. | Đường từ nhà tôi ra ga tàu điện ngầm không xa, đi bộ năm phút là tới. |
| 820550 | HSK 1 | `再` | `example_zh` | 请先休息一会儿，然后再继续做练习。 | 你今天喝一点儿水，明天再来上班吧。 |
| 820550 | HSK 1 | `再` | `example_pinyin` | Qǐng xiān xiūxi yíhuìr, ránhòu zài jìxù zuò liànxí. | Nǐ jīntiān hē yìdiǎnr shuǐ, míngtiān zài lái shàngbān ba. |
| 820550 | HSK 1 | `再` | `example_vi` | Hãy nghỉ ngơi một lát trước đã, rồi sau đó làm bài tập tiếp nhé. | Hôm nay bạn uống chút nước nghỉ đi, ngày mai hãy đi làm lại nhé. |
| 820552 | HSK 1 | `新` | `example_zh` | 新学期开始了，我们换了一间更大的教室。 | 姐姐买了一个新手机和一个新电脑。 |
| 820552 | HSK 1 | `新` | `example_pinyin` | Xīn xuéqī kāishǐ le, wǒmen huàn le yì jiān gèng dà de jiàoshì. | Jiějie mǎi le yí gè xīn shǒujī hé yí gè xīn diànnǎo. |
| 820552 | HSK 1 | `新` | `example_vi` | Học kỳ mới bắt đầu rồi, chúng tôi chuyển sang một phòng học rộng hơn. | Chị gái mua một chiếc điện thoại mới và một chiếc máy tính mới. |
| 820553 | HSK 3 | `必须` | `example_zh` | 进实验室以前必须按照安全规定穿好工作服并戴好眼镜。 | 去外国留学以前，你必须办好护照。 |
| 820553 | HSK 3 | `必须` | `example_pinyin` | Jìn shíyànshì yǐqián bìxū ànzhào ānquán guīdìng chuānhǎo gōngzuòfú bìng dàihǎo yǎnjìng. | Qù wàiguó liúxué yǐqián, nǐ bìxū bànhǎo hùzhào. |
| 820553 | HSK 3 | `必须` | `example_vi` | Trước khi vào phòng thí nghiệm bắt buộc phải mặc áo bảo hộ và đeo kính theo quy định. | Trước khi đi du học nước ngoài, bạn bắt buộc phải làm xong hộ chiếu. |
| 820556 | HSK 2 | `地铁` | `example_zh` | 早高峰时坐地铁不用担心堵车的问题。 | 北京的地铁很快，我每天坐地铁去大学上班。 |
| 820556 | HSK 2 | `地铁` | `example_pinyin` | Zǎo gāofēng shí zuò dìtiě búyòng dānxīn dǔchē de wèntí. | Běijīng de dìtiě hěn kuài, wǒ měitiān zuò dìtiě qù dàxué shàngbān. |
| 820556 | HSK 2 | `地铁` | `example_vi` | Giờ cao điểm buổi sáng đi tàu điện ngầm khỏi lo chuyện tắc đường. | Tàu điện ngầm ở Bắc Kinh rất nhanh, ngày nào tôi cũng đi tàu điện tới trường đại học làm việc. |
| 820557 | HSK 3 | `办法` | `example_zh` | 只要大家一起动脑筋，总能想出解决这个难题的好办法。 | 别着急，大家一起想一想，一定能找到好办法。 |
| 820557 | HSK 3 | `办法` | `example_pinyin` | Zhǐyào dàjiā yìqǐ dòng nǎojīn, zǒng néng xiǎngchū jiějué zhège nántí de hǎo bànfǎ. | Bié zháojí, dàjiā yìqǐ xiǎng yi xiǎng, yídìng néng zhǎodào hǎo bànfǎ. |
| 820557 | HSK 3 | `办法` | `example_vi` | Chỉ cần mọi người cùng suy nghĩ, kiểu gì cũng tìm ra cách hay giải quyết bài toán khó này. | Đừng sốt ruột, mọi người cùng suy nghĩ một chút, nhất định sẽ tìm ra cách hay. |
| 820558 | HSK 1 | `水果` | `example_zh` | 饭后吃点儿新鲜水果对健康很有好处。 | 妈妈很喜欢在那个大超市买水果。 |
| 820558 | HSK 1 | `水果` | `example_pinyin` | Fàn hòu chī diǎnr xīnxiān shuǐguǒ duì jiànkāng hěn yǒu hǎochù. | Māma hěn xǐhuan zài nàge dà chāoshì mǎi shuǐguǒ. |
| 820558 | HSK 1 | `水果` | `example_vi` | Sau bữa ăn dùng thêm chút trái cây tươi rất tốt cho sức khỏe. | Mẹ rất thích mua hoa quả ở cái siêu thị lớn kia. |
| 820560 | HSK 3 | `行李` | `example_zh` | 你的行李太多了，我帮你一起拿到候车室去吧。 | 你的行李这么多，我帮你拿到车站里面吧。 |
| 820560 | HSK 3 | `行李` | `example_pinyin` | Nǐ de xíngli tài duō le, wǒ bāng nǐ yìqǐ nádào hòuchēshì qù ba. | Nǐ de xíngli zhème duō, wǒ bāng nǐ nádào chēzhàn lǐmiàn ba. |
| 820560 | HSK 3 | `行李` | `example_vi` | Hành lý của bạn nhiều quá, để mình xách phụ vào phòng chờ tàu nhé. | Hành lý của bạn nhiều thế này, để mình xách giúp vào trong ga nhé. |
| 821001 | HSK 1 | `白天` | `example_zh` | 爸爸白天在公司上班，晚上才有空陪我们。 | 爸爸白天在公司上班，晚上在家休息。 |
| 821001 | HSK 1 | `白天` | `example_pinyin` | Bàba báitiān zài gōngsī shàngbān, wǎnshang cái yǒukòng péi wǒmen. | Bàba báitiān zài gōngsī shàngbān, wǎnshang zài jiā xiūxi. |
| 821001 | HSK 1 | `白天` | `example_vi` | Ban ngày bố làm việc ở công ty, tối mới rảnh chơi với chúng tôi. | Ban ngày bố làm việc ở công ty, tối nghỉ ngơi ở nhà. |
| 821002 | HSK 1 | `半` | `example_zh` | 从这里走到地铁站大概需要半个小时。 | 现在是九点半，我要去学校上课了。 |
| 821002 | HSK 1 | `半` | `example_pinyin` | Cóng zhèlǐ zǒu dào dìtiězhàn dàgài xūyào bàn gè xiǎoshí. | Xiànzài shì jiǔ diǎn bàn, wǒ yào qù xuéxiào shàngkè le. |
| 821002 | HSK 1 | `半` | `example_vi` | Đi bộ từ đây tới ga tàu điện ngầm mất khoảng nửa tiếng. | Bây giờ là chín giờ rưỡi, mình phải tới trường vào lớp rồi. |
| 821003 | HSK 1 | `包子` | `example_zh` | 早上我在路边小店买了两个热包子。 | 今天早饭我吃两个大包子和牛奶。 |
| 821003 | HSK 1 | `包子` | `example_pinyin` | Zǎoshang wǒ zài lùbiān xiǎo diàn mǎi le liǎng gè rè bāozi. | Jīntiān zǎofàn wǒ chī liǎng gè dà bāozi hé niúnǎi. |
| 821003 | HSK 1 | `包子` | `example_vi` | Sáng nay tôi mua hai cái bánh bao nóng ở tiệm nhỏ ven đường. | Bữa sáng nay tôi ăn hai cái bánh bao to với sữa bò. |
| 821004 | HSK 1 | `边` | `example_zh` | 马路边有一家新开的便利店。 | 学校边有一个小商店，卖水果和书。 |
| 821004 | HSK 1 | `边` | `example_pinyin` | Mǎlù biān yǒu yì jiā xīn kāi de biànlìdiàn. | Xuéxiào biān yǒu yí gè xiǎo shāngdiàn, mài shuǐguǒ hé shū. |
| 821004 | HSK 1 | `边` | `example_vi` | Bên đường cái có một cửa hàng tiện lợi mới mở. | Cạnh trường học có một cửa hàng nhỏ bán hoa quả và sách. |
| 821005 | HSK 1 | `病` | `example_zh` | 经过一周的休息和治疗，他的病好多了。 | 妹妹有点儿病了，医生说要多喝水。 |
| 821005 | HSK 1 | `病` | `example_pinyin` | Jīngguò yì zhōu de xiūxi hé zhìliáo, tā de bìng hǎo duō le. | Mèimei yǒudiǎnr bìng le, yīshēng shuō yào duō hē shuǐ. |
| 821005 | HSK 1 | `病` | `example_vi` | Sau một tuần nghỉ ngơi và điều trị, bệnh của anh ấy đỡ nhiều rồi. | Em gái hơi ốm rồi, bác sĩ bảo phải uống nhiều nước. |
| 821006 | HSK 1 | `不要` | `example_zh` | 开车的时候不要接电话，要注意安全。 | 你明天不要太晚起床，七点我们上学。 |
| 821006 | HSK 1 | `不要` | `example_pinyin` | Kāichē de shíhou búyào jiē diànhuà, yào zhùyì ānquán. | Nǐ míngtiān búyào tài wǎn qǐchuáng, qī diǎn wǒmen shàngxué. |
| 821006 | HSK 1 | `不要` | `example_vi` | Khi đang lái xe đừng nghe điện thoại, phải chú ý an toàn. | Ngày mai bạn đừng dậy muộn quá, bảy giờ tụi mình đi học nhé. |
| 821007 | HSK 1 | `唱` | `example_zh` | 妹妹声音很甜，特别喜欢唱校园民谣。 | 姐姐唱中文歌非常好听。 |
| 821007 | HSK 1 | `唱` | `example_pinyin` | Mèimei shēngyīn hěn tián, tèbié xǐhuan chàng xiàoyuán mínyáo. | Jiějie chàng Zhōngwén gē fēicháng hǎotīng. |
| 821007 | HSK 1 | `唱` | `example_vi` | Giọng em gái rất ngọt, đặc biệt thích hát nhạc dân ca học đường. | Chị gái hát nhạc tiếng Trung hay cực kỳ. |
| 821008 | HSK 1 | `超市` | `example_zh` | 小区旁边开了一家大型超市，购物很方便。 | 我们学校前边有一家很大的超市。 |
| 821008 | HSK 1 | `超市` | `example_pinyin` | Xiǎoqū pángbiān kāi le yì jiā dàxíng chāoshì, gòuwù hěn fāngbiàn. | Wǒmen xuéxiào qiánbian yǒu yì jiā hěn dà de chāoshì. |
| 821008 | HSK 1 | `超市` | `example_vi` | Bên cạnh khu chung cư mới mở một siêu thị lớn, mua sắm rất tiện. | Phía trước trường học của chúng tôi có một siêu thị rất lớn. |
| 821009 | HSK 1 | `车` | `example_zh` | 早上路上车很多，坐地铁比开车快多了。 | 外边车太多了，我要坐火车去北京。 |
| 821009 | HSK 1 | `车` | `example_pinyin` | Zǎoshang lùshang chē hěn duō, zuò dìtiě bǐ kāichē kuài duō le. | Wàibian chē tài duō le, wǒ yào zuò huǒchē qù Běijīng. |
| 821009 | HSK 1 | `车` | `example_vi` | Buổi sáng ngoài đường xe cộ đông đúc, đi tàu điện ngầm nhanh hơn lái xe nhiều. | Ngoài đường nhiều xe quá, mình muốn đi tàu hỏa tới Bắc Kinh. |
| 821010 | HSK 1 | `大学` | `example_zh` | 她去年考上了一所有名的大学。 | 我哥哥在越南的一家大学学习汉语。 |
| 821010 | HSK 1 | `大学` | `example_pinyin` | Tā qùnián kǎoshàng le yì suǒ yǒumíng de dàxué. | Wǒ gēge zài Yuènán de yì jiā dàxué xuéxí Hànyǔ. |
| 821010 | HSK 1 | `大学` | `example_vi` | Năm ngoái cô ấy đã thi đỗ vào một trường đại học danh tiếng. | Anh trai tôi học tiếng Hán tại một trường đại học ở Việt Nam. |
| 821011 | HSK 1 | `大学生` | `example_zh` | 许多大学生暑假时会去做兼职积累经验。 | 我们都是中国北京的大学生。 |
| 821011 | HSK 1 | `大学生` | `example_pinyin` | Xǔduō dàxuéshēng shǔjià shí huì qù zuò jiānzhí jīlěi jīngyàn. | Wǒmen dōu shì Zhōngguó Běijīng de dàxuéshēng. |
| 821011 | HSK 1 | `大学生` | `example_vi` | Nhiều sinh viên đại học tranh thủ đi làm thêm vào kỳ nghỉ hè để tích lũy kinh nghiệm. | Chúng tôi đều là sinh viên đại học ở Bắc Kinh, Trung Quốc. |
| 821012 | HSK 1 | `第` | `example_zh` | 这是我第一次来这座城市工作。 | 明天第一课是张老师的汉语课。 |
| 821012 | HSK 1 | `第` | `example_pinyin` | Zhè shì wǒ dì yī cì lái zhè zuò chéngshì gōngzuò. | Míngtiān dì yī kè shì Zhāng lǎoshī de Hànyǔ kè. |
| 821012 | HSK 1 | `第` | `example_vi` | Đây là lần đầu tiên tôi đến thành phố này làm việc. | Tiết đầu tiên ngày mai là tiết tiếng Hán của thầy Trương. |
| 821013 | HSK 1 | `电话` | `example_zh` | 如果有急事，请马上给我办公室来个电话。 | 请问，你有王医生的电话吗？ |
| 821013 | HSK 1 | `电话` | `example_pinyin` | Rúguǒ yǒu jíshì, qǐng mǎshàng gěi wǒ bàngōngshì lái gè diànhuà. | Qǐngwèn, nǐ yǒu Wáng yīshēng de diànhuà ma? |
| 821013 | HSK 1 | `电话` | `example_vi` | Nếu có việc gấp, xin hãy gọi ngay vào máy bàn văn phòng cho tôi. | Xin hỏi bạn có số điện thoại của bác sĩ Vương không? |
| 821014 | HSK 1 | `电影院` | `example_zh` | 周末的电影院人很多，最好提前在网上买票。 | 今天晚上七点半我想去电影院看电影。 |
| 821014 | HSK 1 | `电影院` | `example_pinyin` | Zhōumò de diànyǐngyuàn rén hěn duō, zuìhǎo tíqián zài wǎngshang mǎipiào. | Jīntiān wǎnshang qī diǎn bàn wǒ xiǎng qù diànyǐngyuàn kàn diànyǐng. |
| 821014 | HSK 1 | `电影院` | `example_vi` | Cuối tuần rạp chiếu phim đông lắm, tốt nhất nên đặt vé trước trên mạng. | Bảy giờ rưỡi tối nay mình muốn ra rạp chiếu phim xem phim. |
| 821015 | HSK 1 | `店` | `example_zh` | 前面那家蛋糕店晚上七点半关门。 | 前边那家水果店的苹果真好吃。 |
| 821015 | HSK 1 | `店` | `example_pinyin` | Qiánmiàn nà jiā dàngāodiàn wǎnshang qī diǎn bàn guānmén. | Qiánbian nà jiā shuǐguǒdiàn de píngguǒ zhēn hǎochī. |
| 821015 | HSK 1 | `店` | `example_vi` | Tiệm bánh ngọt phía trước đóng cửa lúc bảy giờ rưỡi tối. | Táo ở tiệm hoa quả phía trước ngon thật đấy. |
| 821016 | HSK 1 | `读书` | `example_zh` | 安静的早晨最适合坐在桌前读书。 | 弟弟很爱读书，现在还在看书呢。 |
| 821016 | HSK 1 | `读书` | `example_pinyin` | Ānjìng de zǎochén zuì shìhé zuò zài zhuō qián dúshū. | Dìdi hěn ài dúshū, xiànzài hái zài kànshū ne. |
| 821016 | HSK 1 | `读书` | `example_vi` | Buổi sáng yên tĩnh thích hợp nhất để ngồi bên bàn đọc sách. | Em trai rất thích đọc sách, giờ vẫn đang ngồi đọc kia kìa. |
| 821017 | HSK 1 | `对` | `example_zh` | 你说得很对，学习语言确实需要每天练习。 | 对，明天早上八点我们在学校见！ |
| 821017 | HSK 1 | `对` | `example_pinyin` | Nǐ shuō de hěn duì, xuéxí yǔyán quèshí xūyào měitiān liànxí. | Duì, míngtiān zǎoshang bā diǎn wǒmen zài xuéxiào jiàn! |
| 821017 | HSK 1 | `对` | `example_vi` | Bạn nói đúng lắm, học ngoại ngữ quả thực cần luyện tập mỗi ngày. | Đúng rồi, tám giờ sáng mai chúng ta gặp nhau ở trường nhé! |
| 821018 | HSK 1 | `饭` | `example_zh` | 外边的饭做得很咸，我更喜欢在家吃饭。 | 妈妈做的饭真好吃，我非常喜欢吃。 |
| 821018 | HSK 1 | `饭` | `example_pinyin` | Wàibian de fàn zuò de hěn xián, wǒ gèng xǐhuan zài jiā chīfàn. | Māma zuò de fàn zhēn hǎochī, wǒ fēicháng xǐhuan chī. |
| 821018 | HSK 1 | `饭` | `example_vi` | Cơm ngoài quán nấu mặn lắm, mình thích ăn cơm ở nhà hơn. | Cơm mẹ nấu ngon thật đấy, mình thích ăn lắm. |
| 821019 | HSK 1 | `饭店` | `example_zh` | 朋友生日，我们在一家安静的饭店吃晚饭。 | 这家新饭店的菜不贵，也很好吃。 |
| 821019 | HSK 1 | `饭店` | `example_pinyin` | Péngyou shēngrì, wǒmen zài yì jiā ānjìng de fàndiàn chī wǎnfàn. | Zhè jiā xīn fàndiàn de cài bú guì, yě hěn hǎochī. |
| 821019 | HSK 1 | `饭店` | `example_vi` | Sinh nhật bạn, chúng tôi ăn tối tại một nhà hàng yên tĩnh. | Món ăn ở nhà hàng mới này không đắt, mà lại rất ngon. |
| 821020 | HSK 1 | `歌` | `example_zh` | 这首中文歌的旋律简单又容易记住。 | 我很喜欢听妹妹唱中文歌。 |
| 821020 | HSK 1 | `歌` | `example_pinyin` | Zhè shǒu Zhōngwén gē de xuánlǜ jiǎndān yòu róngyì jìzhù. | Wǒ hěn xǐhuan tīng mèimei chàng Zhōngwén gē. |
| 821020 | HSK 1 | `歌` | `example_vi` | Giai điệu bài hát tiếng Trung này đơn giản mà lại rất dễ nhớ. | Mình rất thích nghe em gái hát bài hát tiếng Trung. |
| 821021 | HSK 1 | `国` | `example_zh` | 我们学校有来自不同国家的学生。 | 中国很大，我非常喜欢中国菜。 |
| 821021 | HSK 1 | `国` | `example_pinyin` | Wǒmen xuéxiào yǒu láizì bùtóng guójiā de xuéshēng. | Zhōngguó hěn dà, wǒ fēicháng xǐhuan Zhōngguó cài. |
| 821021 | HSK 1 | `国` | `example_vi` | Trường chúng tôi có sinh viên đến từ nhiều quốc gia khác nhau. | Trung Quốc rất rộng lớn, tôi cực kỳ thích món ăn Trung Quốc. |
| 821022 | HSK 1 | `汉字` | `example_zh` | 多写多记，你很快就能认识很多汉字。 | 同学说汉语，我也学写汉字。 |
| 821022 | HSK 1 | `汉字` | `example_pinyin` | Duō xiě duō jì, nǐ hěn kuài jiù néng rènshi hěn duō Hànzì. | Tóngxué shuō Hànyǔ, wǒ yě xué xiě Hànzì. |
| 821022 | HSK 1 | `汉字` | `example_vi` | Viết nhiều nhớ nhiều, chẳng bao lâu bạn sẽ nhận mặt được rất nhiều chữ Hán. | Bạn học nói tiếng Hán, tôi cũng học viết chữ Hán. |
| 821023 | HSK 1 | `好看` | `example_zh` | 那本历史书的封面设计得真好看。 | 妹妹穿的那件衣服真好看！ |
| 821023 | HSK 1 | `好看` | `example_pinyin` | Nà běn lìshǐshū de fēngmiàn shèjì de zhēn hǎokàn. | Mèimei chuān de nà jiàn yīfu zhēn hǎokàn! |
| 821023 | HSK 1 | `好看` | `example_vi` | Bìa cuốn sách lịch sử kia thiết kế thật đẹp mắt. | Chiếc áo em gái đang mặc đẹp thật đấy! |
| 821024 | HSK 1 | `好听` | `example_zh` | 她在晚会上唱的那首歌非常好听。 | 这个中文歌非常好听，我下午都在听。 |
| 821024 | HSK 1 | `好听` | `example_pinyin` | Tā zài wǎnhuì shàng chàng de nà shǒu gē fēicháng hǎotīng. | Zhège Zhōngwén gē fēicháng hǎotīng, wǒ xiàwǔ dōu zài tīng. |
| 821024 | HSK 1 | `好听` | `example_vi` | Bài hát cô ấy hát trong buổi liên hoan nghe rất hay. | Bài hát tiếng Trung này hay lắm, cả buổi chiều nay mình đều nghe. |
| 821025 | HSK 1 | `好玩儿` | `example_zh` | 这个科学博物馆里有很多好玩儿的互动游戏。 | 这里有很多小朋友，真好玩儿！ |
| 821025 | HSK 1 | `好玩儿` | `example_pinyin` | Zhège kēxué bówùguǎn lǐ yǒu hěn duō hǎowánr de hùdòng yóuxì. | Zhèlǐ yǒu hěn duō xiǎopéngyǒu, zhēn hǎowánr! |
| 821025 | HSK 1 | `好玩儿` | `example_vi` | Trong bảo tàng khoa học này có rất nhiều trò chơi tương tác thú vị. | Ở đây có rất nhiều bạn nhỏ, vui thật đấy! |
| 821026 | HSK 1 | `火车` | `example_zh` | 坐火车旅行可以一边看风景一边休息。 | 明天上午十点我坐火车去北京。 |
| 821026 | HSK 1 | `火车` | `example_pinyin` | Zuò huǒchē lǚxíng kěyǐ yìbiān kàn fēngjǐng yìbiān xiūxi. | Míngtiān shàngwǔ shí diǎn wǒ zuò huǒchē qù Běijīng. |
| 821026 | HSK 1 | `火车` | `example_vi` | Đi du lịch bằng tàu hỏa vừa ngắm cảnh vừa nghỉ ngơi được. | Mười giờ sáng mai tôi đi tàu hỏa tới Bắc Kinh. |
| 821027 | HSK 1 | `家人` | `example_zh` | 周末我喜欢和家人在家一起做饭。 | 星期天我和家人在家做饭休息。 |
| 821027 | HSK 1 | `家人` | `example_pinyin` | Zhōumò wǒ xǐhuan hé jiārén zài jiā yìqǐ zuò fàn. | Xīngqītiān wǒ hé jiārén zài jiā zuò fàn xiūxi. |
| 821027 | HSK 1 | `家人` | `example_vi` | Cuối tuần mình thích cùng người nhà nấu cơm ở nhà. | Chủ nhật mình cùng người nhà nấu cơm nghỉ ngơi ở nhà. |
| 821028 | HSK 1 | `见` | `example_zh` | 真巧，好久不见了，你最近在哪儿忙呢？ | 明天上午九点，我们在商店前边见。 |
| 821028 | HSK 1 | `见` | `example_pinyin` | Zhēn qiǎo, hǎojiǔ bú jiàn le, nǐ zuìjìn zài nǎr máng ne? | Míngtiān shàngwǔ jiǔ diǎn, wǒmen zài shāngdiàn qiánbian jiàn. |
| 821028 | HSK 1 | `见` | `example_vi` | Trùng hợp quá, lâu lắm không gặp rồi, dạo này bạn bận gì ở đâu thế? | Chín giờ sáng mai chúng ta gặp nhau ở phía trước cửa hàng nhé. |
| 821029 | HSK 1 | `饺子` | `example_zh` | 冬至和除夕夜很多家庭会一起包饺子。 | 今天的午饭是爸爸做的热饺子。 |
| 821029 | HSK 1 | `饺子` | `example_pinyin` | Dōngzhì hé chúxī yè hěn duō jiātíng huì yìqǐ bāo jiǎozi. | Jīntiān de wǔfàn shì bàba zuò de rè jiǎozi. |
| 821029 | HSK 1 | `饺子` | `example_vi` | Vào Đông chí và đêm Giao thừa, nhiều gia đình sẽ cùng nhau gói sủi cảo. | Bữa trưa hôm nay là sủi cảo nóng bố nấu. |
| 821030 | HSK 1 | `今年` | `example_zh` | 今年春节你想回老家和父母过年吗？ | 姐姐今年二十三岁，正在大学学习。 |
| 821030 | HSK 1 | `今年` | `example_pinyin` | Jīnnián Chūnjié nǐ xiǎng huí lǎojiā hé fùmǔ guònián ma? | Jiějie jīnnián èrshísān suì, zhèngzài dàxué xuéxí. |
| 821030 | HSK 1 | `今年` | `example_vi` | Tết năm nay bạn có muốn về quê đón năm mới cùng bố mẹ không? | Chị gái năm nay hai mươi ba tuổi, đang học tại trường đại học. |
| 821031 | HSK 1 | `开车` | `example_zh` | 开车的时候千万不能低头看手机。 | 爸爸今天不开车，他坐出租车去上班。 |
| 821031 | HSK 1 | `开车` | `example_pinyin` | Kāichē de shíhou qiānwàn bù néng dītóu kàn shǒujī. | Bàba jīntiān bù kāichē, tā zuò chūzūchē qù shàngbān. |
| 821031 | HSK 1 | `开车` | `example_vi` | Khi lái xe tuyệt đối không được cúi đầu xem điện thoại. | Hôm nay bố không tự lái xe, bố đi taxi tới chỗ làm. |
| 821032 | HSK 1 | `看病` | `example_zh` | 奶奶早上身体不太舒服，叔叔陪她去医院看病。 | 哥哥生病了，今天早上他去医院看病。 |
| 821032 | HSK 1 | `看病` | `example_pinyin` | Nǎinai zǎoshang shēntǐ bú tài shūfu, shūshu péi tā qù yīyuàn kànbìng. | Gēge shēngbìng le, jīntiān zǎoshang tā qù yīyuàn kànbìng. |
| 821032 | HSK 1 | `看病` | `example_vi` | Sáng nay bà nội thấy không khỏe, chú đưa bà đến bệnh viện khám bệnh. | Anh trai bị ốm rồi, sáng nay anh ấy đi bệnh viện khám bệnh. |
| 821033 | HSK 1 | `口` | `example_zh` | 请问，你家一共有几口人？ | 我家有三口人：爸爸、妈妈和我。 |
| 821033 | HSK 1 | `口` | `example_pinyin` | Qǐngwèn, nǐ jiā yígòng yǒu jǐ kǒu rén? | Wǒ jiā yǒu sān kǒu rén: bàba, māma hé wǒ. |
| 821033 | HSK 1 | `口` | `example_vi` | Xin hỏi, nhà bạn tổng cộng có mấy người? | Nhà mình có ba người: bố, mẹ và mình. |
| 821034 | HSK 1 | `没事` | `example_zh` | 别担心，我没事，休息一下就好了。 | 我今天没事，下午去你家看你吧。 |
| 821034 | HSK 1 | `没事` | `example_pinyin` | Bié dānxīn, wǒ méishì, xiūxi yíxià jiù hǎo le. | Wǒ jīntiān méishì, xiàwǔ qù nǐ jiā kàn nǐ ba. |
| 821034 | HSK 1 | `没事` | `example_vi` | Đừng lo, mình không sao, nghỉ một lát là khỏe ngay. | Hôm nay mình không có việc gì, chiều sang nhà thăm bạn nhé. |
| 821035 | HSK 1 | `没有` | `example_zh` | 今天我没有带伞，幸亏下班时雨已经停了。 | 今天上午我没有汉语课，在家读书。 |
| 821035 | HSK 1 | `没有` | `example_pinyin` | Jīntiān wǒ méiyǒu dài sǎn, xìngkuī xiàbān shí yǔ yǐjīng tíng le. | Jīntiān shàngwǔ wǒ méiyǒu Hànyǔ kè, zài jiā dúshū. |
| 821035 | HSK 1 | `没有` | `example_vi` | Hôm nay mình không mang ô, may sao lúc tan làm trời tạnh rồi. | Sáng nay tôi không có tiết tiếng Hán, ở nhà đọc sách. |
| 821036 | HSK 1 | `们` | `example_pinyin` | Péngyoumen dōu juéde zhè jiā diàn de cài hǎochī. | Péngyoumen dōu juéde zhè jiā diàn de cài hěn hǎochī. |
| 821036 | HSK 1 | `们` | `example_vi` | Các bạn đều thấy món ăn của quán này rất ngon. | Bạn bè đều thấy món ăn của quán này rất ngon. |
| 821037 | HSK 1 | `面包` | `example_zh` | 妹妹早饭常吃两片面包，喝一杯牛奶。 | 早饭我吃一点儿面包，喝热牛奶。 |
| 821037 | HSK 1 | `面包` | `example_pinyin` | Mèimei zǎofàn cháng chī liǎng piàn miànbāo, hē yì bēi niúnǎi. | Zǎofàn wǒ chī yìdiǎnr miànbāo, hē rè niúnǎi. |
| 821037 | HSK 1 | `面包` | `example_vi` | Bữa sáng em gái thường ăn hai lát bánh mì và uống một ly sữa. | Bữa sáng tôi ăn một ít bánh mì và uống sữa bò nóng. |
| 821038 | HSK 1 | `面条儿` | `example_zh` | 生日的时候，中国人习惯吃一碗长寿面条儿。 | 哥哥非常爱吃妈妈做的热面条儿。 |
| 821038 | HSK 1 | `面条儿` | `example_pinyin` | Shēngrì de shíhou, Zhōngguórén xíguàn chī yì wǎn chángshòu miàntiáor. | Gēge fēicháng ài chī māma zuò de rè miàntiáor. |
| 821038 | HSK 1 | `面条儿` | `example_vi` | Vào ngày sinh nhật, người Trung Quốc có thói quen ăn một bát mì trường thọ. | Anh trai cực kỳ thích ăn mì nóng mẹ nấu. |
| 821039 | HSK 1 | `明年` | `example_zh` | 姐姐打算明年秋天参加汉语水平考试。 | 明年九月弟弟要去大学上学了。 |
| 821039 | HSK 1 | `明年` | `example_pinyin` | Jiějie dǎsuàn míngnián qiūtiān cānjiā Hànyǔ Shuǐpíng Kǎoshì. | Míngnián jiǔ yuè dìdi yào qù dàxué shàngxué le. |
| 821039 | HSK 1 | `明年` | `example_vi` | Chị gái dự định mùa thu sang năm sẽ tham gia kỳ thi HSK. | Tháng Chín sang năm em trai sẽ vào đại học học rồi. |
| 821040 | HSK 1 | `哪个` | `example_zh` | 你觉得哪个饭店的菜最好吃？ | 这两个水果店，你想去哪个买苹果？ |
| 821040 | HSK 1 | `哪个` | `example_pinyin` | Nǐ juéde nǎge fàndiàn de cài zuì hǎochī? | Zhè liǎng gè shuǐguǒdiàn, nǐ xiǎng qù nǎge mǎi píngguǒ? |
| 821040 | HSK 1 | `哪个` | `example_vi` | Bạn thấy món ăn của nhà hàng nào ngon nhất? | Trong hai tiệm hoa quả này, bạn muốn tới tiệm nào mua táo? |
| 821041 | HSK 1 | `哪里` | `example_zh` | 请问，附近哪里有卖苹果手机的店？ | 请问，这里哪里有买书的商店？ |
| 821041 | HSK 1 | `哪里` | `example_pinyin` | Qǐngwèn, fùjìn nǎlǐ yǒu mài píngguǒ shǒujī de diàn? | Qǐngwèn, zhèlǐ nǎlǐ yǒu mǎi shū de shāngdiàn? |
| 821041 | HSK 1 | `哪里` | `example_vi` | Xin hỏi, quanh đây chỗ nào có tiệm bán điện thoại iPhone? | Xin hỏi, ở đây chỗ nào có cửa hàng sách vậy? |
| 821042 | HSK 1 | `哪些` | `example_zh` | 这次去北京旅游，你准备了哪些东西？ | 今天超市里有哪些好看的衣服？ |
| 821042 | HSK 1 | `哪些` | `example_pinyin` | Zhè cì qù Běijīng lǚyóu, nǐ zhǔnbèi le nǎxiē dōngxi? | Jīntiān chāoshì lǐ yǒu nǎxiē hǎokàn de yīfu? |
| 821042 | HSK 1 | `哪些` | `example_vi` | Chuyến đi du lịch Bắc Kinh lần này bạn đã chuẩn bị những đồ gì? | Hôm nay trong siêu thị có những quần áo nào đẹp nhỉ? |
| 821043 | HSK 1 | `那边` | `example_zh` | 公园那边新开了一家卖奶茶的小店。 | 医院那边有一家非常好的小饭店。 |
| 821043 | HSK 1 | `那边` | `example_pinyin` | Gōngyuán nàbiān xīn kāi le yì jiā mài nǎichá de xiǎo diàn. | Yīyuàn nàbian yǒu yì jiā fēicháng hǎo de xiǎo fàndiàn. |
| 821043 | HSK 1 | `那边` | `example_vi` | Phía bên kia công viên mới mở một tiệm bán trà sữa nhỏ. | Phía bên kia bệnh viện có một nhà hàng nhỏ rất ổn. |
| 821044 | HSK 1 | `那个` | `example_zh` | 站台前面那个穿黑衣服的人是我同事。 | 桌子下边那个小杯子是我妹妹的。 |
| 821044 | HSK 1 | `那个` | `example_pinyin` | Zhàntái qiánmiàn nàge chuān hēi yīfu de rén shì wǒ tóngshì. | Zhuōzi xiàbian nàge xiǎo bēizi shì wǒ mèimei de. |
| 821044 | HSK 1 | `那个` | `example_vi` | Người mặc áo đen đứng trước sân ga kia là đồng nghiệp của tôi. | Chiếc cốc nhỏ phía dưới bàn kia là của em gái tôi. |
| 821045 | HSK 1 | `那里` | `example_zh` | 从学校走路到那里只要十分钟。 | 明天上午九点，我们在那里见吧。 |
| 821045 | HSK 1 | `那里` | `example_pinyin` | Cóng xuéxiào zǒulù dào nàlǐ zhǐ yào shí fēnzhōng. | Míngtiān shàngwǔ jiǔ diǎn, wǒmen zài nàlǐ jiàn ba. |
| 821045 | HSK 1 | `那里` | `example_vi` | Từ trường đi bộ tới chỗ đó chỉ mất mười phút. | Chín giờ sáng mai chúng mình gặp nhau ở chỗ đó nhé. |
| 821046 | HSK 1 | `那儿` | `example_zh` | 我把雨伞放在门旁边的那儿了。 | 小兰昨天去那儿买了一件新衣服。 |
| 821046 | HSK 1 | `那儿` | `example_pinyin` | Wǒ bǎ yǔsǎn fàng zài mén pángbiān de nàr le. | Xiǎolán zuótiān qù nàr mǎi le yí jiàn xīn yīfu. |
| 821046 | HSK 1 | `那儿` | `example_vi` | Tôi để ô ở chỗ cạnh cửa kia rồi. | Tiểu Lan hôm qua qua chỗ kia mua một chiếc áo mới. |
| 821047 | HSK 1 | `那些` | `example_zh` | 桌上的那些旧报纸我已经整理好了。 | 那些新苹果真大，我想买五个。 |
| 821047 | HSK 1 | `那些` | `example_pinyin` | Zhuō shàng de nàxiē jiù bàozhǐ wǒ yǐjīng zhěnglǐ hǎo le. | Nàxiē xīn píngguǒ zhēn dà, wǒ xiǎng mǎi wǔ gè. |
| 821047 | HSK 1 | `那些` | `example_vi` | Đống báo cũ trên bàn kia mình đã dọn gọn rồi. | Mấy quả táo mới kia to thật đấy, mình muốn mua năm quả. |
| 821048 | HSK 1 | `男` | `example_zh` | 我们班有十个男同学。 | 那个男同学正在医院里看病呢。 |
| 821048 | HSK 1 | `男` | `example_pinyin` | Wǒmen bān yǒu shí gè nán tóngxué. | Nàge nán tóngxué zhèngzài yīyuàn lǐ kànbìng ne. |
| 821048 | HSK 1 | `男` | `example_vi` | Lớp chúng tôi có mười bạn nam. | Bạn nam kia đang khám bệnh ở bệnh viện đấy. |
| 821049 | HSK 1 | `男朋友` | `example_zh` | 周末她常常和男朋友一起去看电影。 | 她的男朋友是这家医院的医生。 |
| 821049 | HSK 1 | `男朋友` | `example_pinyin` | Zhōumò tā chángcháng hé nánpéngyou yìqǐ qù kàn diànyǐng. | Tā de nánpéngyou shì zhè jiā yīyuàn de yīshēng. |
| 821049 | HSK 1 | `男朋友` | `example_vi` | Cuối tuần cô ấy thường cùng bạn trai đi xem phim. | Bạn trai cô ấy là bác sĩ ở bệnh viện này. |
| 821050 | HSK 1 | `你们` | `example_zh` | 你们学校离地铁站近吗？ | 你们今天下午几点下课？ |
| 821050 | HSK 1 | `你们` | `example_pinyin` | Nǐmen xuéxiào lí dìtiězhàn jìn ma? | Nǐmen jīntiān xiàwǔ jǐ diǎn xiàkè? |
| 821050 | HSK 1 | `你们` | `example_vi` | Trường của các bạn có gần ga tàu điện ngầm không? | Chiều nay mấy giờ các bạn tan học? |
| 821051 | HSK 1 | `女` | `example_zh` | 那位女老师教我们汉字课。 | 她是我女儿，现在是小学生。 |
| 821051 | HSK 1 | `女` | `example_pinyin` | Nà wèi nǚ lǎoshī jiāo wǒmen Hànzì kè. | Tā shì wǒ nǚ'ér, xiànzài shì xiǎoxuéshēng. |
| 821051 | HSK 1 | `女` | `example_vi` | Cô giáo kia dạy chúng tôi môn chữ Hán. | Cháu là con gái tôi, hiện đang là học sinh tiểu học. |
| 821053 | HSK 1 | `女士` | `example_zh` | 张女士，欢迎您来到我们公司。 | 李女士今天穿的衣服真漂亮。 |
| 821053 | HSK 1 | `女士` | `example_pinyin` | Zhāng nǚshì, huānyíng nín láidào wǒmen gōngsī. | Lǐ nǚshì jīntiān chuān de yīfu zhēn piàoliang. |
| 821053 | HSK 1 | `女士` | `example_vi` | Chào bà Trương, hoan nghênh bà đến công ty chúng tôi. | Áo bà Lý mặc hôm nay đẹp thật đấy. |
| 821054 | HSK 1 | `请问` | `example_zh` | 请问，去火车站怎么走？ | 请问，去学校前边那家商店怎么坐车？ |
| 821054 | HSK 1 | `请问` | `example_pinyin` | Qǐngwèn, qù huǒchēzhàn zěnme zǒu? | Qǐngwèn, qù xuéxiào qiánbian nà jiā shāngdiàn zěnme zuòchē? |
| 821054 | HSK 1 | `请问` | `example_vi` | Xin hỏi, đi ra ga tàu hỏa đi đường nào ạ? | Xin hỏi, đi tới cửa hàng phía trước trường học thì đón xe thế nào ạ? |
| 821055 | HSK 1 | `上课` | `example_zh` | 上课铃响了，请大家安静坐好。 | 八点上课，请同学们在房间里看书。 |
| 821055 | HSK 1 | `上课` | `example_pinyin` | Shàngkè líng xiǎng le, qǐng dàjiā ānjìng zuòhǎo. | Bā diǎn shàngkè, qǐng tóngxuémen zài fángjiān lǐ kànshū. |
| 821055 | HSK 1 | `上课` | `example_vi` | Chuông vào lớp reo rồi, mời mọi người giữ trật tự và ngồi ngay ngắn. | Tám giờ vào học, mời các bạn xem sách trong phòng học. |
| 821056 | HSK 1 | `上学` | `example_zh` | 孩子六岁开始上小学，每天高高兴兴地去上学。 | 明天上午七点半我坐车去上学。 |
| 821056 | HSK 1 | `上学` | `example_pinyin` | Háizi liù suì kāishǐ shàng xiǎoxué, měitiān gāogāoxìngxìng de qù shàngxué. | Míngtiān shàngwǔ qī diǎn bàn wǒ zuòchē qù shàngxué. |
| 821056 | HSK 1 | `上学` | `example_vi` | Bé sáu tuổi bắt đầu vào tiểu học, ngày nào cũng vui vẻ đi học. | Bảy giờ rưỡi sáng mai tôi đi xe tới trường học. |
| 821057 | HSK 1 | `事` | `example_zh` | 今天我还有几件急事要处理，晚点儿再联系你。 | 今天下午我有很多事要做，非常忙。 |
| 821057 | HSK 1 | `事` | `example_pinyin` | Jīntiān wǒ hái yǒu jǐ jiàn jíshì yào chǔlǐ, wǎndiǎnr zài liánxì nǐ. | Jīntiān xiàwǔ wǒ yǒu hěn duō shì yào zuò, fēicháng máng. |
| 821057 | HSK 1 | `事` | `example_vi` | Hôm nay mình còn vài việc gấp phải xử lý, lát nữa liên hệ bạn sau nhé. | Chiều nay tôi có nhiều việc phải làm, rất bận. |
| 821058 | HSK 1 | `书店` | `example_zh` | 我每周都会去学校对面的书店逛逛。 | 这个大书店里有很多中文书。 |
| 821058 | HSK 1 | `书店` | `example_pinyin` | Wǒ měi zhōu dōu huì qù xuéxiào duìmiàn de shūdiàn guàngguang. | Zhège dà shūdiàn lǐ yǒu hěn duō Zhōngwén shū. |
| 821058 | HSK 1 | `书店` | `example_vi` | Tuần nào mình cũng qua hiệu sách đối diện trường dạo xem. | Trong hiệu sách lớn này có rất nhiều sách tiếng Trung. |
| 821059 | HSK 1 | `睡` | `example_zh` | 昨晚我十一点才睡，今天有点儿困。 | 妹妹昨天晚上睡了九个小时。 |
| 821059 | HSK 1 | `睡` | `example_pinyin` | Zuówǎn wǒ shíyī diǎn cái shuì, jīntiān yǒudiǎnr kùn. | Mèimei zuótiān wǎnshang shuì le jiǔ gè xiǎoshí. |
| 821059 | HSK 1 | `睡` | `example_vi` | Tối qua mười một giờ mình mới ngủ, hôm nay hơi buồn ngủ. | Tối qua em gái đã ngủ được chín tiếng đồng hồ. |
| 821060 | HSK 1 | `说` | `example_zh` | 他会说一点儿日语，汉语说得更好。 | 我姐姐会说汉语，也会写汉字。 |
| 821060 | HSK 1 | `说` | `example_pinyin` | Tā huì shuō yìdiǎnr Rìyǔ, Hànyǔ shuō de gèng hǎo. | Wǒ jiějie huì shuō Hànyǔ, yě huì xiě Hànzì. |
| 821060 | HSK 1 | `说` | `example_vi` | Anh ấy biết nói một chút tiếng Nhật, còn tiếng Trung thì nói giỏi hơn. | Chị gái tôi biết nói tiếng Hán và cũng biết viết chữ Hán. |
| 821062 | HSK 1 | `它们` | `example_zh` | 这两只小狗太可爱了，我都很喜欢它们。 | 那两只小猫太好玩儿了，我很爱它们。 |
| 821062 | HSK 1 | `它们` | `example_pinyin` | Zhè liǎng zhī xiǎo gǒu tài kě'ài le, wǒ dōu hěn xǐhuan tāmen. | Nà liǎng zhī xiǎo māo tài hǎowánr le, wǒ hěn ài tāmen. |
| 821062 | HSK 1 | `它们` | `example_vi` | Hai chú cún này dễ thương quá, mình đều rất thích chúng. | Hai chú mèo con kia ngộ nghĩnh quá, mình yêu tụi nó lắm. |
| 821063 | HSK 1 | `她们` | `example_zh` | 她们正在教室里听老师讲课。 | 她们都是我妹妹的好同学。 |
| 821063 | HSK 1 | `她们` | `example_pinyin` | Tāmen zhèngzài jiàoshì lǐ tīng lǎoshī jiǎngkè. | Tāmen dōu shì wǒ mèimei de hǎo tóngxué. |
| 821063 | HSK 1 | `她们` | `example_vi` | Các cô ấy đang ở trong lớp nghe giảng. | Các bạn nữ ấy đều là bạn học thân của em gái tôi. |
| 821064 | HSK 1 | `天` | `example_zh` | 今天天气晴朗，天上没有一朵云。 | 明年我想去中国玩三天。 |
| 821064 | HSK 1 | `天` | `example_pinyin` | Jīntiān tiānqì qínglǎng, tiān shàng méiyǒu yì duǒ yún. | Míngnián wǒ xiǎng qù Zhōngguó wán sān tiān. |
| 821064 | HSK 1 | `天` | `example_vi` | Hôm nay thời tiết quang đãng, trên trời không có gợn mây nào. | Sang năm tôi muốn đi Trung Quốc chơi ba ngày. |
| 821065 | HSK 1 | `外边` | `example_zh` | 外边风很大，出门记得多穿一件衣服。 | 外边下大雨了，我们在家里喝茶吧。 |
| 821065 | HSK 1 | `外边` | `example_pinyin` | Wàibian fēng hěn dà, chūmén jìde duō chuān yí jiàn yīfu. | Wàibian xià dàyǔ le, wǒmen zài jiālǐ hē chá ba. |
| 821065 | HSK 1 | `外边` | `example_vi` | Bên ngoài gió to lắm, ra ngoài nhớ mặc thêm một chiếc áo nhé. | Bên ngoài mưa to rồi, tụi mình uống trà ở nhà đi nhé. |
| 821066 | HSK 1 | `晚` | `example_zh` | 今天太晚了，明早再给你打电话好吗？ | 今天太晚了，明天早上我再来找你。 |
| 821066 | HSK 1 | `晚` | `example_pinyin` | Jīntiān tài wǎn le, míng zǎo zài gěi nǐ dǎ diànhuà hǎo ma? | Jīntiān tài wǎn le, míngtiān zǎoshang wǒ zài lái zhǎo nǐ. |
| 821066 | HSK 1 | `晚` | `example_vi` | Hôm nay muộn quá rồi, sáng mai mình gọi lại cho bạn nhé? | Hôm nay muộn quá rồi, sáng mai mình lại tới tìm bạn nhé. |
| 821067 | HSK 1 | `晚饭` | `example_zh` | 妈妈今天晚饭做了清蒸鱼和青菜。 | 今天晚饭我们吃米饭和菜。 |
| 821067 | HSK 1 | `晚饭` | `example_pinyin` | Māma jīntiān wǎnfàn zuò le qīngzhēng yú hé qīngcài. | Jīntiān wǎnfàn wǒmen chī mǐfàn hé cài. |
| 821067 | HSK 1 | `晚饭` | `example_vi` | Bữa tối nay mẹ nấu món cá hấp và rau xanh. | Bữa tối hôm nay chúng tôi ăn cơm với rau thức ăn. |
| 821068 | HSK 1 | `午饭` | `example_zh` | 中午十二点半我在食堂吃午饭。 | 中午十二点我回家吃午饭。 |
| 821068 | HSK 1 | `午饭` | `example_pinyin` | Zhōngwǔ shí'èr diǎn bàn wǒ zài shítáng chī wǔfàn. | Zhōngwǔ shí'èr diǎn wǒ huíjiā chī wǔfàn. |
| 821068 | HSK 1 | `午饭` | `example_vi` | Mười hai giờ rưỡi trưa mình ăn cơm trưa ở căng-tin. | Mười hai giờ trưa tôi về nhà ăn bữa trưa. |
| 821069 | HSK 1 | `下班` | `example_zh` | 爸爸晚上六点下班，顺路去菜市场买菜。 | 爸爸下午五点半下班回家。 |
| 821069 | HSK 1 | `下班` | `example_pinyin` | Bàba wǎnshang liù diǎn xiàbān, shùnlù qù càishìchǎng mǎi cài. | Bàba xiàwǔ wǔ diǎn bàn xiàbān huíjiā. |
| 821069 | HSK 1 | `下班` | `example_vi` | Bố tan làm lúc sáu giờ tối rồi tiện đường ghé chợ mua thức ăn. | Năm giờ rưỡi chiều bố tan làm về nhà. |
| 821070 | HSK 1 | `下课` | `example_zh` | 下课以后我们去操场散步吧。 | 下午四点下课，我去商店买苹果。 |
| 821070 | HSK 1 | `下课` | `example_pinyin` | Xiàkè yǐhòu wǒmen qù cāochǎng sànbù ba. | Xiàwǔ sì diǎn xiàkè, wǒ qù shāngdiàn mǎi píngguǒ. |
| 821070 | HSK 1 | `下课` | `example_vi` | Sau khi tan tiết chúng ta ra sân trường đi dạo nhé. | Bốn giờ chiều tan học, mình đi cửa hàng mua táo. |
| 821071 | HSK 1 | `小朋友` | `example_zh` | 这位小朋友真聪明，会唱好几首中文歌。 | 这个小朋友五岁了，会唱中文歌。 |
| 821071 | HSK 1 | `小朋友` | `example_pinyin` | Zhè wèi xiǎopéngyǒu zhēn cōngmíng, huì chàng hǎo jǐ shǒu Zhōngwén gē. | Zhège xiǎopéngyǒu wǔ suì le, huì chàng Zhōngwén gē. |
| 821071 | HSK 1 | `小朋友` | `example_vi` | Bạn nhỏ này thật thông minh, biết hát mấy bài tiếng Trung liền. | Bạn nhỏ này năm tuổi rồi, đã biết hát tiếng Trung nữa đấy. |
| 821072 | HSK 1 | `小学` | `example_zh` | 这所小学就在公园北门对面。 | 这个小学非常大，也很漂亮。 |
| 821072 | HSK 1 | `小学` | `example_pinyin` | Zhè suǒ xiǎoxué jiù zài gōngyuán běimén duìmiàn. | Zhège xiǎoxué fēicháng dà, yě hěn piàoliang. |
| 821072 | HSK 1 | `小学` | `example_vi` | Trường tiểu học này nằm ngay đối diện cổng bắc công viên. | Trường tiểu học này rất lớn mà lại rất đẹp. |
| 821073 | HSK 1 | `小学生` | `example_zh` | 早上七点半，很多小学生背着书包走进校门。 | 我弟弟七岁，是个小学生。 |
| 821073 | HSK 1 | `小学生` | `example_pinyin` | Zǎoshang qī diǎn bàn, hěn duō xiǎoxuéshēng bēizhe shūbāo zǒujìn xiàomén. | Wǒ dìdi qī suì, shì gè xiǎoxuéshēng. |
| 821073 | HSK 1 | `小学生` | `example_vi` | Bảy giờ rưỡi sáng, nhiều học sinh tiểu học đeo cặp bước vào cổng trường. | Em trai tôi bảy tuổi, là học sinh tiểu học. |
| 821074 | HSK 1 | `星期日` | `example_zh` | 商店星期日也开门，而且客人不少。 | 星期日我和妈妈在家休息看电视。 |
| 821074 | HSK 1 | `星期日` | `example_pinyin` | Shāngdiàn xīngqīrì yě kāimén, érqiě kèrén bù shǎo. | Xīngqīrì wǒ hé māma zài jiā xiūxi kàn diànshì. |
| 821074 | HSK 1 | `星期日` | `example_vi` | Cửa hàng Chủ nhật vẫn mở cửa, hơn nữa khách cũng khá đông. | Chủ nhật tôi cùng mẹ nghỉ ngơi xem tivi ở nhà. |
| 821075 | HSK 1 | `星期天` | `example_zh` | 星期天我睡了个懒觉，十点才吃早饭。 | 星期天我上午在家读书，下午去看电影。 |
| 821075 | HSK 1 | `星期天` | `example_pinyin` | Xīngqītiān wǒ shuì le gè lǎnjiào, shí diǎn cái chī zǎofàn. | Xīngqītiān wǒ shàngwǔ zài jiā dúshū, xiàwǔ qù kàn diànyǐng. |
| 821075 | HSK 1 | `星期天` | `example_vi` | Chủ nhật mình ngủ nướng một giấc, mười giờ mới ăn sáng. | Chủ nhật sáng mình ở nhà đọc sách, chiều đi xem phim. |
| 821076 | HSK 1 | `学` | `example_zh` | 我想学打太极拳，对身体很有帮助。 | 妹妹非常想学写中国汉字。 |
| 821076 | HSK 1 | `学` | `example_pinyin` | Wǒ xiǎng xué dǎ tàijíquán, duì shēntǐ hěn yǒu bāngzhù. | Mèimei fēicháng xiǎng xué xiě Zhōngguó Hànzì. |
| 821076 | HSK 1 | `学` | `example_vi` | Tôi muốn học tập Thái cực quyền, rất có ích cho sức khỏe. | Em gái rất muốn học viết chữ Hán Trung Quốc. |
| 821077 | HSK 1 | `一半` | `example_zh` | 这本中文书我昨天已经读了一半。 | 这本中文书我昨天看了一半。 |
| 821077 | HSK 1 | `一半` | `example_pinyin` | Zhè běn Zhōngwén shū wǒ zuótiān yǐjīng dú le yíbàn. | Zhè běn Zhōngwén shū wǒ zuótiān kàn le yíbàn. |
| 821077 | HSK 1 | `一半` | `example_vi` | Cuốn sách tiếng Trung này hôm qua tôi đã đọc được một nửa rồi. | Cuốn sách tiếng Trung này hôm qua tôi đã đọc được một nửa. |
| 821078 | HSK 1 | `一点儿` | `example_zh` | 请给我加一点儿热水，谢谢。 | 今天天气有点儿冷，我想喝一点儿热茶。 |
| 821078 | HSK 1 | `一点儿` | `example_pinyin` | Qǐng gěi wǒ jiā yìdiǎnr rèshuǐ, xièxie. | Jīntiān tiānqì yǒudiǎnr lěng, wǒ xiǎng hē yìdiǎnr rè chá. |
| 821078 | HSK 1 | `一点儿` | `example_vi` | Làm ơn cho tôi thêm một chút nước nóng, cảm ơn. | Thời tiết hôm nay hơi lạnh, mình muốn uống một chút trà nóng. |
| 821079 | HSK 1 | `一下` | `example_zh` | 这个问题我也不太清楚，先帮我问一下老师吧。 | 请坐一下，我给王老师打电话。 |
| 821079 | HSK 1 | `一下` | `example_pinyin` | Zhège wèntí wǒ yě bú tài qīngchu, xiān bāng wǒ wèn yíxià lǎoshī ba. | Qǐng zuò yíxià, wǒ gěi Wáng lǎoshī dǎ diànhuà. |
| 821079 | HSK 1 | `一下` | `example_vi` | Vấn đề này mình cũng chưa rõ lắm, giúp mình hỏi thầy giáo một chút trước nhé. | Mời ngồi một lát, tôi gọi điện cho thầy Vương. |
| 821080 | HSK 1 | `一些` | `example_zh` | 老师给我们讲了一些学习汉字的好方法。 | 我买了一些苹果、牛奶和面包。 |
| 821080 | HSK 1 | `一些` | `example_pinyin` | Lǎoshī gěi wǒmen jiǎng le yìxiē xuéxí Hànzì de hǎo fāngfǎ. | Wǒ mǎi le yìxiē píngguǒ, niúnǎi hé miànbāo. |
| 821080 | HSK 1 | `一些` | `example_vi` | Thầy giáo đã chia sẻ cho chúng tôi một số phương pháp học chữ Hán rất hay. | Tôi đã mua một ít táo, sữa bò và bánh mì. |
| 821081 | HSK 1 | `有的` | `example_zh` | 班里的同学有的喜欢踢足球，有的喜欢画画儿。 | 水果店里有的苹果大，有的苹果小。 |
| 821081 | HSK 1 | `有的` | `example_pinyin` | Bān lǐ de tóngxué yǒude xǐhuan tī zúqiú, yǒude xǐhuan huàhuàr. | Shuǐguǒdiàn lǐ yǒude píngguǒ dà, yǒude píngguǒ xiǎo. |
| 821081 | HSK 1 | `有的` | `example_vi` | Các bạn trong lớp có người thích đá bóng, có người thích vẽ tranh. | Trong tiệm trái cây có quả táo to, có quả táo nhỏ. |
| 821082 | HSK 1 | `有点儿` | `example_zh` | 今天早上起床晚了，出门时有点儿着急。 | 外边有点儿冷，多穿一点儿衣服吧。 |
| 821082 | HSK 1 | `有点儿` | `example_pinyin` | Jīntiān zǎoshang qǐchuáng wǎn le, chūmén shí yǒudiǎnr zháojí. | Wàibian yǒudiǎnr lěng, duō chuān yìdiǎnr yīfu ba. |
| 821082 | HSK 1 | `有点儿` | `example_vi` | Sáng nay dậy muộn, lúc ra cửa hơi vội vã một chút. | Bên ngoài hơi lạnh, mặc thêm một chút quần áo đi nhé. |
| 821083 | HSK 1 | `有些` | `example_zh` | 刚来新学校的时候，他心里感到有些紧张。 | 昨天商店里有些新衣服非常便宜。 |
| 821083 | HSK 1 | `有些` | `example_pinyin` | Gāng lái xīn xuéxiào de shíhou, tā xīn lǐ gǎndào yǒuxiē jǐnzhāng. | Zuótiān shāngdiàn lǐ yǒuxiē xīn yīfu fēicháng piányi. |
| 821083 | HSK 1 | `有些` | `example_vi` | Khi mới chuyển sang trường mới, cậu ấy trong lòng cảm thấy hơi căng thẳng. | Hôm qua trong cửa hàng có mấy bộ quần áo mới rất rẻ. |
| 821084 | HSK 1 | `雨` | `example_zh` | 这场及时雨下完以后，庄稼长势好多了。 | 外边有大雨，我们明天再去书店吧。 |
| 821084 | HSK 1 | `雨` | `example_pinyin` | Zhè chǎng jíshíyǔ xiàwán yǐhòu, zhuāngjia zhǎngshì hǎo duō le. | Wàibian yǒu dàyǔ, wǒmen míngtiān zài qù shūdiàn ba. |
| 821084 | HSK 1 | `雨` | `example_vi` | Sau cơn mưa đúng lúc này, cây cối phát triển tốt hơn hẳn. | Bên ngoài mưa to lắm, ngày mai tụi mình hãy đi hiệu sách nhé. |
| 821085 | HSK 1 | `早饭` | `example_zh` | 不管工作多忙，你都要记得吃早饭。 | 早上七点半我在家里吃早饭。 |
| 821085 | HSK 1 | `早饭` | `example_pinyin` | Bùguǎn gōngzuò duō máng, nǐ dōu yào jìde chī zǎofàn. | Zǎoshang qī diǎn bàn wǒ zài jiālǐ chī zǎofàn. |
| 821085 | HSK 1 | `早饭` | `example_vi` | Dù công việc bận đến đâu bạn cũng phải nhớ ăn sáng đấy. | Bảy giờ rưỡi sáng tôi ăn bữa sáng ở nhà. |
| 821086 | HSK 1 | `这边` | `example_zh` | 请往这边走，电梯在右手边。 | 我坐在桌子这边，弟弟坐在那边。 |
| 821086 | HSK 1 | `这边` | `example_pinyin` | Qǐng wǎng zhèbiān zǒu, diàntī zài yòushǒubiān. | Wǒ zuò zài zhuōzi zhèbiān, dìdi zuò zài nàbiān. |
| 821086 | HSK 1 | `这边` | `example_vi` | Xin mời đi lối bên này, thang máy ở bên tay phải ạ. | Tôi ngồi phía bên này bàn, em trai ngồi phía bên kia. |
| 821087 | HSK 1 | `这个` | `example_zh` | 我觉得这个主意比昨天那个更好。 | 这个苹果很大，真好看！ |
| 821087 | HSK 1 | `这个` | `example_pinyin` | Wǒ juéde zhège zhǔyi bǐ zuótiān nàge gèng hǎo. | Zhège píngguǒ hěn dà, zhēn hǎokàn! |
| 821087 | HSK 1 | `这个` | `example_vi` | Mình thấy ý kiến này hay hơn ý hôm qua. | Quả táo này to lắm, trông đẹp thật đấy! |
| 821088 | HSK 1 | `这里` | `example_zh` | 这里环境很安静，适合认真读书。 | 这里有很多中文书，也有很多小桌子。 |
| 821088 | HSK 1 | `这里` | `example_pinyin` | Zhèlǐ huánjìng hěn ānjìng, shìhé rènzhēn dúshū. | Zhèlǐ yǒu hěn duō Zhōngwén shū, yě yǒu hěn duō xiǎo zhuōzi. |
| 821088 | HSK 1 | `这里` | `example_vi` | Ở đây môi trường rất yên tĩnh, thích hợp để chăm chú đọc sách. | Ở đây có rất nhiều sách tiếng Trung và cũng có nhiều bàn nhỏ. |
| 821089 | HSK 1 | `这儿` | `example_zh` | 你先坐在这儿休息一下，我马上去买水。 | 这儿不冷不热，请你坐在这里喝茶吧。 |
| 821089 | HSK 1 | `这儿` | `example_pinyin` | Nǐ xiān zuò zài zhèr xiūxi yíxià, wǒ mǎshàng qù mǎi shuǐ. | Zhèr bù lěng bú rè, qǐng nǐ zuò zài zhèlǐ hē chá ba. |
| 821089 | HSK 1 | `这儿` | `example_vi` | Bạn cứ ngồi đây nghỉ lát đi, mình đi mua nước ngay. | Ở đây không lạnh cũng không nóng, mời bạn ngồi đây uống trà nhé. |
| 821090 | HSK 1 | `这些` | `example_zh` | 这些汉语书都是我们老师推荐的。 | 这些新书都是我昨天下午买的。 |
| 821090 | HSK 1 | `这些` | `example_pinyin` | Zhèxiē Hànyǔ shū dōu shì wǒmen lǎoshī tuījiàn de. | Zhèxiē xīn shū dōu shì wǒ zuótiān xiàwǔ mǎi de. |
| 821090 | HSK 1 | `这些` | `example_vi` | Những cuốn sách tiếng Hán này đều do thầy giáo chúng tôi giới thiệu. | Những cuốn sách mới này đều là sách tôi mua chiều hôm qua. |
| 821091 | HSK 1 | `只` | `example_zh` | 院子里有两只很可爱的小猫。 | 妹妹只喜欢小猫，不喜欢小狗。 |
| 821091 | HSK 1 | `只` | `example_pinyin` | Yuànzi lǐ yǒu liǎng zhī hěn kě'ài de xiǎo māo. | Mèimei zhǐ xǐhuan xiǎo māo, bù xǐhuan xiǎo gǒu. |
| 821091 | HSK 1 | `只` | `example_vi` | Trong sân có hai chú mèo con rất đáng yêu. | Em gái chỉ thích mèo con, không thích cún con. |
| 821092 | HSK 1 | `中文` | `example_zh` | 他已经能读懂简单的中文报纸了。 | 我会看中文书，也会说汉语。 |
| 821092 | HSK 1 | `中文` | `example_pinyin` | Tā yǐjīng néng dúdǒng jiǎndān de Zhōngwén bàozhǐ le. | Wǒ huì kàn Zhōngwén shū, yě huì shuō Hànyǔ. |
| 821092 | HSK 1 | `中文` | `example_vi` | Anh ấy đã có thể đọc hiểu báo tiếng Trung đơn giản rồi. | Tôi biết đọc sách tiếng Trung và cũng biết nói tiếng Hán. |
| 821093 | HSK 1 | `中学` | `example_zh` | 姐姐毕业以后回到以前那所中学教书。 | 姐姐的大学在那边，弟弟的中学在这边。 |
| 821093 | HSK 1 | `中学` | `example_pinyin` | Jiějie bìyè yǐhòu huídào yǐqián nà suǒ zhōngxué jiāoshū. | Jiějie de dàxué zài nàbiān, dìdi de zhōngxué zài zhèbiān. |
| 821093 | HSK 1 | `中学` | `example_vi` | Sau khi tốt nghiệp, chị gái quay về giảng dạy tại ngôi trường trung học cũ. | Trường đại học của chị gái ở phía kia, trường trung học của em trai ở phía này. |
| 821094 | HSK 1 | `中学生` | `example_zh` | 那群中学生每天下午放学都一起骑车回家。 | 这些中学生上午都在学校上课。 |
| 821094 | HSK 1 | `中学生` | `example_pinyin` | Nà qún zhōngxuéshēng měitiān xiàwǔ fàngxué dōu yìqǐ qíchē huíjiā. | Zhèxiē zhōngxuéshēng shàngwǔ dōu zài xuéxiào shàngkè. |
| 821094 | HSK 1 | `中学生` | `example_vi` | Nhóm học sinh trung học kia chiều nào tan học cũng đạp xe về nhà cùng nhau. | Các bạn học sinh trung học này buổi sáng đều học trên trường. |
| 821095 | HSK 1 | `做饭` | `example_zh` | 周末爸爸主动下厨给全家人做饭。 | 妈妈不在家，哥哥正在做饭呢。 |
| 821095 | HSK 1 | `做饭` | `example_pinyin` | Zhōumò bàba zhǔdòng xiàchú gěi quánjiā rén zuò fàn. | Māma bú zài jiā, gēge zhèngzài zuò fàn ne. |
| 821095 | HSK 1 | `做饭` | `example_vi` | Cuối tuần bố chủ động vào bếp nấu cơm cho cả nhà. | Mẹ không có nhà, anh trai đang nấu cơm đấy. |
| 821096 | HSK 2 | `啊` | `example_zh` | 这里的风景真是美得让人舍不得走啊！ | 这个酒店的房间真大、真漂亮啊！ |
| 821096 | HSK 2 | `啊` | `example_pinyin` | Zhèlǐ de fēngjǐng zhēnshì měi de ràng rén shěbude zǒu a! | Zhège jiǔdiàn de fángjiān zhēn dà, zhēn piàoliang a! |
| 821096 | HSK 2 | `啊` | `example_vi` | Phong cảnh ở đây đẹp đến mức khiến người ta chẳng nỡ rời bước luôn đấy! | Phòng của khách sạn này rộng và đẹp thật đấy! |
| 821097 | HSK 2 | `爱好` | `example_zh` | 我的业余爱好是听古典音乐和拍照。 | 我的爱好是运动和听中文歌，你呢？ |
| 821097 | HSK 2 | `爱好` | `example_pinyin` | Wǒ de yèyú àihào shì tīng gǔdiǎn yīnyuè hé pāizhào. | Wǒ de àihào shì yùndòng hé tīng Zhōngwén gē, nǐ ne? |
| 821097 | HSK 2 | `爱好` | `example_vi` | Sở thích lúc rảnh rỗi của tôi là nghe nhạc cổ điển và chụp ảnh. | Sở thích của mình là thể thao và nghe nhạc tiếng Trung, còn bạn thì sao? |
| 821098 | HSK 2 | `白色` | `example_zh` | 我比较喜欢干净简洁的白色运动鞋。 | 弟弟今天穿了一件白色的衣服去上学。 |
| 821098 | HSK 2 | `白色` | `example_pinyin` | Wǒ bǐjiào xǐhuan gānjìng jiǎnjié de báisè yùndòngxié. | Dìdi jīntiān chuān le yí jiàn báisè de yīfu qù shàngxué. |
| 821098 | HSK 2 | `白色` | `example_vi` | Mình khá thích giày thể thao màu trắng sạch sẽ và đơn giản. | Hôm nay em trai mặc một chiếc áo màu trắng đi học. |
| 821099 | HSK 2 | `班` | `example_zh` | 我们班共有二十名来自不同国家的同学。 | 我们班有十个男同学和八个女同学。 |
| 821099 | HSK 2 | `班` | `example_pinyin` | Wǒmen bān gòng yǒu èrshí míng láizì bùtóng guójiā de tóngxué. | Wǒmen bān yǒu shí gè nán tóngxué hé bā gè nǚ tóngxué. |
| 821099 | HSK 2 | `班` | `example_vi` | Lớp chúng tôi tổng cộng có hai mươi bạn đến từ nhiều nước khác nhau. | Lớp chúng tôi có mười bạn nam và tám bạn nữ. |
| 821100 | HSK 2 | `帮` | `example_zh` | 这个箱子太重了，你能帮我搬进房间吗？ | 这个桌子太大了，你能帮我一下吗？ |
| 821100 | HSK 2 | `帮` | `example_pinyin` | Zhège xiāngzi tài zhòng le, nǐ néng bāng wǒ bānjìn fángjiān ma? | Zhège zhuōzi tài dà le, nǐ néng bāng wǒ yíxià ma? |
| 821100 | HSK 2 | `帮` | `example_vi` | Chiếc vali này nặng quá, bạn có thể giúp mình khiêng vào phòng không? | Chiếc bàn này to quá, bạn giúp mình một chút được không? |
| 821101 | HSK 2 | `帮忙` | `example_zh` | 今天搬家多亏有朋友们来帮忙，太感谢了。 | 我今天有很多事情，请你过来帮忙好吗？ |
| 821101 | HSK 2 | `帮忙` | `example_pinyin` | Jīntiān bānjiā duōkuī yǒu péngyoumen lái bāngmáng, tài gǎnxiè le. | Wǒ jīntiān yǒu hěn duō shìqing, qǐng nǐ guòlái bāngmáng hǎo ma? |
| 821101 | HSK 2 | `帮忙` | `example_vi` | Hôm nay chuyển nhà may nhờ bạn bè tới phụ giúp, cảm ơn rất nhiều. | Hôm nay mình có rất nhiều việc, nhờ bạn qua phụ giúp được không? |
| 821102 | HSK 2 | `包` | `example_zh` | 你把新买的本子放进随身带的小包里吧。 | 桌子上那个黑色的包不是我的，是小李的。 |
| 821102 | HSK 2 | `包` | `example_pinyin` | Nǐ bǎ xīn mǎi de běnzi fàngjìn suíshēn dài de xiǎobāo lǐ ba. | Zhuōzi shàng nàge hēisè de bāo bú shì wǒ de, shì Xiǎo Lǐ de. |
| 821102 | HSK 2 | `包` | `example_vi` | Bạn cất quyển sổ mới mua vào chiếc túi nhỏ mang theo người đi. | Chiếc túi màu đen trên bàn kia không phải của mình, là của Tiểu Lý đấy. |
| 821103 | HSK 2 | `本子` | `example_zh` | 老师在讲台上说着，同学们在本子上认真记着。 | 我在书店里买了三个写字的新本子。 |
| 821103 | HSK 2 | `本子` | `example_pinyin` | Lǎoshī zài jiǎngtái shàng shuōzhe, tóngxuémen zài běnzi shàng rènzhēn jìzhe. | Wǒ zài shūdiàn lǐ mǎi le sān gè xiězì de xīn běnzi. |
| 821103 | HSK 2 | `本子` | `example_vi` | Thầy giáo nói trên bục giảng, học sinh chăm chú ghi chép vào vở. | Tôi đã mua ba quyển vở tập viết mới ở hiệu sách. |
| 821104 | HSK 2 | `笔` | `example_zh` | 请问谁有多余的铅笔？我想借用一支。 | 请问，你的包里有黑色的笔吗？ |
| 821104 | HSK 2 | `笔` | `example_pinyin` | Qǐngwèn shéi yǒu duōyú de qiānbǐ? Wǒ xiǎng jièyòng yì zhī. | Qǐngwèn, nǐ de bāo lǐ yǒu hēisè de bǐ ma? |
| 821104 | HSK 2 | `笔` | `example_vi` | Xin hỏi có ai dư cây bút chì nào không? Mình muốn mượn một chiếc. | Xin hỏi, trong túi bạn có chiếc bút màu đen nào không? |
| 821105 | HSK 2 | `不错` | `example_zh` | 这家小店的饭菜味道不错，价格也很实在。 | 这家小饭馆做的面条儿真不错，我们进去吃吧。 |
| 821105 | HSK 2 | `不错` | `example_pinyin` | Zhè jiā xiǎodiàn de fàncài wèidào búcuò, jiàgé yě hěn shízài. | Zhè jiā xiǎo fànguǎn zuò de miàntiáor zhēn búcuò, wǒmen jìnqù chī ba. |
| 821105 | HSK 2 | `不错` | `example_vi` | Đồ ăn ở quán nhỏ này hương vị khá ngon, giá cả lại phải chăng. | Mì sợi ở quán nhỏ này làm ngon thật đấy, tụi mình vào ăn đi. |
| 821106 | HSK 2 | `不好意思` | `example_zh` | 不好意思打扰您一下，请问图书馆怎么走？ | 不好意思，请问洗手间在左边还是在右边？ |
| 821106 | HSK 2 | `不好意思` | `example_pinyin` | Bù hǎoyìsi dǎrǎo nín yíxià, qǐngwèn túshūguǎn zěnme zǒu? | Bù hǎoyìsi, qǐngwèn xǐshǒujiān zài zuǒbian háishi zài yòubian? |
| 821106 | HSK 2 | `不好意思` | `example_vi` | Ngại quá làm phiền ngài một chút, xin hỏi thư viện đi đường nào ạ? | Ngại quá, xin hỏi nhà vệ sinh ở bên trái hay bên phải ạ? |
| 821107 | HSK 2 | `车站` | `example_zh` | 从酒店走路到最近的车站只要五分钟。 | 从酒店走路到车站，八分钟就到了。 |
| 821107 | HSK 2 | `车站` | `example_pinyin` | Cóng jiǔdiàn zǒulù dào zuìjìn de chēzhàn zhǐ yào wǔ fēnzhōng. | Cóng jiǔdiàn zǒulù dào chēzhàn, bā fēnzhōng jiù dào le. |
| 821107 | HSK 2 | `车站` | `example_vi` | Từ khách sạn đi bộ đến bến xe gần nhất chỉ mất năm phút. | Từ khách sạn đi bộ ra bến xe chỉ mất tám phút là tới. |
| 821108 | HSK 2 | `出国` | `example_zh` | 哥哥明年夏天要出国留学两年。 | 哥哥明年九月要出国学习汉语两年。 |
| 821108 | HSK 2 | `出国` | `example_pinyin` | Gēge míngnián xiàtiān yào chūguó liúxué liǎng nián. | Gēge míngnián jiǔ yuè yào chūguó xuéxí Hànyǔ liǎng nián. |
| 821108 | HSK 2 | `出国` | `example_vi` | Mùa hè năm sau anh trai tôi sẽ đi du học nước ngoài hai năm. | Tháng Chín sang năm anh trai sẽ ra nước ngoài học tiếng Hán hai năm. |
| 821109 | HSK 2 | `出来` | `example_zh` | 屋里黑，你出来透透气，看看外面的月亮吧。 | 你在房间里看什么呢？快出来吃早饭吧！ |
| 821109 | HSK 2 | `出来` | `example_pinyin` | Wū lǐ hēi, nǐ chūlái tòutòuqì, kànkan wàimiàn de yuèliang ba. | Nǐ zài fángjiān lǐ kàn shénme ne? Kuài chūlái chī zǎofàn ba! |
| 821109 | HSK 2 | `出来` | `example_vi` | Trong nhà tối quá, bạn ra ngoài hít thở ngắm trăng chút đi. | Em đang xem gì trong phòng thế? Mau ra ngoài ăn bữa sáng đi! |
| 821110 | HSK 2 | `出门` | `example_zh` | 出门前记得检查一下窗户关好没有。 | 今天外面太冷了，爷爷不想出门跑步。 |
| 821110 | HSK 2 | `出门` | `example_pinyin` | Chūmén qián jìde jiǎnchá yíxià chuānghu guānhǎo méiyǒu. | Jīntiān wàimiàn tài lěng le, yéye bù xiǎng chūmén pǎobù. |
| 821110 | HSK 2 | `出门` | `example_vi` | Trước khi ra khỏi nhà nhớ kiểm tra xem cửa sổ đã đóng kỹ chưa. | Hôm nay bên ngoài lạnh quá, ông nội không muốn ra khỏi nhà chạy bộ. |
| 821111 | HSK 2 | `出去` | `example_zh` | 外面太阳太毒了，上午十一点别急着出去。 | 今天天气晴，下午我想和朋友出去走走。 |
| 821111 | HSK 2 | `出去` | `example_pinyin` | Wàimiàn tàiyáng tài dú le, shàngwǔ shíyī diǎn bié jí zhe chūqù. | Jīntiān tiānqì qíng, xiàwǔ wǒ xiǎng hé péngyou chūqù zǒuzou. |
| 821111 | HSK 2 | `出去` | `example_vi` | Ngoài trời nắng gắt lắm, mười một giờ trưa đừng vội ra ngoài. | Hôm nay trời nắng đẹp, chiều mình muốn ra ngoài đi dạo cùng bạn. |
| 821112 | HSK 2 | `床` | `example_zh` | 新房间里放了一张木床和一个大衣柜。 | 我的房间里有一个大床，还有一个小桌子。 |
| 821112 | HSK 2 | `床` | `example_pinyin` | Xīn fángjiān lǐ fàng le yì zhāng mùchuáng hé yí gè dà yīguì. | Wǒ de fángjiān lǐ yǒu yí gè dà chuáng, hái yǒu yí gè xiǎo zhuōzi. |
| 821112 | HSK 2 | `床` | `example_vi` | Trong phòng mới kê một chiếc giường gỗ và một tủ quần áo lớn. | Trong phòng tôi có một chiếc giường lớn và còn có một chiếc bàn nhỏ. |
| 821113 | HSK 2 | `词` | `example_zh` | 我用生词本把新学的词按主题整理好。 | 这个新词我已经会读了，也会写了。 |
| 821113 | HSK 2 | `词` | `example_pinyin` | Wǒ yòng shēngcíběn bǎ xīn xué de cí àn zhǔtí zhěnglǐ hǎo. | Zhège xīn cí wǒ yǐjīng huì dú le, yě huì xiě le. |
| 821113 | HSK 2 | `词` | `example_vi` | Tôi dùng sổ từ mới sắp xếp các từ vừa học theo từng chủ đề. | Từ mới này tôi đã biết đọc rồi và cũng biết viết rồi. |
| 821114 | HSK 2 | `从小` | `example_zh` | 姐姐从小就喜欢画画儿，美术成绩一直很好。 | 妹妹从小就喜欢唱歌，她唱得非常好听。 |
| 821114 | HSK 2 | `从小` | `example_pinyin` | Jiějie cóngxiǎo jiù xǐhuan huàhuàr, měishù chéngjì yìzhí hěn hǎo. | Mèimei cóngxiǎo jiù xǐhuan chànggē, tā chàng de fēicháng hǎotīng. |
| 821114 | HSK 2 | `从小` | `example_vi` | Chị gái từ nhỏ đã thích vẽ tranh, điểm mỹ thuật luôn rất cao. | Em gái từ nhỏ đã thích hát, em ấy hát rất hay. |
| 821115 | HSK 2 | `打` | `example_zh` | 每天下午四点以后，校园球场上常有人在打篮球。 | 星期六下午，我和哥哥经常一起去打篮球。 |
| 821115 | HSK 2 | `打` | `example_pinyin` | Měitiān xiàwǔ sì diǎn yǐhòu, xiàoyuán qiúchǎng shàng cháng yǒu rén zài dǎ lánqiú. | Xīngqīliù xiàwǔ, wǒ hé gēge jīngcháng yìqǐ qù dǎ lánqiú. |
| 821115 | HSK 2 | `打` | `example_vi` | Sau bốn giờ chiều mỗi ngày, trên sân trường thường có người chơi bóng rổ. | Chiều thứ Bảy, tôi và anh trai thường cùng nhau đi chơi bóng rổ. |
| 821116 | HSK 2 | `打车` | `example_zh` | 下雨了，路边的公交站不好等车，咱们打车吧。 | 今天下雨了，坐公交车太慢，我们打车去吧。 |
| 821116 | HSK 2 | `打车` | `example_pinyin` | Xià yǔ le, lùbiān de gōngjiāozhàn bù hǎo děng chē, zánmen dǎchē ba. | Jīntiān xià yǔ le, zuò gōngjiāochē tài màn, wǒmen dǎchē qù ba. |
| 821116 | HSK 2 | `打车` | `example_vi` | Trời mưa rồi, ở trạm xe buýt bên đường khó đợi xe lắm, tụi mình gọi taxi đi. | Hôm nay trời mưa rồi, đi xe buýt chậm lắm, chúng ta bắt taxi đi nhé. |
| 821117 | HSK 2 | `打开` | `example_zh` | 请大家把课本打开到第三十六页。 | 现在八点了，请同学们打开书，我们开始上课。 |
| 821117 | HSK 2 | `打开` | `example_pinyin` | Qǐng dàjiā bǎ kèběn dǎkāi dào dì sānshíliù yè. | Xiànzài bā diǎn le, qǐng tóngxuémen dǎkāi shū, wǒmen kāishǐ shàngkè. |
| 821117 | HSK 2 | `打开` | `example_vi` | Mời cả lớp mở sách giáo khoa ra trang ba mươi sáu. | Bây giờ tám giờ rồi, mời các bạn mở sách ra, chúng ta bắt đầu vào học. |
| 821118 | HSK 2 | `但` | `example_zh` | 这套房子位置很好，但客厅稍微小了一点儿。 | 我非常想去北京旅游，但今年没有时间。 |
| 821118 | HSK 2 | `但` | `example_pinyin` | Zhè tào fángzi wèizhi hěn hǎo, dàn kètīng shāowēi xiǎo le yìdiǎnr. | Wǒ fēicháng xiǎng qù Běijīng lǚyóu, dàn jīnnián méiyǒu shíjiān. |
| 821118 | HSK 2 | `但` | `example_vi` | Căn hộ này vị trí rất đẹp, nhưng phòng khách hơi nhỏ một chút. | Tôi rất muốn đi du lịch Bắc Kinh, nhưng năm nay không có thời gian. |
| 821119 | HSK 2 | `地` | `example_zh` | 他仔细地把刚刚写好的作文检查了两遍。 | 弟弟很快乐地唱着歌走进教室来。 |
| 821119 | HSK 2 | `地` | `example_pinyin` | Tā zǐxì de bǎ gānggāng xiěhǎo de zuòwén jiǎnchá le liǎng biàn. | Dìdi hěn kuàilè de chàngzhe gē zǒujìn jiàoshì lái. |
| 821119 | HSK 2 | `地` | `example_vi` | Cậu ấy kiểm tra kỹ lưỡng bài tập làm văn vừa viết xong hai lượt. | Em trai vừa hát vừa vui vẻ bước vào lớp học. |
| 821120 | HSK 2 | `等` | `example_zh` | 我在学校图书馆门口等你，不见不散。 | 小王已经在门口等了十分钟，我们快走吧。 |
| 821120 | HSK 2 | `等` | `example_pinyin` | Wǒ zài xuéxiào túshūguǎn ménkǒu děng nǐ, bú jiàn bú sàn. | Xiǎo Wáng yǐjīng zài ménkǒu děng le shí fēnzhōng, wǒmen kuài zǒu ba. |
| 821120 | HSK 2 | `等` | `example_vi` | Mình đợi bạn ở cổng thư viện trường, không gặp không về nhé. | Tiểu Vương đã đợi ở cổng mười phút rồi, tụi mình đi nhanh thôi. |
| 821121 | HSK 2 | `点` | `example_zh` | 大家快看看菜单，想吃什么菜就赶紧点吧。 | 这家饭馆的饺子和鸡蛋很好吃，我们点一点儿吧。 |
| 821121 | HSK 2 | `点` | `example_pinyin` | Dàjiā kuài kànkan càidān, xiǎng chī shénme cài jiù gǎnjǐn diǎn ba. | Zhè jiā fànguǎn de jiǎozi hé jīdàn hěn hǎochī, wǒmen diǎn yìdiǎnr ba. |
| 821121 | HSK 2 | `点` | `example_vi` | Mọi người xem nhanh thực đơn đi, muốn ăn món gì thì gọi ngay nhé. | Sủi cảo và trứng ở quán cơm này rất ngon, chúng mình gọi một ít đi nhé. |
| 821122 | HSK 2 | `动` | `example_zh` | 坐了三个小时火车，腿都有点儿麻了，快起来动一动吧。 | 你在椅子上坐了两个小时，快起来动一动吧！ |
| 821122 | HSK 2 | `动` | `example_pinyin` | Zuò le sān gè xiǎoshí huǒchē, tuǐ dōu yǒudiǎnr má le, kuài qǐlái dòng yi dòng ba. | Nǐ zài yǐzi shàng zuò le liǎng gè xiǎoshí, kuài qǐlái dòng yi dòng ba! |
| 821122 | HSK 2 | `动` | `example_vi` | Ngồi tàu hỏa ba tiếng chân tê cả rồi, mau đứng lên cử động chút đi. | Bạn ngồi trên ghế hai tiếng rồi, mau đứng dậy vận động chút đi! |
| 821123 | HSK 2 | `飞` | `example_zh` | 一群白色的水鸟正从湖面上方飞过。 | 两只白色的小鸟从我们前面飞过去了。 |
| 821123 | HSK 2 | `飞` | `example_pinyin` | Yì qún báisè de shuǐniǎo zhèng cóng húmiàn shàngfāng fēiguò. | Liǎng zhī báisè de xiǎo niǎo cóng wǒmen qiánmiàn fēiguòqù le. |
| 821123 | HSK 2 | `飞` | `example_vi` | Một đàn chim nước màu trắng đang bay ngang qua phía trên mặt hồ. | Hai chú chim nhỏ màu trắng vừa bay ngang qua phía trước mặt chúng tôi. |
| 821124 | HSK 2 | `高中` | `example_zh` | 妹妹上高中以后学习更自觉也更努力了。 | 我哥哥现在在上海的一家好高中上学。 |
| 821124 | HSK 2 | `高中` | `example_pinyin` | Mèimei shàng gāozhōng yǐhòu xuéxí gèng zìjué yě gèng nǔlì le. | Wǒ gēge xiànzài zài Shànghǎi de yì jiā hǎo gāozhōng shàngxué. |
| 821124 | HSK 2 | `高中` | `example_vi` | Sau khi lên cấp ba, em gái học tập tự giác và chăm chỉ hơn hẳn. | Anh trai tôi hiện đang học ở một trường cấp ba tốt tại Thượng Hải. |
| 821125 | HSK 2 | `个子` | `example_zh` | 那个高个子男生是学校篮球队的队长。 | 我弟弟今年十二岁了，个子比我高一点儿。 |
| 821125 | HSK 2 | `个子` | `example_pinyin` | Nàge gāo gèzi nánshēng shì xuéxiào lánqiúduì de duìzhǎng. | Wǒ dìdi jīnnián shí'èr suì le, gèzi bǐ wǒ gāo yìdiǎnr. |
| 821125 | HSK 2 | `个子` | `example_vi` | Cậu nam sinh dáng cao kia là đội trưởng đội bóng rổ của trường. | Em trai tôi năm nay mười hai tuổi rồi, dáng người cao hơn tôi một chút. |
| 821126 | HSK 2 | `跟` | `example_zh` | 你一会儿跟我一起去超市买点儿水果好吗？ | 你下午跟我一起去商店买一点儿面包好吗？ |
| 821126 | HSK 2 | `跟` | `example_pinyin` | Nǐ yíhuìr gēn wǒ yìqǐ qù chāoshì mǎi diǎnr shuǐguǒ hǎo ma? | Nǐ xiàwǔ gēn wǒ yìqǐ qù shāngdiàn mǎi yìdiǎnr miànbāo hǎo ma? |
| 821126 | HSK 2 | `跟` | `example_vi` | Lát nữa bạn đi siêu thị mua ít trái cây cùng mình nhé? | Chiều nay bạn đi cửa hàng mua một ít bánh mì cùng mình nhé? |
| 821127 | HSK 2 | `公交车` | `example_zh` | 早上坐公交车上班既省钱又环保。 | 我家前面就有公交车站，坐公交车去医院很近。 |
| 821127 | HSK 2 | `公交车` | `example_pinyin` | Zǎoshang zuò gōngjiāochē shàngbān jì shěngqián yòu huánbǎo. | Wǒ jiā qiánmiàn jiù yǒu gōngjiāochēzhàn, zuò gōngjiāochē qù yīyuàn hěn jìn. |
| 821127 | HSK 2 | `公交车` | `example_vi` | Buổi sáng đi làm bằng xe buýt vừa tiết kiệm tiền vừa bảo vệ môi trường. | Ngay phía trước nhà tôi có trạm xe buýt, đi xe buýt tới bệnh viện rất gần. |
| 821128 | HSK 2 | `过` | `example_zh` | 过马路时要走人行横道，看清红绿灯。 | 他走过饭店门前，看见好朋友小王在里面吃饭。 |
| 821128 | HSK 2 | `过` | `example_pinyin` | Guò mǎlù shí yào zǒu rénxínghéngdào, kànqīng hónglǜdēng. | Tā zǒuguò fàndiàn ménqián, kànjiàn hǎo péngyou Xiǎo Wáng zài lǐmiàn chīfàn. |
| 821128 | HSK 2 | `过` | `example_vi` | Khi qua đường phải đi đúng vạch sang đường và quan sát kỹ đèn giao thông. | Cậu ấy đi ngang qua trước cửa nhà hàng, trông thấy bạn thân Tiểu Vương đang ăn cơm bên trong. |
| 821129 | HSK 2 | `过来` | `example_zh` | 桌上有刚泡好的花茶，你快过来尝尝。 | 茶已经热了，你快过来喝一点儿吧！ |
| 821129 | HSK 2 | `过来` | `example_pinyin` | Zhuō shàng yǒu gāng pàohǎo de huāchá, nǐ kuài guòlái chángchang. | Chá yǐjīng rè le, nǐ kuài guòlái hē yìdiǎnr ba! |
| 821129 | HSK 2 | `过来` | `example_vi` | Trên bàn có trà hoa vừa pha xong, bạn mau lại đây nếm thử đi. | Trà nóng rồi đấy, bạn mau qua đây uống một chút đi! |
| 821130 | HSK 2 | `过年` | `example_zh` | 无论离家多远，许多人春节都尽量赶回家过年。 | 去年过年的时候，我们一家人都在家里做饭。 |
| 821130 | HSK 2 | `过年` | `example_pinyin` | Wúlùn lí jiā duō yuǎn, xǔduō rén Chūnjié dōu jìnliàng gǎnhuí jiā guònián. | Qùnián guònián de shíhou, wǒmen yì jiā rén dōu zài jiālǐ zuò fàn. |
| 821130 | HSK 2 | `过年` | `example_vi` | Dù xa nhà đến đâu, vào dịp Tết nhiều người đều cố gắng thu xếp về đón năm mới. | Dịp đón Tết năm ngoái, cả gia đình tôi đều cùng nhau nấu cơm ở nhà. |
| 821131 | HSK 2 | `过去` | `example_zh` | 朋友在马路对面等我，我现在就过去找他。 | 朋友在门口那边等我，我现在就走过去找他。 |
| 821131 | HSK 2 | `过去` | `example_pinyin` | Péngyou zài mǎlù duìmiàn děng wǒ, wǒ xiànzài jiù guòqù zhǎo tā. | Péngyou zài ménkǒu nàbian děng wǒ, wǒ xiànzài jiù zǒu guòqù zhǎo tā. |
| 821131 | HSK 2 | `过去` | `example_vi` | Bạn đang đợi mình bên kia đường, mình đi qua tìm cậu ấy ngay đây. | Bạn đang đợi mình ở phía cổng kia, mình đi qua tìm cậu ấy ngay đây. |
| 821132 | HSK 2 | `还是` | `example_zh` | 周末你打算去图书馆学习，还是去体育馆游泳？ | 星期天你想在家里看书，还是跟我去商场买衣服？ |
| 821132 | HSK 2 | `还是` | `example_pinyin` | Zhōumò nǐ dǎsuàn qù túshūguǎn xuéxí, háishi qù tǐyùguǎn yóuyǒng? | Xīngqītiān nǐ xiǎng zài jiālǐ kànshū, háishi gēn wǒ qù shāngchǎng mǎi yīfu? |
| 821132 | HSK 2 | `还是` | `example_vi` | Cuối tuần bạn định tới thư viện học bài hay ra nhà thi đấu đi bơi? | Chủ nhật bạn muốn ở nhà đọc sách hay đi trung tâm thương mại mua quần áo cùng mình? |
| 821133 | HSK 2 | `黑色` | `example_zh` | 那辆停在树荫下的黑色汽车是我叔叔的。 | 爸爸买了一块黑色的手表，非常好看。 |
| 821133 | HSK 2 | `黑色` | `example_pinyin` | Nà liàng tíng zài shùyīn xià de hēisè qìchē shì wǒ shūshu de. | Bàba mǎi le yí kuài hēisè de shǒubiǎo, fēicháng hǎokàn. |
| 821133 | HSK 2 | `黑色` | `example_vi` | Chiếc ô tô màu đen đậu dưới bóng cây kia là của chú tôi. | Bố mới mua một chiếc đồng hồ màu đen, trông rất đẹp. |
| 821134 | HSK 2 | `红茶` | `example_zh` | 秋天微凉时喝一杯暖胃的红茶很舒服。 | 天气这么冷，喝一点儿热红茶非常舒服。 |
| 821134 | HSK 2 | `红茶` | `example_pinyin` | Qiūtiān wēiliáng shí hē yì bēi nuǎnwèi de hóngchá hěn shūfu. | Tiānqì zhème lěng, hē yìdiǎnr rè hóngchá fēicháng shūfu. |
| 821134 | HSK 2 | `红茶` | `example_vi` | Mùa thu se lạnh uống một tách hồng trà ấm bụng rất dễ chịu. | Thời tiết lạnh thế này, uống một chút hồng trà nóng rất dễ chịu. |
| 821135 | HSK 2 | `红色` | `example_zh` | 过年时街道两边挂满了喜庆的红色灯笼。 | 姐姐非常喜欢穿那件红色的新衣服。 |
| 821135 | HSK 2 | `红色` | `example_pinyin` | Guònián shí jiēdào liǎng biān guàmǎn le xǐqìng de hóngsè dēnglong. | Jiějie fēicháng xǐhuan chuān nà jiàn hóngsè de xīn yīfu. |
| 821135 | HSK 2 | `红色` | `example_vi` | Dịp Tết hai bên đường treo kín những chiếc đèn lồng màu đỏ rộn ràng niềm vui. | Chị gái rất thích mặc chiếc áo mới màu đỏ kia. |
| 821136 | HSK 2 | `花` | `example_zh` | 为了学好发音，他每天花半小时跟着录音跟读。 | 每天晚上哥哥都花一个小时看汉语书。 |
| 821136 | HSK 2 | `花` | `example_pinyin` | Wèile xuéhǎo fāyīn, tā měitiān huā bàn xiǎoshí gēnzhe lùyīn gēndú. | Měitiān wǎnshang gēge dōu huā yí gè xiǎoshí kàn Hànyǔ shū. |
| 821136 | HSK 2 | `花` | `example_vi` | Để học chuẩn phát âm, ngày nào cậu ấy cũng bỏ ra nửa tiếng đọc theo file nghe. | Mỗi tối anh trai đều dành một tiếng đồng hồ đọc sách tiếng Hán. |
| 821137 | HSK 2 | `花` | `example_zh` | 春天来了，公园里的各种花都开了。 | 学校前面有很多好看的花，我们去看一看吧。 |
| 821137 | HSK 2 | `花` | `example_pinyin` | Chūntiān lái le, gōngyuán lǐ de gè zhǒng huā dōu kāi le. | Xuéxiào qiánmiàn yǒu hěn duō hǎokàn de huā, wǒmen qù kàn yi kàn ba. |
| 821137 | HSK 2 | `花` | `example_vi` | Mùa xuân về rồi, đủ các loài hoa trong công viên đều đã nở rộ. | Phía trước trường học có rất nhiều hoa đẹp, tụi mình ra xem chút đi. |
| 821138 | HSK 2 | `画` | `example_zh` | 客厅墙上挂着一幅姐姐亲手画的山水画。 | 妹妹从小就很喜欢画小猫和小狗。 |
| 821138 | HSK 2 | `画` | `example_pinyin` | Kètīng qiáng shàng guàzhe yì fú jiějie qīnshǒu huà de shānshuǐhuà. | Mèimei cóngxiǎo jiù hěn xǐhuan huà xiǎo māo hé xiǎo gǒu. |
| 821138 | HSK 2 | `画` | `example_vi` | Trên tường phòng khách treo một bức tranh sơn thủy do tự tay chị gái vẽ. | Em gái từ nhỏ đã rất thích vẽ mèo con và cún con. |
| 821139 | HSK 2 | `坏` | `example_zh` | 手机屏幕不小心摔坏了，得送去修一修。 | 我的手机昨天坏了，我想去商场买一个新的。 |
| 821139 | HSK 2 | `坏` | `example_pinyin` | Shǒujī píngmù bù xiǎoxīn shuāihuài le, děi sòngqù xiū yì xiū. | Wǒ de shǒujī zuótiān huài le, wǒ xiǎng qù shāngchǎng mǎi yí gè xīn de. |
| 821139 | HSK 2 | `坏` | `example_vi` | Màn hình điện thoại lỡ làm rơi nứt hỏng rồi, phải mang đi sửa thôi. | Điện thoại của mình hôm qua hỏng rồi, mình muốn ra trung tâm thương mại mua chiếc mới. |
| 821140 | HSK 2 | `回来` | `example_zh` | 妈妈去菜市场买菜了，大概十点半回来。 | 妈妈去超市买菜了，上午十点半回来。 |
| 821140 | HSK 2 | `回来` | `example_pinyin` | Māma qù càishìchǎng mǎicài le, dàgài shí diǎn bàn huílái. | Māma qù chāoshì mǎicài le, shàngwǔ shí diǎn bàn huílái. |
| 821140 | HSK 2 | `回来` | `example_vi` | Mẹ đi chợ mua đồ ăn rồi, khoảng mười giờ rưỡi sẽ quay về. | Mẹ đi siêu thị mua thức ăn rồi, mười giờ rưỡi sáng sẽ quay về. |
| 821141 | HSK 2 | `回去` | `example_zh` | 天色不早了，我也该收拾东西回去了。 | 现在十一点了，时间不早了，我回去了。 |
| 821141 | HSK 2 | `回去` | `example_pinyin` | Tiānsè bù zǎo le, wǒ yě gāi shōushi dōngxi huíqù le. | Xiànzài shíyī diǎn le, shíjiān bù zǎo le, wǒ huíqù le. |
| 821141 | HSK 2 | `回去` | `example_vi` | Trời muộn rồi, mình cũng nên thu dọn đồ đạc về thôi. | Bây giờ mười một giờ rồi, không còn sớm nữa, mình về đây. |
| 821142 | HSK 2 | `机票` | `example_zh` | 提前一个月在网上预订机票通常会便宜很多。 | 我昨天买好了下周二去中国的机票。 |
| 821142 | HSK 2 | `机票` | `example_pinyin` | Tíqián yí gè yuè zài wǎngshang yùdìng jīpiào tōngcháng huì piányi hěn duō. | Wǒ zuótiān mǎihǎo le xià zhōu'èr qù Zhōngguó de jīpiào. |
| 821142 | HSK 2 | `机票` | `example_vi` | Đặt vé máy bay trực tuyến trước một tháng thường sẽ rẻ hơn nhiều. | Hôm qua tôi đã mua xong vé máy bay sang Trung Quốc vào thứ Ba tuần tới. |
| 821143 | HSK 2 | `记得` | `example_zh` | 我至今还记得第一次用汉语点菜时的情景。 | 我还记得两年前和王老师说话的那一天。 |
| 821143 | HSK 2 | `记得` | `example_pinyin` | Wǒ zhìjīn hái jìde dì yī cì yòng Hànyǔ diǎncài shí de qíngjǐng. | Wǒ hái jìde liǎng nián qián hé Wáng lǎoshī shuōhuà de nà yì tiān. |
| 821143 | HSK 2 | `记得` | `example_vi` | Đến giờ tôi vẫn nhớ khung cảnh lần đầu tiên gọi món bằng tiếng Trung. | Tôi vẫn nhớ cái ngày nói chuyện với thầy Vương hai năm về trước. |
| 821144 | HSK 2 | `间` | `example_zh` | 我租的是一间带独立阳台的朝南卧室。 | 这间大教室里现在有三十个学生。 |
| 821144 | HSK 2 | `间` | `example_pinyin` | Wǒ zū de shì yì jiān dài dúlì yángtái de cháonán wòshì. | Zhè jiān dà jiàoshì lǐ xiànzài yǒu sānshí gè xuéshēng. |
| 821144 | HSK 2 | `间` | `example_vi` | Phòng tôi thuê là một phòng ngủ hướng nam có ban công riêng. | Trong phòng học lớn này hiện đang có ba mươi học sinh. |
| 821145 | HSK 2 | `教` | `example_zh` | 张老师不仅教我们发音，还教我们唱中文歌。 | 李老师教我们读汉字，也教我们唱中文歌。 |
| 821145 | HSK 2 | `教` | `example_pinyin` | Zhāng lǎoshī bùjǐn jiāo wǒmen fāyīn, hái jiāo wǒmen chàng Zhōngwén gē. | Lǐ lǎoshī jiāo wǒmen dú Hànzì, yě jiāo wǒmen chàng Zhōngwén gē. |
| 821145 | HSK 2 | `教` | `example_vi` | Thầy Trương không chỉ dạy chúng tôi phát âm mà còn dạy hát tiếng Trung. | Cô Lý dạy chúng tôi đọc chữ Hán và cũng dạy hát bài hát tiếng Trung. |
| 821146 | HSK 2 | `进来` | `example_zh` | 敲门的是小王吗？门没锁，直接进来吧。 | 小王吗？快进来喝茶休息一下吧！ |
| 821146 | HSK 2 | `进来` | `example_pinyin` | Qiāomén de shì Xiǎo Wáng ma? Mén méi suǒ, zhíjiē jìnlái ba. | Xiǎo Wáng ma? Kuài jìnlái hē chá xiūxi yíxià ba! |
| 821146 | HSK 2 | `进来` | `example_vi` | Người gõ cửa là Tiểu Vương phải không? Cửa không khóa, cứ vào thẳng đi. | Tiểu Vương đấy à? Mau vào uống trà nghỉ ngơi một lát đi! |
| 821147 | HSK 2 | `进去` | `example_zh` | 图书馆已经开门了，我们排队进去借书吧。 | 商店已经开门了，我们快进去买东西吧！ |
| 821147 | HSK 2 | `进去` | `example_pinyin` | Túshūguǎn yǐjīng kāimén le, wǒmen páiduì jìnqù jièshū ba. | Shāngdiàn yǐjīng kāimén le, wǒmen kuài jìnqù mǎi dōngxi ba! |
| 821147 | HSK 2 | `进去` | `example_vi` | Thư viện mở cửa rồi, chúng ta xếp hàng vào mượn sách nhé. | Cửa hàng mở cửa rồi kìa, tụi mình mau vào mua đồ đi! |
| 821148 | HSK 2 | `经常` | `example_zh` | 下班以后我经常顺路去菜市场买新鲜水果。 | 下班后爸爸经常去超市买一些水果回来。 |
| 821148 | HSK 2 | `经常` | `example_pinyin` | Xiàbān yǐhòu wǒ jīngcháng shùnlù qù càishìchǎng mǎi xīnxiān shuǐguǒ. | Xiàbān hòu bàba jīngcháng qù chāoshì mǎi yìxiē shuǐguǒ huílái. |
| 821148 | HSK 2 | `经常` | `example_vi` | Sau giờ tan làm tôi thường tiện đường ghé chợ mua trái cây tươi. | Sau giờ tan làm bố thường ghé siêu thị mua một ít trái cây mang về. |
| 821149 | HSK 2 | `酒店` | `example_zh` | 我们预订的酒店就在市中心地铁站对面。 | 我们住的酒店就在飞机场前面，非常近。 |
| 821149 | HSK 2 | `酒店` | `example_pinyin` | Wǒmen yùdìng de jiǔdiàn jiù zài shìzhōngxīn dìtiězhàn duìmiàn. | Wǒmen zhù de jiǔdiàn jiù zài fēijīchǎng qiánmiàn, fēicháng jìn. |
| 821149 | HSK 2 | `酒店` | `example_vi` | Khách sạn chúng tôi đặt nằm ngay đối diện ga tàu điện ngầm trung tâm. | Khách sạn chúng tôi ở nằm ngay phía trước sân bay, rất gần. |
| 821150 | HSK 2 | `开学` | `example_zh` | 下周一就开学了，我准备好了所有课本。 | 下周就要开学了，我买好了新书包和新笔。 |
| 821150 | HSK 2 | `开学` | `example_pinyin` | Xià zhōuyī jiù kāixué le, wǒ zhǔnbèihǎo le suǒyǒu kèběn. | Xià zhōu jiù yào kāixué le, wǒ mǎihǎo le xīn shūbāo hé xīn bǐ. |
| 821150 | HSK 2 | `开学` | `example_vi` | Thứ Hai tuần sau là tựu trường rồi, mình đã chuẩn bị đủ sách giáo khoa. | Tuần sau là tựu trường rồi, mình đã mua sẵn cặp sách mới và bút mới. |
| 821151 | HSK 2 | `考` | `example_zh` | 他明年打算考北京的一所重点大学。 | 姐姐明年想考中国的大学。 |
| 821151 | HSK 2 | `考` | `example_pinyin` | Tā míngnián dǎsuàn kǎo Běijīng de yì suǒ zhòngdiǎn dàxué. | Jiějie míngnián xiǎng kǎo Zhōngguó de dàxué. |
| 821151 | HSK 2 | `考` | `example_vi` | Năm sau cậu ấy dự định thi vào một trường đại học trọng điểm ở Bắc Kinh. | Sang năm chị gái muốn thi vào trường đại học ở Trung Quốc. |
| 821152 | HSK 2 | `裤子` | `example_zh` | 这条黑裤子的裤脚太长，需要修改一下。 | 那条黑色的裤子五百块，太贵了，我不买了。 |
| 821152 | HSK 2 | `裤子` | `example_pinyin` | Zhè tiáo hēi kùzi de kùjiǎo tài cháng, xūyào xiūgǎi yíxià. | Nà tiáo hēisè de kùzi wǔ bǎi kuài, tài guì le, wǒ bù mǎi le. |
| 821152 | HSK 2 | `裤子` | `example_vi` | Ống chiếc quần đen này hơi dài, cần lên gấu một chút. | Chiếc quần màu đen kia năm trăm tệ, đắt quá, mình không mua nữa đâu. |
| 821153 | HSK 2 | `快要` | `example_zh` | 快要下班了，我把手头最后一点儿事做完。 | 已经八点了，快要上课了，同学们快跑吧！ |
| 821153 | HSK 2 | `快要` | `example_pinyin` | Kuàiyào xiàbān le, wǒ bǎ shǒutóu zuìhòu yìdiǎnr shì zuòwán. | Yǐjīng bā diǎn le, kuàiyào shàngkè le, tóngxuémen kuài pǎo ba! |
| 821153 | HSK 2 | `快要` | `example_vi` | Sắp tan làm rồi, mình làm nốt chút việc cuối cùng đang dở tay. | Tám giờ rồi, sắp vào tiết rồi, các bạn chạy nhanh lên! |
| 821154 | HSK 2 | `篮球` | `example_zh` | 下课铃一响，他们就抱着篮球往操场跑。 | 下课了，男同学们拿着篮球跑出去玩了。 |
| 821154 | HSK 2 | `篮球` | `example_pinyin` | Xiàkè líng yì xiǎng, tāmen jiù bàozhe lánqiú wǎng cāochǎng pǎo. | Xiàkè le, nán tóngxuémen názhe lánqiú pǎochūqù wán le. |
| 821154 | HSK 2 | `篮球` | `example_vi` | Chuông tan học vừa reo, tụi nó đã ôm quả bóng rổ chạy ùa ra sân. | Tan học rồi, các bạn nam cầm bóng rổ chạy ùa ra ngoài chơi. |
| 821155 | HSK 2 | `里面` | `example_zh` | 天黑了，快把外面的衣服收进屋子里面来。 | 我的大书包里面有一本汉语书和两个本子。 |
| 821155 | HSK 2 | `里面` | `example_pinyin` | Tiān hēi le, kuài bǎ wàimiàn de yīfu shōujìn wūzi lǐmiàn lái. | Wǒ de dà shūbāo lǐmiàn yǒu yì běn Hànyǔ shū hé liǎng gè běnzi. |
| 821155 | HSK 2 | `里面` | `example_vi` | Trời tối rồi, mau thu quần áo bên ngoài vào trong nhà đi. | Bên trong chiếc cặp lớn của mình có một quyển sách tiếng Hán và hai quyển vở. |
| 821157 | HSK 2 | `路上` | `example_zh` | 明天你去上海出差，路上注意安全。 | 现在下雨了，去机场的路上车很多，你早一点儿出门。 |
| 821157 | HSK 2 | `路上` | `example_pinyin` | Míngtiān nǐ qù Shànghǎi chūchāi, lùshang zhùyì ānquán. | Xiànzài xià yǔ le, qù jīchǎng de lùshang chē hěn duō, nǐ zǎo yìdiǎnr chūmén. |
| 821157 | HSK 2 | `路上` | `example_vi` | Mai bạn đi Thượng Hải công tác, trên đường đi nhớ chú ý an toàn nhé. | Trời đang mưa đấy, trên đường ra sân bay đông xe lắm, bạn ra khỏi nhà sớm một chút nhé. |
| 821158 | HSK 2 | `绿茶` | `example_zh` | 吃完午饭泡一杯清香的绿茶有助于消化。 | 吃完午饭，爷爷经常喝一点儿热绿茶。 |
| 821158 | HSK 2 | `绿茶` | `example_pinyin` | Chīwán wǔfàn pào yì bēi qīngxiāng de lǜchá yǒuzhùyú xiāohuà. | Chīwán wǔfàn, yéye jīngcháng hē yìdiǎnr rè lǜchá. |
| 821158 | HSK 2 | `绿茶` | `example_vi` | Ăn trưa xong pha một tách trà xanh thanh mát rất có ích cho tiêu hóa. | Ăn trưa xong, ông nội hay uống một chút trà xanh nóng. |
| 821159 | HSK 2 | `绿色` | `example_zh` | 春风吹过以后，公园的草坪变成了一片绿色。 | 妹妹买了两件绿色的衣服和一条黑色的裤子。 |
| 821159 | HSK 2 | `绿色` | `example_pinyin` | Chūnfēng chuīguò yǐhòu, gōngyuán de cǎopíng biànchéng le yí piàn lǜsè. | Mèimei mǎi le liǎng jiàn lǜsè de yīfu hé yì tiáo hēisè de kùzi. |
| 821159 | HSK 2 | `绿色` | `example_vi` | Sau làn gió xuân thổi qua, bãi cỏ trong công viên hóa thành một mảng xanh mướt. | Em gái đã mua hai chiếc áo màu xanh lá và một chiếc quần màu đen. |
| 821160 | HSK 2 | `没意思` | `example_zh` | 周末整天待在家里打游戏太没意思了，不如去爬山。 | 每天在家里看电视太没意思了，我们出去走路吧。 |
| 821160 | HSK 2 | `没意思` | `example_pinyin` | Zhōumò zhěngtiān dāi zài jiā lǐ dǎ yóuxì tài méi yìsi le, bùrú qù páshān. | Měitiān zài jiālǐ kàn diànshì tài méi yìsi le, wǒmen chūqù zǒulù ba. |
| 821160 | HSK 2 | `没意思` | `example_vi` | Cuối tuần suốt ngày ở nhà chơi game chán ngắt, chi bằng đi leo núi. | Ngày nào cũng ở nhà xem tivi chán lắm, tụi mình ra ngoài đi bộ đi. |
| 821161 | HSK 2 | `门口` | `example_zh` | 外卖员已经把午饭送到小区大门口了。 | 张先生已经在饭馆门口等我们十多分钟了。 |
| 821161 | HSK 2 | `门口` | `example_pinyin` | Wàimàiyuán yǐjīng bǎ wǔfàn sòngdào xiǎoqū dàménkǒu le. | Zhāng xiānsheng yǐjīng zài fànguǎn ménkǒu děng wǒmen shí duō fēnzhōng le. |
| 821161 | HSK 2 | `门口` | `example_vi` | Người giao đồ đã giao cơm trưa tới cổng chính khu dân cư rồi. | Ông Trương đã đợi chúng tôi ở cổng quán cơm hơn mười phút rồi đấy. |
| 821162 | HSK 2 | `门票` | `example_zh` | 周末这座历史博物馆需要提前预约免费门票。 | 那家新电影院的门票五十元，星期天去的人很多。 |
| 821162 | HSK 2 | `门票` | `example_pinyin` | Zhōumò zhè zuò lìshǐ bówùguǎn xūyào tíqián yùyuē miǎnfèi ménpiào. | Nà jiā xīn diànyǐngyuàn de ménpiào wǔshí yuán, xīngqītiān qù de rén hěn duō. |
| 821162 | HSK 2 | `门票` | `example_vi` | Cuối tuần bảo tàng lịch sử này cần đặt trước vé vào cửa miễn phí. | Vé vào cửa rạp chiếu phim mới kia giá năm mươi tệ, Chủ nhật người đi xem đông lắm. |
| 821163 | HSK 2 | `面` | `example_zh` | 湖面非常平静，好像一面大镜子。 | 这个大本子这面写着名字，那面有画。 |
| 821163 | HSK 2 | `面` | `example_pinyin` | Húmiàn fēicháng píngjìng, hǎoxiàng yí miàn dà jìngzi. | Zhège dà běnzi zhè miàn xiězhe míngzi, nà miàn yǒu huà. |
| 821163 | HSK 2 | `面` | `example_vi` | Mặt hồ rất phẳng lặng, trông giống như một chiếc gương lớn. | Cuốn sổ lớn này mặt này có ghi tên, mặt kia có hình vẽ. |
| 821164 | HSK 2 | `名` | `example_zh` | 我们学校有五十多名经验丰富的中文教师。 | 我们学校有二十名汉语老师和三百名学生。 |
| 821164 | HSK 2 | `名` | `example_pinyin` | Wǒmen xuéxiào yǒu wǔshí duō míng jīngyàn fēngfù de Zhōngwén jiàoshī. | Wǒmen xuéxiào yǒu èrshí míng Hànyǔ lǎoshī hé sān bǎi míng xuéshēng. |
| 821164 | HSK 2 | `名` | `example_vi` | Trường chúng tôi có hơn năm mươi giáo viên tiếng Trung giàu kinh nghiệm. | Trường chúng tôi có hai mươi giáo viên tiếng Hán và ba trăm học sinh. |
| 821165 | HSK 2 | `拿` | `example_zh` | 出门时忘了拿雨伞，幸好雨下得不大。 | 出门时请拿好你的手机和车票，不要忘了。 |
| 821165 | HSK 2 | `拿` | `example_pinyin` | Chūmén shí wàng le ná yǔsǎn, xìnghǎo yǔ xià de bú dà. | Chūmén shí qǐng náhǎo nǐ de shǒujī hé chēpiào, búyào wàng le. |
| 821165 | HSK 2 | `拿` | `example_vi` | Lúc ra cửa quên cầm ô theo, may mà trời mưa không lớn. | Khi ra khỏi nhà nhớ cầm theo điện thoại và vé xe của bạn nhé, đừng để quên đấy. |
| 821166 | HSK 2 | `那么` | `example_zh` | 既然大家都没有意见，那么这件事就这样定了。 | 你这么忙，那么我明天上午再来找你吧。 |
| 821166 | HSK 2 | `那么` | `example_pinyin` | Jìrán dàjiā dōu méiyǒu yìjian, nàme zhè jiàn shì jiù zhèyàng dìng le. | Nǐ zhème máng, nàme wǒ míngtiān shàngwǔ zài lái zhǎo nǐ ba. |
| 821166 | HSK 2 | `那么` | `example_vi` | Nếu mọi người đều không có ý kiến gì, vậy thì việc này quyết định như thế nhé. | Bạn bận như vậy thì sáng mai mình lại tới tìm bạn nhé. |
| 821167 | HSK 2 | `那样` | `example_zh` | 如果按她说的那样提前复习，考试就不容易紧张了。 | 李老师说得对，我们不能那样做。 |
| 821167 | HSK 2 | `那样` | `example_pinyin` | Rúguǒ àn tā shuō de nàyàng tíqián fùxí, kǎoshì jiù bù róngyì jǐnzhāng le. | Lǐ lǎoshī shuō de duì, wǒmen bù néng nàyàng zuò. |
| 821167 | HSK 2 | `那样` | `example_vi` | Nếu ôn tập trước như cách cô ấy nói vậy thì khi thi sẽ đỡ hồi hộp hơn. | Cô Lý nói đúng đấy, chúng ta không thể làm như vậy được. |
| 821168 | HSK 2 | `奶茶` | `example_zh` | 天气热的时候喝一杯少糖冰奶茶真解渴。 | 饭馆旁边那家小店的奶茶非常便宜，小兰很爱喝。 |
| 821168 | HSK 2 | `奶茶` | `example_pinyin` | Tiānqì rè de shíhou hē yì bēi shǎotáng bīng nǎichá zhēn jiěkě. | Fànguǎn pángbiān nà jiā xiǎo diàn de nǎichá fēicháng piányi, Xiǎolán hěn ài hē. |
| 821168 | HSK 2 | `奶茶` | `example_vi` | Trời nóng uống một ly trà sữa đá ít đường thật giải khát. | Trà sữa ở quán nhỏ bên cạnh nhà hàng rất rẻ, Tiểu Lan rất thích uống. |
| 821169 | HSK 2 | `奶奶` | `example_zh` | 过年时奶奶总是做很多好吃的菜等我们回来。 | 过年时，奶奶在家里给我们做了很多好吃的菜。 |
| 821169 | HSK 2 | `奶奶` | `example_pinyin` | Guònián shí nǎinai zǒngshì zuò hěn duō hǎochī de cài děng wǒmen huílái. | Guònián shí, nǎinai zài jiālǐ gěi wǒmen zuò le hěn duō hǎochī de cài. |
| 821169 | HSK 2 | `奶奶` | `example_vi` | Dịp Tết bà nội luôn nấu rất nhiều món ngon đợi chúng tôi về. | Dịp Tết, bà nội ở nhà nấu cho chúng tôi rất nhiều món ăn ngon. |
| 821170 | HSK 2 | `男孩儿` | `example_zh` | 那个穿蓝色外套的小男孩儿是我侄子。 | 那个穿白色衣服的小男孩儿是我的弟弟。 |
| 821170 | HSK 2 | `男孩儿` | `example_pinyin` | Nàge chuān lánsè wàitào de xiǎo nánháir shì wǒ zhízi. | Nàge chuān báisè yīfu de xiǎo nánháir shì wǒ de dìdi. |
| 821170 | HSK 2 | `男孩儿` | `example_vi` | Cậu bé mặc áo khoác xanh lam kia là cháu trai của tôi. | Cậu bé mặc chiếc áo màu trắng kia là em trai của tôi đấy. |
| 821171 | HSK 2 | `鸟` | `example_zh` | 清晨树林里清脆的鸟叫声让人心情舒畅。 | 外面的花上飞来了三只黑色的小鸟。 |
| 821171 | HSK 2 | `鸟` | `example_pinyin` | Qīngchén shùlín lǐ qīngcuì de niǎojiàoshēng ràng rén xīnqíng shūchàng. | Wàimiàn de huā shàng fēilái le sān zhī hēisè de xiǎo niǎo. |
| 821171 | HSK 2 | `鸟` | `example_vi` | Tiếng chim hót trong trẻo trong rừng vào sáng sớm khiến lòng người thư thái. | Trên khóm hoa bên ngoài vừa có ba chú chim nhỏ màu đen bay tới. |
| 821172 | HSK 2 | `女孩儿` | `example_zh` | 小女孩儿手里的气球飞得真高。 | 这个漂亮的小女孩儿今年五岁了，会写很多汉字。 |
| 821172 | HSK 2 | `女孩儿` | `example_pinyin` | Xiǎo nǚháir shǒu lǐ de qìqiú fēi de zhēn gāo. | Zhège piàoliang de xiǎo nǚháir jīnnián wǔ suì le, huì xiě hěn duō Hànzì. |
| 821172 | HSK 2 | `女孩儿` | `example_vi` | Quả bóng bay trên tay cô bé bay cao thật đấy. | Cô bé xinh xắn này năm nay năm tuổi rồi, đã biết viết rất nhiều chữ Hán. |
| 821173 | HSK 2 | `跑` | `example_zh` | 他每天早晨都要在操场上跑三千米。 | 每天早上六点半，爷爷都在外面跑半个小时。 |
| 821173 | HSK 2 | `跑` | `example_pinyin` | Tā měitiān zǎochén dōu yào zài cāochǎng shàng pǎo sān qiān mǐ. | Měitiān zǎoshang liù diǎn bàn, yéye dōu zài wàimiàn pǎo bàn gè xiǎoshí. |
| 821173 | HSK 2 | `跑` | `example_vi` | Sáng nào cậu ấy cũng chạy ba nghìn mét trên sân vận động. | Sáng nào lúc sáu giờ rưỡi, ông nội cũng chạy bộ nửa tiếng ở bên ngoài. |
| 821174 | HSK 2 | `起来` | `example_zh` | 听完这个好笑的故事，大家都哈哈笑了起来。 | 现在七点半了，弟弟快起来吃早饭吧！ |
| 821174 | HSK 2 | `起来` | `example_pinyin` | Tīngwán zhège hǎoxiào de gùshi, dàjiā dōu hāhā xiào le qǐlái. | Xiànzài qī diǎn bàn le, dìdi kuài qǐlái chī zǎofàn ba! |
| 821174 | HSK 2 | `起来` | `example_vi` | Nghe xong câu chuyện buồn cười này, mọi người đều bật cười ha hả. | Bây giờ bảy giờ rưỡi rồi, em trai mau dậy ăn sáng đi! |
| 821175 | HSK 2 | `球` | `example_zh` | 哥哥打完球出了一身汗，正喝水休息呢。 | 弟弟在学校门口踢球呢，玩得很高兴。 |
| 821175 | HSK 2 | `球` | `example_pinyin` | Gēge dǎwán qiú chū le yì shēn hàn, zhèng hēshuǐ xiūxi ne. | Dìdi zài xuéxiào ménkǒu tīqiú ne, wán de hěn gāoxìng. |
| 821175 | HSK 2 | `球` | `example_vi` | Anh trai chơi bóng xong ra mồ hôi đầm đìa, đang uống nước nghỉ ngơi. | Em trai đang đá bóng ở cổng trường kìa, chơi vui lắm. |
| 821176 | HSK 2 | `肉` | `example_zh` | 妈妈炖了一锅又软又香的红烧肉。 | 爸爸爱吃肉，哥哥爱吃鱼和菜。 |
| 821176 | HSK 2 | `肉` | `example_pinyin` | Māma dùn le yì guō yòu ruǎn yòu xiāng de hóngshāoròu. | Bàba ài chī ròu, gēge ài chī yú hé cài. |
| 821176 | HSK 2 | `肉` | `example_vi` | Mẹ kho một nồi thịt kho tàu vừa mềm vừa thơm. | Bố thích ăn thịt, còn anh trai thích ăn cá và rau. |
| 821177 | HSK 2 | `商场` | `example_zh` | 周末的商场里到处都是在逛街购物的年轻人。 | 星期天妈妈喜欢去那家大商场买新衣服。 |
| 821177 | HSK 2 | `商场` | `example_pinyin` | Zhōumò de shāngchǎng lǐ dàochù dōu shì zài guàngjiē gòuwù de niánqīng rén. | Xīngqītiān māma xǐhuan qù nà jiā dà shāngchǎng mǎi xīn yīfu. |
| 821177 | HSK 2 | `商场` | `example_vi` | Cuối tuần trong trung tâm thương mại đâu đâu cũng thấy bạn trẻ đi dạo mua sắm. | Chủ nhật mẹ thích tới trung tâm thương mại lớn kia mua quần áo mới. |
| 821178 | HSK 2 | `上来` | `example_zh` | 楼下刚送到几个快递，我先下楼拿上来。 | 你站在楼下面做什么？快上来喝茶吧！ |
| 821178 | HSK 2 | `上来` | `example_pinyin` | Lóuxià gāng sòngdào jǐ gè kuàidì, wǒ xiān xiàlóu ná shànglái. | Nǐ zhàn zài lóu xiàmiàn zuò shénme? Kuài shànglái hē chá ba! |
| 821178 | HSK 2 | `上来` | `example_vi` | Dưới sảnh vừa giao mấy kiện hàng, mình xuống lầu mang lên trước đây. | Bạn đứng dưới lầu làm gì thế? Mau lên uống trà đi! |
| 821179 | HSK 2 | `上面` | `example_zh` | 这张照片上面写着拍照的具体日期和地点。 | 小猫现在就在大桌子上面睡觉呢。 |
| 821179 | HSK 2 | `上面` | `example_pinyin` | Zhè zhāng zhàopiàn shàngmiàn xiězhe pāizhào de jùtǐ rìqī hé dìdiǎn. | Xiǎo māo xiànzài jiù zài dà zhuōzi shàngmiàn shuìjiào ne. |
| 821179 | HSK 2 | `上面` | `example_vi` | Mặt trên tấm ảnh này có ghi rõ ngày tháng và địa điểm chụp. | Chú mèo con giờ đang nằm ngủ ngay trên mặt bàn lớn kìa. |
| 821180 | HSK 2 | `上去` | `example_zh` | 山顶的风景一定很美，我们一起爬上去看看吧。 | 我在三楼上课，我现在就走上去。 |
| 821180 | HSK 2 | `上去` | `example_pinyin` | Shāndǐng de fēngjǐng yídìng hěn měi, wǒmen yìqǐ pá shàngqù kànkan ba. | Wǒ zài sān lóu shàngkè, wǒ xiànzài jiù zǒu shàngqù. |
| 821180 | HSK 2 | `上去` | `example_vi` | Phong cảnh trên đỉnh núi chắc chắn rất đẹp, tụi mình leo lên xem thử nhé. | Mình học ở tầng ba, bây giờ mình đi bộ lên luôn đây. |
| 821181 | HSK 2 | `上网` | `example_zh` | 现在手机上网查地图和新闻方便极了。 | 每天晚上姐姐在房间里上网学习汉语。 |
| 821181 | HSK 2 | `上网` | `example_pinyin` | Xiànzài shǒujī shàngwǎng chá dìtú hé xīnwén fāngbiàn jí le. | Měitiān wǎnshang jiějie zài fángjiān lǐ shàngwǎng xuéxí Hànyǔ. |
| 821181 | HSK 2 | `上网` | `example_vi` | Bây giờ dùng điện thoại lên mạng tra bản đồ và xem tin tức cực kỳ tiện lợi. | Mỗi tối chị gái đều lên mạng học tiếng Hán trong phòng. |
| 821182 | HSK 2 | `时` | `example_zh` | 读书时要专心思考，不要边看电视边读书。 | 读书时不要说话，不要看手机。 |
| 821182 | HSK 2 | `时` | `example_pinyin` | Dúshū shí yào zhuānxīn sīkǎo, búyào biān kàn diànshì biān dúshū. | Dúshū shí búyào shuōhuà, búyào kàn shǒujī. |
| 821182 | HSK 2 | `时` | `example_vi` | Khi đọc sách cần tập trung suy nghĩ, đừng vừa xem tivi vừa đọc. | Lúc đọc sách đừng nói chuyện, cũng đừng xem điện thoại. |
| 821183 | HSK 2 | `手` | `example_zh` | 饭前便后要用肥皂仔细洗手。 | 吃饭前请大家去洗手间洗手。 |
| 821183 | HSK 2 | `手` | `example_pinyin` | Fàn qián biànhòu yào yòng féizào zǐxì xǐshǒu. | Chīfàn qián qǐng dàjiā qù xǐshǒujiān xǐshǒu. |
| 821183 | HSK 2 | `手` | `example_vi` | Trước khi ăn và sau khi đi vệ sinh cần rửa tay kỹ bằng xà phòng. | Trước khi ăn cơm mời mọi người qua phòng vệ sinh rửa tay. |
| 821184 | HSK 2 | `书包` | `example_zh` | 我每天晚上睡觉前都会把书包整理好。 | 我的新书包是黑色的，很好看，也不贵。 |
| 821184 | HSK 2 | `书包` | `example_pinyin` | Wǒ měitiān wǎnshang shuìjiào qián dōu huì bǎ shūbāo zhěnglǐ hǎo. | Wǒ de xīn shūbāo shì hēisè de, hěn hǎokàn, yě bú guì. |
| 821184 | HSK 2 | `书包` | `example_vi` | Tối nào trước khi đi ngủ mình cũng soạn sẵn cặp sách gọn gàng. | Chiếc cặp sách mới của mình màu đen, trông rất đẹp mà lại không đắt. |
| 821185 | HSK 2 | `舒服` | `example_zh` | 换上宽松干净的棉质睡衣，感觉浑身都舒服多了。 | 今天天气不冷也不热，在外面走走非常舒服。 |
| 821185 | HSK 2 | `舒服` | `example_pinyin` | Huànshàng kuānsōng gānjìng de miánzhì shuìyī, gǎnjué húnshēn dōu shūfu duō le. | Jīntiān tiānqì bù lěng yě bú rè, zài wàimiàn zǒuzou fēicháng shūfu. |
| 821185 | HSK 2 | `舒服` | `example_vi` | Thay bộ đồ ngủ cotton rộng rãi sạch sẽ, cảm thấy cả người dễ chịu hẳn ra. | Thời tiết hôm nay không lạnh cũng chẳng nóng, đi dạo bên ngoài rất thoải mái. |
| 821186 | HSK 2 | `疼` | `example_zh` | 走了太多路，晚上回到房间觉得脚有点儿疼。 | 今天做饭时我的手有点儿疼，不能洗衣服了。 |
| 821186 | HSK 2 | `疼` | `example_pinyin` | Zǒu le tài duō lù, wǎnshang huídào fángjiān juéde jiǎo yǒudiǎnr téng. | Jīntiān zuò fàn shí wǒ de shǒu yǒudiǎnr téng, bù néng xǐ yīfu le. |
| 821186 | HSK 2 | `疼` | `example_vi` | Đi bộ nhiều quá, tối về tới phòng thấy chân hơi nhức. | Hôm nay lúc nấu cơm tay tôi hơi đau, không giặt quần áo được nữa rồi. |
| 821187 | HSK 2 | `条` | `example_zh` | 这条清澈的小河一直流向远方的大海。 | 小兰买了一条红色的裤子，非常漂亮。 |
| 821187 | HSK 2 | `条` | `example_pinyin` | Zhè tiáo qīngchè de xiǎohé yìzhí liúxiàng yuǎnfāng de dàhǎi. | Xiǎolán mǎi le yì tiáo hóngsè de kùzi, fēicháng piàoliang. |
| 821187 | HSK 2 | `条` | `example_vi` | Dòng suối trong xanh này chảy mãi ra biển lớn phía xa. | Tiểu Lan mới mua một chiếc quần màu đỏ, rất đẹp. |
| 821188 | HSK 2 | `头` | `example_zh` | 昨天没睡好，今天早上起来头一直有点儿晕。 | 昨天晚上没有睡好，今天上午头有点儿疼。 |
| 821188 | HSK 2 | `头` | `example_pinyin` | Zuótiān méi shuìhǎo, jīntiān zǎoshang qǐlái tóu yìzhí yǒudiǎnr yūn. | Zuótiān wǎnshang méiyǒu shuìhǎo, jīntiān shàngwǔ tóu yǒudiǎnr téng. |
| 821188 | HSK 2 | `头` | `example_vi` | Hôm qua ngủ không ngon giấc, sáng nay dậy đầu cứ hơi choáng. | Tối qua ngủ không ngon giấc, sáng nay đầu hơi đau một chút. |
| 821189 | HSK 2 | `外国` | `example_zh` | 越来越多外国学生来中国体验传统文化。 | 我们班有十个外国朋友，他们都很喜欢学习中文。 |
| 821189 | HSK 2 | `外国` | `example_pinyin` | Yuèláiyuè duō wàiguó xuéshēng lái Zhōngguó tǐyàn chuántǒng wénhuà. | Wǒmen bān yǒu shí gè wàiguó péngyou, tāmen dōu hěn xǐhuan xuéxí Zhōngwén. |
| 821189 | HSK 2 | `外国` | `example_vi` | Ngày càng nhiều sinh viên nước ngoài sang Trung Quốc trải nghiệm văn hóa truyền thống. | Lớp chúng tôi có mười người bạn nước ngoài, ai cũng rất thích học tiếng Trung. |
| 821190 | HSK 2 | `外面` | `example_zh` | 外面刮风又下雨，今天我们就别出去了。 | 今天外面有点儿冷，多穿一件衣服再出去吧。 |
| 821190 | HSK 2 | `外面` | `example_pinyin` | Wàimiàn guāfēng yòu xià yǔ, jīntiān wǒmen jiù bié chūqù le. | Jīntiān wàimiàn yǒudiǎnr lěng, duō chuān yí jiàn yīfu zài chūqù ba. |
| 821190 | HSK 2 | `外面` | `example_vi` | Bên ngoài vừa gió vừa mưa, hôm nay tụi mình đừng ra ngoài nữa. | Hôm nay bên ngoài hơi lạnh, mặc thêm một chiếc áo rồi hãy ra ngoài nhé. |
| 821191 | HSK 2 | `万` | `example_zh` | 这座城市常住人口已经超过了五百万。 | 那件非常漂亮的衣服要一万块，太贵了！ |
| 821191 | HSK 2 | `万` | `example_pinyin` | Zhè zuò chéngshì chángzhù rénkǒu yǐjīng chāoguò le wǔbǎi wàn. | Nà jiàn fēicháng piàoliang de yīfu yào yí wàn kuài, tài guì le! |
| 821191 | HSK 2 | `万` | `example_vi` | Dân số thường trú của thành phố này đã vượt hơn năm triệu người. | Chiếc áo rất đẹp kia giá tận một vạn tệ, đắt quá đi! |
| 821192 | HSK 2 | `网上` | `example_zh` | 这本书在网上买不仅有折扣，还送货上门。 | 他在网上买了一块手表和一件衣服。 |
| 821192 | HSK 2 | `网上` | `example_pinyin` | Zhè běn shū zài wǎngshang mǎi bùjǐn yǒu zhékòu, hái sònghuò shàngmén. | Tā zài wǎngshang mǎi le yí kuài shǒubiǎo hé yí jiàn yīfu. |
| 821192 | HSK 2 | `网上` | `example_vi` | Cuốn sách này mua trên mạng không chỉ được giảm giá mà còn giao tận nhà. | Anh ấy đã mua trên mạng một chiếc đồng hồ và một chiếc áo. |
| 821193 | HSK 2 | `忘` | `example_zh` | 今天出门太急，差点儿忘带手机和钥匙了。 | 今天出门太早，我忘拿手机和书包了。 |
| 821193 | HSK 2 | `忘` | `example_pinyin` | Jīntiān chūmén tài jí, chàdiǎnr wàng dài shǒujī hé yàoshi le. | Jīntiān chūmén tài zǎo, wǒ wàng ná shǒujī hé shūbāo le. |
| 821193 | HSK 2 | `忘` | `example_vi` | Hôm nay ra ngoài vội quá, suýt nữa quên mang điện thoại và chìa khóa. | Hôm nay ra khỏi nhà sớm quá, mình quên mang điện thoại và cặp sách rồi. |
| 821194 | HSK 2 | `为什么` | `example_zh` | 你为什么没有提前把机票买好呢？ | 今天天气很好，为什么不去外面打篮球呢？ |
| 821194 | HSK 2 | `为什么` | `example_pinyin` | Nǐ wèi shénme méiyǒu tíqián bǎ jīpiào mǎihǎo ne? | Jīntiān tiānqì hěn hǎo, wèi shénme bú qù wàimiàn dǎ lánqiú ne? |
| 821194 | HSK 2 | `为什么` | `example_vi` | Tại sao bạn không đặt mua vé máy bay trước vậy? | Hôm nay thời tiết đẹp thế này, tại sao không ra ngoài chơi bóng rổ nhỉ? |
| 821195 | HSK 2 | `位` | `example_zh` | 请问那位戴眼镜的女士是我们新来的主管吗？ | 请问，那位先生姓什么，叫什么名字？ |
| 821195 | HSK 2 | `位` | `example_pinyin` | Qǐngwèn nà wèi dài yǎnjìng de nǚshì shì wǒmen xīn lái de zhǔguǎn ma? | Qǐngwèn, nà wèi xiānsheng xìng shénme, jiào shénme míngzi? |
| 821195 | HSK 2 | `位` | `example_vi` | Cho hỏi quý cô đeo kính kia có phải quản lý mới của chúng tôi không ạ? | Xin hỏi, vị tiên sinh kia họ gì và tên là gì ạ? |
| 821196 | HSK 2 | `洗手间` | `example_zh` | 请问餐厅的洗手间往哪边走？ | 不好意思，请问这楼里的洗手间在哪里？ |
| 821196 | HSK 2 | `洗手间` | `example_pinyin` | Qǐngwèn cāntīng de xǐshǒujiān wǎng nǎbiān zǒu? | Bù hǎoyìsi, qǐngwèn zhè lóu lǐ de xǐshǒujiān zài nǎlǐ? |
| 821196 | HSK 2 | `洗手间` | `example_vi` | Xin hỏi nhà vệ sinh của nhà hàng đi lối nào ạ? | Ngại quá, xin hỏi nhà vệ sinh trong tòa nhà này ở đâu ạ? |
| 821197 | HSK 2 | `下来` | `example_zh` | 听课的时候最好把重点内容记录下来。 | 哥哥在楼上呢，你等一下，他快要下来了。 |
| 821197 | HSK 2 | `下来` | `example_pinyin` | Tīngkè de shíhou zuìhǎo bǎ zhòngdiǎn nèiróng jìlù xiàlái. | Gēge zài lóu shàng ne, nǐ děng yíxià, tā kuàiyào xiàlái le. |
| 821197 | HSK 2 | `下来` | `example_vi` | Lúc nghe giảng tốt nhất nên ghi chép lại các nội dung trọng tâm. | Anh trai đang ở trên lầu đấy, bạn đợi một lát, anh ấy sắp xuống rồi. |
| 821198 | HSK 2 | `下面` | `example_zh` | 请大家认真读一下黑板下面的几道例题。 | 椅子下面有一只小猫，正在睡觉呢。 |
| 821198 | HSK 2 | `下面` | `example_pinyin` | Qǐng dàjiā rènzhēn dú yíxià hēibǎn xiàmiàn de jǐ dào lìtí. | Yǐzi xiàmiàn yǒu yì zhī xiǎo māo, zhèngzài shuìjiào ne. |
| 821198 | HSK 2 | `下面` | `example_vi` | Mời mọi người đọc kỹ mấy câu ví dụ ở phía dưới bảng đen. | Dưới ghế có một chú mèo con đang nằm ngủ kìa. |
| 821199 | HSK 2 | `下去` | `example_zh` | 只要坚持学下去，你的汉语水平一定会提高。 | 朋友在楼下面等你呢，你快一点儿下去吧！ |
| 821199 | HSK 2 | `下去` | `example_pinyin` | Zhǐyào jiānchí xué xiàqù, nǐ de Hànyǔ shuǐpíng yídìng huì tígāo. | Péngyou zài lóu xiàmiàn děng nǐ ne, nǐ kuài yìdiǎnr xiàqù ba! |
| 821199 | HSK 2 | `下去` | `example_vi` | Chỉ cần kiên trì học tiếp, trình độ tiếng Trung của bạn chắc chắn sẽ nâng cao. | Bạn đang đợi bạn dưới lầu kìa, bạn mau xuống nhanh một chút đi! |
| 821200 | HSK 2 | `小孩儿` | `example_zh` | 这个游乐场周末有很多家长带着小孩儿来玩。 | 医院前面有三个小孩儿在玩呢。 |
| 821200 | HSK 2 | `小孩儿` | `example_pinyin` | Zhège yóulèchǎng zhōumò yǒu hěn duō jiāzhǎng dàizhe xiǎoháir lái wán. | Yīyuàn qiánmiàn yǒu sān gè xiǎoháir zài wán ne. |
| 821200 | HSK 2 | `小孩儿` | `example_vi` | Cuối tuần khu vui chơi này có rất nhiều phụ huynh đưa trẻ nhỏ tới chơi. | Phía trước bệnh viện có ba em nhỏ đang chơi đùa kìa. |
| 821201 | HSK 2 | `小时候` | `example_zh` | 小时候我常常坐在院子里听奶奶讲故事。 | 我小时候住在上海，那个时候就喜欢游泳。 |
| 821201 | HSK 2 | `小时候` | `example_pinyin` | Xiǎoshíhou wǒ chángcháng zuò zài yuànzi lǐ tīng nǎinai jiǎng gùshi. | Wǒ xiǎoshíhou zhù zài Shànghǎi, nàge shíhou jiù xǐhuan yóuyǒng. |
| 821201 | HSK 2 | `小时候` | `example_vi` | Hồi nhỏ tôi thường ngồi ngoài sân nghe bà nội kể chuyện. | Hồi nhỏ tôi sống ở Thượng Hải, từ lúc ấy đã thích đi bơi rồi. |
| 821202 | HSK 2 | `姓名` | `example_zh` | 请在这张报名表的第一行写上您的姓名。 | 请在本子上面写好你的姓名和电话。 |
| 821202 | HSK 2 | `姓名` | `example_pinyin` | Qǐng zài zhè zhāng bàomíngbiǎo de dì yī háng xiěshàng nín de xìngmíng. | Qǐng zài běnzi shàngmiàn xiěhǎo nǐ de xìngmíng hé diànhuà. |
| 821202 | HSK 2 | `姓名` | `example_vi` | Vui lòng điền họ tên đầy đủ của ngài vào dòng đầu tiên của phiếu đăng ký này. | Hãy viết rõ họ tên và số điện thoại của bạn lên mặt trên quyển sổ nhé. |
| 821203 | HSK 2 | `药店` | `example_zh` | 街道转角就有一家正规的药店。 | 从医院门口往右走，旁边就是一家大药店。 |
| 821203 | HSK 2 | `药店` | `example_pinyin` | Jiēdào zhuǎnjiǎo jiù yǒu yì jiā zhèngguī de yàodiàn. | Cóng yīyuàn ménkǒu wǎng yòu zǒu, pángbiān jiùshì yì jiā dà yàodiàn. |
| 821203 | HSK 2 | `药店` | `example_vi` | Ngay góc phố có một nhà thuốc đạt chuẩn. | Từ cổng bệnh viện đi về bên phải, ngay bên cạnh là một hiệu thuốc lớn. |
| 821204 | HSK 2 | `爷爷` | `example_zh` | 爷爷退休以后每天早上都去公园打太极拳。 | 爷爷今年七十岁了，身体很好，每天去跑步。 |
| 821204 | HSK 2 | `爷爷` | `example_pinyin` | Yéye tuìxiū yǐhòu měitiān zǎoshang dōu qù gōngyuán dǎ tàijíquán. | Yéye jīnnián qīshí suì le, shēntǐ hěn hǎo, měitiān qù pǎobù. |
| 821204 | HSK 2 | `爷爷` | `example_vi` | Sau khi nghỉ hưu, sáng nào ông nội cũng ra công viên tập Thái cực quyền. | Ông nội năm nay bảy mươi tuổi rồi, sức khỏe rất tốt, ngày nào cũng đi chạy bộ. |
| 821205 | HSK 2 | `一会儿` | `example_zh` | 请你先坐一会儿，经理马上出来见你。 | 王老师正在楼上上课，请坐一会儿再找他吧。 |
| 821205 | HSK 2 | `一会儿` | `example_pinyin` | Qǐng nǐ xiān zuò yíhuìr, jīnglǐ mǎshàng chūlái jiàn nǐ. | Wáng lǎoshī zhèngzài lóu shàng shàngkè, qǐng zuò yíhuìr zài zhǎo tā ba. |
| 821205 | HSK 2 | `一会儿` | `example_vi` | Mời anh ngồi đợi một lát, giám đốc sẽ ra gặp anh ngay. | Thầy Vương đang dạy trên lầu, mời ngồi đợi một lát rồi hãy tìm thầy nhé. |
| 821206 | HSK 2 | `游` | `example_zh` | 池塘里几条红色的小金鱼游来游去。 | 水里面有三条红色的小鱼在游呢！ |
| 821206 | HSK 2 | `游` | `example_pinyin` | Chítáng lǐ jǐ tiáo hóngsè de xiǎo jīnyú yóulái-yóuqù. | Shuǐ lǐmiàn yǒu sān tiáo hóngsè de xiǎo yú zài yóu ne! |
| 821206 | HSK 2 | `游` | `example_vi` | Mấy chú cá vàng nhỏ màu đỏ đang bơi qua bơi lại trong ao. | Trong nước có ba chú cá nhỏ màu đỏ đang bơi kìa! |
| 821207 | HSK 2 | `有时` | `example_zh` | 周末我有时在家看看书，有时约朋友打球。 | 星期天我有时在家看电视，有时去书店看书。 |
| 821207 | HSK 2 | `有时` | `example_pinyin` | Zhōumò wǒ yǒushí zài jiā kànkan shū, yǒushí yuē péngyou dǎqiú. | Xīngqītiān wǒ yǒushí zài jiā kàn diànshì, yǒushí qù shūdiàn kànshū. |
| 821207 | HSK 2 | `有时` | `example_vi` | Cuối tuần tôi có lúc ở nhà đọc sách, có lúc rủ bạn đi chơi bóng. | Chủ nhật tôi có lúc ở nhà xem tivi, có lúc ra hiệu sách đọc sách. |
| 821208 | HSK 2 | `有意思` | `example_zh` | 老师用生活例子讲语法，课堂变得非常有意思。 | 这本汉语书非常有意思，我已经看了两天了。 |
| 821208 | HSK 2 | `有意思` | `example_pinyin` | Lǎoshī yòng shēnghuó lìzi jiǎng yǔfǎ, kètáng biànde fēicháng yǒu yìsi. | Zhè běn Hànyǔ shū fēicháng yǒu yìsi, wǒ yǐjīng kàn le liǎng tiān le. |
| 821208 | HSK 2 | `有意思` | `example_vi` | Cô giáo lấy ví dụ đời sống giảng ngữ pháp nên lớp học trở nên rất thú vị. | Quyển sách tiếng Hán này rất thú vị, tôi đã đọc được hai ngày rồi. |
| 821209 | HSK 2 | `右` | `example_zh` | 在中国开车靠右行驶，过马路要注意两边来车。 | 请往右走，车站就在前面。 |
| 821209 | HSK 2 | `右` | `example_pinyin` | Zài Zhōngguó kāichē kào yòu xíngshǐ, guò mǎlù yào zhùyì liǎng biān láichē. | Qǐng wǎng yòu zǒu, chēzhàn jiù zài qiánmiàn. |
| 821209 | HSK 2 | `右` | `example_vi` | Ở Trung Quốc xe chạy bên phải đường, sang đường cần chú ý xe hai chiều. | Xin mời đi về bên phải, bến xe ngay ở phía trước. |
| 821210 | HSK 2 | `这么` | `example_zh` | 外面的风怎么这么大，快把窗户关上吧。 | 今天外面的雨怎么这么大，我们坐出租车回去吧。 |
| 821210 | HSK 2 | `这么` | `example_pinyin` | Wàimiàn de fēng zěnme zhème dà, kuài bǎ chuānghu guānshàng ba. | Jīntiān wàimiàn de yǔ zěnme zhème dà, wǒmen zuò chūzūchē huíqù ba. |
| 821210 | HSK 2 | `这么` | `example_vi` | Sao ngoài kia gió to thế này, mau đóng cửa sổ lại đi. | Sao hôm nay ngoài trời mưa to thế này, chúng mình bắt taxi về đi. |
| 821211 | HSK 2 | `这样` | `example_zh` | 这道菜如果像你这样少放一点儿盐会更健康。 | 这样写汉字真好看，我也想学一学。 |
| 821211 | HSK 2 | `这样` | `example_pinyin` | Zhè dào cài rúguǒ xiàng nǐ zhèyàng shǎo fàng yìdiǎnr yán huì gèng jiànkāng. | Zhèyàng xiě Hànzì zhēn hǎokàn, wǒ yě xiǎng xué yi xué. |
| 821211 | HSK 2 | `这样` | `example_vi` | Món này nếu cho ít muối đi như bạn làm thế này sẽ lành mạnh hơn đấy. | Viết chữ Hán như thế này đẹp thật đấy, mình cũng muốn học thử. |
| 821212 | HSK 2 | `正` | `example_zh` | 我正想给你发短信呢，你的电话就打来了。 | 你来得真早，妈妈正要做早饭呢。 |
| 821212 | HSK 2 | `正` | `example_pinyin` | Wǒ zhèng xiǎng gěi nǐ fā duǎnxìn ne, nǐ de diànhuà jiù dǎlái le. | Nǐ lái de zhēn zǎo, māma zhèng yào zuò zǎofàn ne. |
| 821212 | HSK 2 | `正` | `example_vi` | Mình đang định nhắn tin cho bạn thì cuộc gọi của bạn tới đúng lúc luôn. | Bạn đến sớm thật đấy, mẹ đang chuẩn bị nấu bữa sáng đây. |
| 821213 | HSK 2 | `周` | `example_zh` | 我们每周二和周四晚上都有一节书法课。 | 下周三上午九点，我们有汉语考试。 |
| 821213 | HSK 2 | `周` | `example_pinyin` | Wǒmen měi zhōu'èr hé zhōusì wǎnshang dōu yǒu yì jié shūfǎ kè. | Xià zhōusān shàngwǔ jiǔ diǎn, wǒmen yǒu Hànyǔ kǎoshì. |
| 821213 | HSK 2 | `周` | `example_vi` | Mỗi tối thứ Ba và thứ Năm hằng tuần chúng tôi đều có một buổi học thư pháp. | Chín giờ sáng thứ Tư tuần tới chúng tôi có kỳ thi tiếng Hán. |
| 821214 | HSK 2 | `自己` | `example_zh` | 我自己的事情应该自己处理，不想太麻烦别人。 | 我的事情我自己做，我能做好！ |
| 821214 | HSK 2 | `自己` | `example_pinyin` | Wǒ zìjǐ de shìqing yīnggāi zìjǐ chǔlǐ, bù xiǎng tài máfan biérén. | Wǒ de shìqing wǒ zìjǐ zuò, wǒ néng zuòhǎo! |
| 821214 | HSK 2 | `自己` | `example_vi` | Việc của bản thân thì nên tự mình giải quyết, không muốn phiền người khác quá nhiều. | Việc của tôi thì tự tôi làm, tôi làm tốt được mà! |
| 821215 | HSK 2 | `走路` | `example_zh` | 饭后走路去公园散步二十分钟有益健康。 | 我的学校离我家不远，每天走路十五分钟就到了。 |
| 821215 | HSK 2 | `走路` | `example_pinyin` | Fàn hòu zǒulù qù gōngyuán sànbù èrshí fēnzhōng yǒuyì jiànkāng. | Wǒ de xuéxiào lí wǒ jiā bù yuǎn, měitiān zǒulù shíwǔ fēnzhōng jiù dào le. |
| 821215 | HSK 2 | `走路` | `example_vi` | Sau bữa ăn đi bộ ra công viên dạo hai mươi phút rất tốt cho sức khỏe. | Trường học cách nhà tôi không xa, mỗi ngày đi bộ mười lăm phút là tới. |
| 821216 | HSK 2 | `足球` | `example_zh` | 足球是全世界最受欢迎的体育项目之一。 | 弟弟和同学们下午都在学校踢足球。 |
| 821216 | HSK 2 | `足球` | `example_pinyin` | Zúqiú shì quán shìjiè zuì shòu huānyíng de tǐyù xiàngmù zhī yī. | Dìdi hé tóngxuémen xiàwǔ dōu zài xuéxiào tī zúqiú. |
| 821216 | HSK 2 | `足球` | `example_vi` | Bóng đá là một trong những môn thể thao được yêu thích nhất trên toàn thế giới. | Buổi chiều em trai và các bạn học đều đá bóng ở trường. |
| 821217 | HSK 2 | `左` | `example_zh` | 往前走两百米再往左拐就能看到医院大门。 | 你从药店门口往左走，前面就是地铁站了。 |
| 821217 | HSK 2 | `左` | `example_pinyin` | Wǎng qián zǒu liǎng bǎi mǐ zài wǎng zuǒ guǎi jiù néng kàndào yīyuàn dàmén. | Nǐ cóng yàodiàn ménkǒu wǎng zuǒ zǒu, qiánmiàn jiùshì dìtiězhàn le. |
| 821217 | HSK 2 | `左` | `example_vi` | Đi thẳng hai trăm mét rồi rẽ sang trái sẽ thấy cổng bệnh viện. | Bạn từ cổng hiệu thuốc đi về bên trái, phía trước chính là ga tàu điện ngầm. |
| 821218 | HSK 3 | `阿姨` | `example_zh` | 隔壁王阿姨退休后经常帮大家看管院子。 | 星期天我常去邻居王阿姨家做客，喝她准备的绿茶。 |
| 821218 | HSK 3 | `阿姨` | `example_pinyin` | Gébì Wáng āyí tuìxiū hòu jīngcháng bāng dàjiā kānguǎn yuànzi. | Xīngqītiān wǒ cháng qù línjū Wáng āyí jiā zuòkè, hē tā zhǔnbèi de lǜchá. |
| 821218 | HSK 3 | `阿姨` | `example_vi` | Cô Vương nhà bên sau khi nghỉ hưu hay giúp mọi người trông coi sân chung. | Chủ nhật tôi hay sang nhà cô Vương hàng xóm chơi, uống trà xanh cô ấy pha sẵn. |
| 821219 | HSK 3 | `矮` | `example_zh` | 这棵橘子树虽然比较矮，但每年都结很多果子。 | 弟弟去年比我矮，今年已经和我一样高了。 |
| 821219 | HSK 3 | `矮` | `example_pinyin` | Zhè kē júzishù suīrán bǐjiào ǎi, dàn měinián dōu jiē hěn duō guǒzi. | Dìdi qùnián bǐ wǒ ǎi, jīnnián yǐjīng hé wǒ yíyàng gāo le. |
| 821219 | HSK 3 | `矮` | `example_vi` | Cây quýt này tuy khá thấp nhưng năm nào cũng sai trĩu quả. | Năm ngoái em trai thấp hơn tôi, năm nay đã cao bằng tôi rồi. |
| 821220 | HSK 3 | `爱人` | `example_zh` | 他和爱人周末经常一起去早市买新鲜蔬菜。 | 她和她的爱人周末常一起去超市买新鲜水果。 |
| 821220 | HSK 3 | `爱人` | `example_pinyin` | Tā hé àiren zhōumò jīngcháng yìqǐ qù zǎoshì mǎi xīnxiān shūcài. | Tā hé tā de àiren zhōumò cháng yìqǐ qù chāoshì mǎi xīnxiān shuǐguǒ. |
| 821220 | HSK 3 | `爱人` | `example_vi` | Anh ấy và bạn đời cuối tuần thường cùng đi chợ sáng mua rau tươi. | Cô ấy và bạn đời cuối tuần hay cùng nhau đi siêu thị mua trái cây tươi. |
| 821221 | HSK 3 | `班级` | `example_zh` | 我们班级这学期被评为了校园优秀集体。 | 我们班级一共有二十八名来自不同国家的学生。 |
| 821221 | HSK 3 | `班级` | `example_pinyin` | Wǒmen bānjí zhè xuéqī bèi píngwéi le xiàoyuán yōuxiù jítǐ. | Wǒmen bānjí yígòng yǒu èrshíbā míng láizì bùtóng guójiā de xuéshēng. |
| 821221 | HSK 3 | `班级` | `example_vi` | Lớp chúng tôi học kỳ này được bình chọn là tập thể xuất sắc toàn trường. | Lớp chúng tôi có tổng cộng hai mươi tám học sinh đến từ các quốc gia khác nhau. |
| 821223 | HSK 3 | `办` | `example_zh` | 办护照需要先在网上预约时间，再带证件去现场办理。 | 下个月要去日本旅游了，我明天要去办护照。 |
| 821223 | HSK 3 | `办` | `example_pinyin` | Bàn hùzhào xūyào xiān zài wǎngshang yùyuē shíjiān, zài dài zhèngjiàn qù xiànchǎng bànlǐ. | Xià gè yuè yào qù Rìběn lǚyóu le, wǒ míngtiān yào qù bàn hùzhào. |
| 821223 | HSK 3 | `办` | `example_vi` | Làm hộ chiếu cần đặt lịch trực tuyến trước rồi mang giấy tờ tới làm trực tiếp. | Tháng sau sắp đi du lịch Nhật Bản rồi, ngày mai tôi phải đi làm hộ chiếu. |
| 821224 | HSK 3 | `半天` | `example_zh` | 我在书架上翻找了半天，才发现词典被弟弟拿走了。 | 我在房子里找了半天，才看见笔记本在沙发下面。 |
| 821224 | HSK 3 | `半天` | `example_pinyin` | Wǒ zài shūjià shàng fānzhǎo le bàntiān, cái fāxiàn cídiǎn bèi dìdi názǒu le. | Wǒ zài fángzi lǐ zhǎo le bàntiān, cái kànjiàn bǐjìběn zài shāfā xiàmiàn. |
| 821224 | HSK 3 | `半天` | `example_vi` | Mình lục tìm trên giá sách cả buổi mới phát hiện cuốn từ điển bị em trai lấy mất. | Mình tìm trong nhà cả buổi mới thấy quyển sổ nằm ở dưới ghế sô-pha. |
| 821225 | HSK 3 | `饱` | `example_zh` | 这碗面分量真足，我刚吃了一半就已经很饱了。 | 妈妈做的牛肉面非常好吃，我吃了一大碗就饱了。 |
| 821225 | HSK 3 | `饱` | `example_pinyin` | Zhè wǎn miàn fènliàng zhēn zú, wǒ gāng chī le yíbàn jiù yǐjīng hěn bǎo le. | Māma zuò de niúròumiàn fēicháng hǎochī, wǒ chī le yì dà wǎn jiù bǎo le. |
| 821225 | HSK 3 | `饱` | `example_vi` | Bát mì này đầy đặn thật đấy, mình mới ăn một nửa đã no căng rồi. | Mì bò mẹ nấu rất ngon, mình ăn một bát to là no căng rồi. |
| 821226 | HSK 3 | `北` | `example_zh` | 出了地铁站往北走五百米就是音乐厅。 | 从地铁站往北走五分钟，你就能看见图书馆的大门。 |
| 821226 | HSK 3 | `北` | `example_pinyin` | Chū le dìtiězhàn wǎng běi zǒu wǔbǎi mǐ jiùshì yīnyuètīng. | Cóng dìtiězhàn wǎng běi zǒu wǔ fēnzhōng, nǐ jiù néng kànjiàn túshūguǎn de dàmén. |
| 821226 | HSK 3 | `北` | `example_vi` | Ra khỏi ga tàu điện ngầm đi về phía bắc năm trăm mét là tới nhà hát lớn. | Từ ga tàu điện ngầm đi về phía bắc năm phút là bạn sẽ thấy cổng lớn thư viện. |
| 821227 | HSK 3 | `北方` | `example_zh` | 北方人习惯以面食为主，尤其爱吃饺子和馒头。 | 中国北方的人很爱吃饺子和面条儿。 |
| 821227 | HSK 3 | `北方` | `example_pinyin` | Běifāngrén xíguàn yǐ miànshí wéizhǔ, yóuqí ài chī jiǎozi hé mántou. | Zhōngguó běifāng de rén hěn ài chī jiǎozi hé miàntiáor. |
| 821227 | HSK 3 | `北方` | `example_vi` | Người miền Bắc quen ăn đồ bột mì làm món chính, đặc biệt thích sủi cảo và bánh màn thầu. | Người miền Bắc Trung Quốc rất thích ăn sủi cảo và mì sợi. |
| 821228 | HSK 3 | `比较` | `example_zh` | 秋天的天气比较干燥，平时记得多喝温水和吃水果。 | 我觉得今天的汉语考试比较简单，不怎么难。 |
| 821228 | HSK 3 | `比较` | `example_pinyin` | Qiūtiān de tiānqì bǐjiào gānzào, píngshí jìde duō hē wēnshuǐ hé chī shuǐguǒ. | Wǒ juéde jīntiān de Hànyǔ kǎoshì bǐjiào jiǎndān, bù zěnme nán. |
| 821228 | HSK 3 | `比较` | `example_vi` | Thời tiết mùa thu khá hanh khô, ngày thường nhớ uống nhiều nước ấm và ăn hoa quả. | Mình thấy bài thi tiếng Hán hôm nay khá đơn giản, không khó mấy. |
| 821229 | HSK 3 | `比如` | `example_zh` | 中国有很多有名的传统美食，比如饺子、火锅和北京烤鸭。 | 中国有很多好看的城市，比如北京、上海和广州。 |
| 821229 | HSK 3 | `比如` | `example_pinyin` | Zhōngguó yǒu hěn duō yǒumíng de chuántǒng měishí, bǐrú jiǎozi, huǒguō hé Běijīng kǎoyā. | Zhōngguó yǒu hěn duō hǎokàn de chéngshì, bǐrú Běijīng, Shànghǎi hé Guǎngzhōu. |
| 821229 | HSK 3 | `比如` | `example_vi` | Trung Quốc có nhiều món ăn truyền thống nổi tiếng, ví dụ như sủi cảo, lẩu và vịt quay Bắc Kinh. | Trung Quốc có rất nhiều thành phố đẹp, ví dụ như Bắc Kinh, Thượng Hải và Quảng Châu. |
| 821230 | HSK 3 | `比赛` | `example_zh` | 这场篮球比赛双方打得十分激烈，观众们看得非常紧张。 | 今天下午学校里有一个篮球比赛，大家一块儿去看吧！ |
| 821230 | HSK 3 | `比赛` | `example_pinyin` | Zhè chǎng lánqiú bǐsài shuāngfāng dǎ de shífēn jīliè, guānzhòngmen kàn de fēicháng jǐnzhāng. | Jīntiān xiàwǔ xuéxiào lǐ yǒu yí gè lánqiú bǐsài, dàjiā yíkuàir qù kàn ba! |
| 821230 | HSK 3 | `比赛` | `example_vi` | Trận đấu bóng rổ này hai đội chơi vô cùng quyết liệt, khán giả theo dõi rất hồi hộp. | Chiều nay ở trường có một trận đấu bóng rổ, mọi người cùng nhau đi xem nhé! |
| 821231 | HSK 3 | `笔记` | `example_zh` | 她借了同桌的课堂笔记把昨天漏听的内容补全了。 | 上课时我认真记笔记，下课后马上再看一遍。 |
| 821231 | HSK 3 | `笔记` | `example_pinyin` | Tā jiè le tóngzhuō de kètáng bǐjì bǎ zuótiān lòutīng de nèiróng bǔquán le. | Shàngkè shí wǒ rènzhēn jì bǐjì, xiàkè hòu mǎshàng zài kàn yí biàn. |
| 821231 | HSK 3 | `笔记` | `example_vi` | Cô ấy mượn vở ghi của bạn cùng bàn để chép bổ sung phần hôm qua nghe sót. | Trong giờ học tôi ghi chép cẩn thận, tan học xong xem lại ngay một lượt. |
| 821232 | HSK 3 | `笔记本` | `example_zh` | 他买了一个封皮很厚的笔记本专门整理汉字。 | 姐姐买了一个蓝颜色的笔记本，每天在上面写汉语句子。 |
| 821232 | HSK 3 | `笔记本` | `example_pinyin` | Tā mǎi le yí gè fēngpí hěn hòu de bǐjìběn zhuānmén zhěnglǐ Hànzì. | Jiějie mǎi le yí gè lán yánsè de bǐjìběn, měitiān zài shàngmiàn xiě Hànyǔ jùzi. |
| 821232 | HSK 3 | `笔记本` | `example_vi` | Cậu ấy mua một cuốn sổ bìa dày chuyên để hệ thống chữ Hán. | Chị gái mua một cuốn sổ tay màu xanh dương, ngày nào cũng viết câu tiếng Hán lên đó. |
| 821233 | HSK 3 | `变` | `example_zh` | 春末夏初的天气变得特别快，上午晴朗下午可能就起风。 | 秋天的天气变得很快，上午有点儿热，晚上就凉快了。 |
| 821233 | HSK 3 | `变` | `example_pinyin` | Chūnmò-xiàchū de tiānqì biànde tèbié kuài, shàngwǔ qínglǎng xiàwǔ kěnéng jiù qǐfēng. | Qiūtiān de tiānqì biànde hěn kuài, shàngwǔ yǒudiǎnr rè, wǎnshang jiù liángkuai le. |
| 821233 | HSK 3 | `变` | `example_vi` | Thời tiết cuối xuân đầu hè thay đổi rất nhanh, sáng nắng ráo chiều có khi đã nổi gió. | Thời tiết mùa thu thay đổi rất nhanh, buổi sáng hơi nóng, tối đến đã mát mẻ rồi. |
| 821234 | HSK 3 | `变成` | `example_zh` | 以前那片荒地现在已经变成了一座漂亮的市民公园。 | 几年不见，那个小城市现在变成一个很大的城市了。 |
| 821234 | HSK 3 | `变成` | `example_pinyin` | Yǐqián nà piàn huāngdì xiànzài yǐjīng biànchéng le yí zuò piàoliang de shìmín gōngyuán. | Jǐ nián bú jiàn, nàge xiǎo chéngshì xiànzài biànchéng yí gè hěn dà de chéngshì le. |
| 821234 | HSK 3 | `变成` | `example_vi` | Bãi đất trống trước kia nay đã trở thành một công viên người dân thật đẹp. | Mấy năm không gặp, thành phố nhỏ kia giờ đã trở thành một thành phố rất lớn rồi. |
| 821235 | HSK 3 | `遍` | `example_zh` | 这篇简短的课文我已经从头到尾认真朗读了三遍。 | 这段新课文我已经认真读了三遍，差不多都能听懂了。 |
| 821235 | HSK 3 | `遍` | `example_pinyin` | Zhè piān jiǎnduǎn de kèwén wǒ yǐjīng cóngtóu-dàowěi rènzhēn lǎngdú le sān biàn. | Zhè duàn xīn kèwén wǒ yǐjīng rènzhēn dú le sān biàn, chàbuduō dōu néng tīngdǒng le. |
| 821235 | HSK 3 | `遍` | `example_vi` | Bài khóa ngắn này tôi đã đọc to nghiêm túc từ đầu đến cuối ba lượt rồi. | Đoạn bài khóa mới này mình đã đọc kỹ ba lượt rồi, gần như nghe hiểu hết rồi. |
| 821236 | HSK 3 | `表演` | `example_zh` | 这次新年联欢会上，留学生班表演了一个中文短剧。 | 新年的晚会上，同学们准备表演唱歌和跳舞节目。 |
| 821236 | HSK 3 | `表演` | `example_pinyin` | Zhè cì xīnnián liánhuānhuì shàng, liúxuéshēng bān biǎoyǎn le yí gè Zhōngwén duǎnjù. | Xīnnián de wǎnhuì shàng, tóngxuémen zhǔnbèi biǎoyǎn chànggē hé tiàowǔ jiémù. |
| 821236 | HSK 3 | `表演` | `example_vi` | Trong buổi liên hoan năm mới này, lớp lưu học sinh diễn một tiểu phẩm tiếng Trung. | Trong đêm dạ hội năm mới, các bạn học chuẩn bị biểu diễn tiết mục hát và nhảy múa. |
| 821237 | HSK 3 | `别的` | `example_zh` | 今天作业已经全部写完了，你还有别的事需要帮忙吗？ | 作业我都做完了，你还有别的事情需要帮忙吗？ |
| 821237 | HSK 3 | `别的` | `example_pinyin` | Jīntiān zuòyè yǐjīng quánbù xiěwán le, nǐ hái yǒu biéde shì xūyào bāngmáng ma? | Zuòyè wǒ dōu zuòwán le, nǐ hái yǒu biéde shìqing xūyào bāngmáng ma? |
| 821237 | HSK 3 | `别的` | `example_vi` | Bài tập hôm nay đã làm xong hết rồi, bạn còn việc gì khác cần giúp không? | Bài tập mình đều làm xong cả rồi, bạn còn việc gì khác cần giúp không? |
| 821238 | HSK 3 | `别人` | `example_zh` | 发表意见前要多站在别人的角度想一想。 | 坐公交车时，我们要多帮助别人，让别人先坐。 |
| 821238 | HSK 3 | `别人` | `example_pinyin` | Fābiǎo yìjian qián yào duō zhàn zài biérén de jiǎodù xiǎng yi xiǎng. | Zuò gōngjiāochē shí, wǒmen yào duō bāngzhù biérén, ràng biérén xiān zuò. |
| 821238 | HSK 3 | `别人` | `example_vi` | Trước khi phát biểu ý kiến cần đặt mình vào góc nhìn của người khác để nghĩ. | Khi đi xe buýt, chúng ta nên giúp đỡ người khác, nhường người khác ngồi trước. |
| 821239 | HSK 3 | `冰` | `example_zh` | 刚运动完全身发热，尽量不要一下子喝太多加冰的水。 | 今天太热了，我想喝一点儿加冰的绿茶或饮料。 |
| 821239 | HSK 3 | `冰` | `example_pinyin` | Gāng yùndòngwán quánshēn fārè, jìnliàng búyào yíxiàzi hē tài duō jiā bīng de shuǐ. | Jīntiān tài rè le, wǒ xiǎng hē yìdiǎnr jiā bīng de lǜchá huò yǐnliào. |
| 821239 | HSK 3 | `冰` | `example_vi` | Vừa vận động xong người đang nóng, cố gắng đừng uống liền một lúc quá nhiều nước đá. | Hôm nay nóng quá, mình muốn uống một chút trà xanh thêm đá hoặc nước giải khát. |
| 821240 | HSK 3 | `冰激凌` | `example_zh` | 夏天傍晚和朋友散步时吃一个水果冰激凌真惬意。 | 夏天外面太热了，妹妹最喜欢吃水果冰激凌。 |
| 821240 | HSK 3 | `冰激凌` | `example_pinyin` | Xiàtiān bàngwǎn hé péngyou sànbù shí chī yí gè shuǐguǒ bīngjīlíng zhēn qièyì. | Xiàtiān wàimiàn tài rè le, mèimei zuì xǐhuan chī shuǐguǒ bīngjīlíng. |
| 821240 | HSK 3 | `冰激凌` | `example_vi` | Chiều hè đi dạo cùng bạn mà ăn một que kem hoa quả thật thư thái. | Mùa hè ngoài trời nóng quá, em gái thích nhất là ăn kem hoa quả. |
| 821241 | HSK 3 | `冰箱` | `example_zh` | 买回来的牛奶和青菜先放进冰箱里保鲜。 | 妈妈把买回来的新鲜牛奶、鸡蛋和苹果放进冰箱里。 |
| 821241 | HSK 3 | `冰箱` | `example_pinyin` | Mǎi huílai de niúnǎi hé qīngcài xiān fàngjìn bīngxiāng lǐ bǎoxiān. | Māma bǎ mǎi huílai de xīnxiān niúnǎi, jīdàn hé píngguǒ fàngjìn bīngxiāng lǐ. |
| 821241 | HSK 3 | `冰箱` | `example_vi` | Sữa và rau xanh mua về cất vào tủ lạnh bảo quản tươi trước đã. | Mẹ cất sữa bò tươi, trứng gà và táo mới mua về vào trong tủ lạnh. |
| 821242 | HSK 3 | `病人` | `example_zh` | 护士们每天按时量体温，悉心照顾每一位住院的病人。 | 医院里的医生每天都非常认真地照顾病人。 |
| 821242 | HSK 3 | `病人` | `example_pinyin` | Hùshimen měitiān ànshí liáng tǐwēn, xīxīn zhàogù měi yí wèi zhùyuàn de bìngrén. | Yīyuàn lǐ de yīshēng měitiān dōu fēicháng rènzhēn de zhàogù bìngrén. |
| 821242 | HSK 3 | `病人` | `example_vi` | Các y tá hằng ngày đo nhiệt độ đúng giờ, tận tình chăm sóc từng bệnh nhân nội trú. | Các bác sĩ trong bệnh viện ngày nào cũng hết sức tận tâm chăm sóc bệnh nhân. |
| 821243 | HSK 3 | `不见` | `example_zh` | 桌子上的车钥匙怎么突然不见了？你看见了吗？ | 我的黑色铅笔刚才还在这里呢，现在怎么不见了？ |
| 821243 | HSK 3 | `不见` | `example_pinyin` | Zhuōzi shàng de chē yàoshi zěnme tūrán bújiàn le? Nǐ kànjiàn le ma? | Wǒ de hēisè qiānbǐ gāngcái hái zài zhèlǐ ne, xiànzài zěnme bújiàn le? |
| 821243 | HSK 3 | `不见` | `example_vi` | Chìa khóa xe trên bàn tự dưng đâu mất rồi? Bạn có nhìn thấy không? | Chiếc bút chì đen của mình lúc nãy còn ở đây mà giờ sao đâu mất rồi? |
| 821244 | HSK 3 | `不久` | `example_zh` | 开学后不久，新生们就适应了这里的新环境和课程节奏。 | 开学以后不久，小兰就认识了很多新同学。 |
| 821244 | HSK 3 | `不久` | `example_pinyin` | Kāixué hòu bùjiǔ, xīnshēngmen jiù shìyìng le zhèlǐ de xīn huánjìng hé kèchéng jiézòu. | Kāixué yǐhòu bùjiǔ, Xiǎolán jiù rènshi le hěn duō xīn tóngxué. |
| 821244 | HSK 3 | `不久` | `example_vi` | Không lâu sau khi khai giảng, tân sinh viên đã quen với môi trường và nhịp học ở đây. | Chẳng bao lâu sau khi tựu trường, Tiểu Lan đã quen được rất nhiều bạn học mới. |
| 821245 | HSK 3 | `不同` | `example_zh` | 南北方的饮食习惯虽然不同，但各有各的美味特色。 | 虽然两个国家的文化不同，但是大家都很愿意了解。 |
| 821245 | HSK 3 | `不同` | `example_pinyin` | Nánběifāng de yǐnshí xíguàn suīrán bù tóng, dàn gè yǒu gè de měiwèi tèsè. | Suīrán liǎng gè guójiā de wénhuà bù tóng, dànshì dàjiā dōu hěn yuànyì liǎojiě. |
| 821245 | HSK 3 | `不同` | `example_vi` | Thói quen ẩm thực hai miền Nam Bắc tuy khác nhau nhưng mỗi miền có nét ngon riêng. | Tuy văn hóa hai nước khác nhau nhưng mọi người đều rất sẵn lòng tìm hiểu. |
| 821246 | HSK 3 | `不行` | `example_zh` | 骑车走这么远不行，外面太阳太晒了，还是坐地铁去吧。 | 今天下雪又刮风，骑自行车去公园不行，我们坐地铁吧。 |
| 821246 | HSK 3 | `不行` | `example_pinyin` | Qíchē zǒu zhème yuǎn bùxíng, wàimiàn tàiyáng tài shài le, háishi zuò dìtiě qù ba. | Jīntiān xiàxuě yòu guāfēng, qí zìxíngchē qù gōngyuán bùxíng, wǒmen zuò dìtiě ba. |
| 821246 | HSK 3 | `不行` | `example_vi` | Đạp xe xa vậy không ổn đâu, ngoài trời nắng gắt lắm, đi tàu điện ngầm cho khỏe. | Hôm nay tuyết rơi lại nổi gió, đạp xe ra công viên không ổn đâu, tụi mình đi tàu điện ngầm đi. |
| 821247 | HSK 3 | `不用` | `example_zh` | 天气这么暖和，今天出门也不用带厚外套了。 | 天气已经很热了，不用穿那么多衣服出去。 |
| 821247 | HSK 3 | `不用` | `example_pinyin` | Tiānqì zhème nuǎnhuo, jīntiān chūmén yě búyòng dài hòu wàitào le. | Tiānqì yǐjīng hěn rè le, búyòng chuān nàme duō yīfu chūqù. |
| 821247 | HSK 3 | `不用` | `example_vi` | Thời tiết ấm áp thế này, hôm nay ra ngoài khỏi cần mang áo khoác dày nữa. | Thời tiết đã nóng lắm rồi, không cần mặc nhiều quần áo thế khi ra ngoài đâu. |
| 821248 | HSK 3 | `才` | `example_zh` | 弟弟今天昨晚玩游戏太晚，早上九点才慢慢起床。 | 弟弟昨天晚上玩游戏太晚，早上九点才起床。 |
| 821248 | HSK 3 | `才` | `example_pinyin` | Dìdi zuówǎn wán yóuxì tài wǎn, zǎoshang jiǔ diǎn cái mànmàn qǐchuáng. | Dìdi zuótiān wǎnshang wán yóuxì tài wǎn, zǎoshang jiǔ diǎn cái qǐchuáng. |
| 821248 | HSK 3 | `才` | `example_vi` | Em trai tối qua chơi game muộn quá nên chín giờ sáng mới lững thững dậy. | Tối qua em trai chơi trò chơi muộn quá nên chín giờ sáng mới dậy. |
| 821249 | HSK 3 | `菜单` | `example_zh` | 服务员递过菜单后笑着推荐了几道特色招牌菜。 | 饭馆的服务员拿着菜单走过来，问我们要点什么菜。 |
| 821249 | HSK 3 | `菜单` | `example_pinyin` | Fúwùyuán dìguò càidān hòu xiàozhe tuījiàn le jǐ dào tèsè zhāopáicài. | Fànguǎn de fúwùyuán názhe càidān zǒuguòlái, wèn wǒmen yào diǎn shénme cài. |
| 821249 | HSK 3 | `菜单` | `example_vi` | Nhân viên phục vụ đưa thực đơn xong liền cười giới thiệu vài món đặc sản của quán. | Nhân viên phục vụ của quán cơm cầm thực đơn bước lại hỏi chúng tôi muốn gọi món gì. |
| 821250 | HSK 3 | `草` | `example_zh` | 一场春雨过后，路边的小草很快就绿油油的了。 | 春天来了，小河边上的草已经变成绿色的了。 |
| 821250 | HSK 3 | `草` | `example_pinyin` | Yì chǎng chūnyǔ guòhòu, lùbiān de xiǎocǎo hěn kuài jiù lǜyóuyou de le. | Chūntiān lái le, xiǎohé biān shàng de cǎo yǐjīng biànchéng lǜsè de le. |
| 821250 | HSK 3 | `草` | `example_vi` | Sau một cơn mưa xuân, ngọn cỏ ven đường chẳng mấy chốc đã xanh mướt. | Mùa xuân đến rồi, cỏ ven con sông nhỏ đã chuyển sang màu xanh mướt rồi. |
| 821251 | HSK 3 | `草地` | `example_zh` | 星期天一家人在公园的大草地上铺开野餐垫晒太阳。 | 星期天很多小朋友在公园的草地上跑步、踢球。 |
| 821251 | HSK 3 | `草地` | `example_pinyin` | Xīngqītiān yìjiārén zài gōngyuán de dà cǎodì shàng pūkāi yěcāndiàn shài tàiyáng. | Xīngqītiān hěn duō xiǎopéngyǒu zài gōngyuán de cǎodì shàng pǎobù, tīqiú. |
| 821251 | HSK 3 | `草地` | `example_vi` | Chủ nhật cả gia đình trải thảm dã ngoại trên bãi cỏ lớn trong công viên tắm nắng. | Chủ nhật rất nhiều bạn nhỏ chạy nhảy và đá bóng trên bãi cỏ trong công viên. |
| 821252 | HSK 3 | `层` | `example_zh` | 我们办公室在这栋大楼的十二层，视野特别开阔。 | 哥哥的新办公室就在前边新楼的第三层。 |
| 821252 | HSK 3 | `层` | `example_pinyin` | Wǒmen bàngōngshì zài zhè dòng dàlóu de shí'èr céng, shìyě tèbié kāikuò. | Gēge de xīn bàngōngshì jiù zài qiánbian xīn lóu de dì sān céng. |
| 821252 | HSK 3 | `层` | `example_vi` | Văn phòng chúng tôi nằm ở tầng mười hai tòa nhà này, tầm nhìn rất thoáng đãng. | Văn phòng mới của anh trai nằm ở tầng ba tòa nhà mới phía trước. |
| 821253 | HSK 3 | `查` | `example_zh` | 遇到拿不准读音的多音字时，一定要动手查一下字典。 | 学习汉语时遇到不懂的新词，可以查字典或词典。 |
| 821253 | HSK 3 | `查` | `example_pinyin` | Yùdào nábuzhǔn dúyīn de duōyīnzì shí, yídìng yào dòngshǒu chá yíxià zìdiǎn. | Xuéxí Hànyǔ shí yùdào bù dǒng de xīn cí, kěyǐ chá zìdiǎn huò cídiǎn. |
| 821253 | HSK 3 | `查` | `example_vi` | Gặp chữ đa âm chưa chắc chắn cách đọc thì nhất định phải tra từ điển ngay. | Khi học tiếng Hán gặp từ mới chưa hiểu, bạn có thể tra tự điển hoặc từ điển. |
| 821254 | HSK 3 | `差` | `example_zh` | 现在差五分七点，咱们动作快一点儿，以免错过早班车。 | 现在差五分七点，我们快出发去火车站吧。 |
| 821254 | HSK 3 | `差` | `example_pinyin` | Xiànzài chà wǔ fēn qī diǎn, zánmen dòngzuò kuài yìdiǎnr, yǐmiǎn cuòguò zǎobānchē. | Xiànzài chà wǔ fēn qī diǎn, wǒmen kuài chūfā qù huǒchēzhàn ba. |
| 821254 | HSK 3 | `差` | `example_vi` | Bây giờ là bảy giờ kém năm phút, tụi mình nhanh tay chút kẻo lỡ chuyến xe sớm. | Bây giờ là bảy giờ kém năm phút, tụi mình mau xuất phát ra ga tàu hỏa đi. |
| 821255 | HSK 3 | `差不多` | `example_zh` | 从我家到图书馆和到体育馆的距离差不多，都是两公里左右。 | 从我家到机场坐出租车大概要花差不多四十分钟。 |
| 821255 | HSK 3 | `差不多` | `example_pinyin` | Cóng wǒ jiā dào túshūguǎn hé dào tǐyùguǎn de jùlí chàbuduō, dōu shì liǎng gōnglǐ zuǒyòu. | Cóng wǒ jiā dào jīchǎng zuò chūzūchē dàgài yào huā chàbuduō sìshí fēnzhōng. |
| 821255 | HSK 3 | `差不多` | `example_vi` | Khoảng cách từ nhà tôi tới thư viện và tới nhà thi đấu xấp xỉ nhau, đều tầm hai cây số. | Từ nhà mình ra sân bay đi taxi ước chừng mất khoảng gần bốn mươi phút. |
| 821256 | HSK 3 | `尝` | `example_zh` | 这道本地特色糕点刚刚出锅，你快来尝一口。 | 这是妈妈早上刚做好的面包，你快来尝一口吧！ |
| 821256 | HSK 3 | `尝` | `example_pinyin` | Zhè dào běndì tèsè gāodiǎn gānggāng chūguō, nǐ kuài lái cháng yì kǒu. | Zhè shì māma zǎoshang gāng zuòhǎo de miànbāo, nǐ kuài lái cháng yì kǒu ba! |
| 821256 | HSK 3 | `尝` | `example_vi` | Món bánh đặc sản địa phương này vừa mới ra lò, bạn lại nếm thử một miếng đi. | Đây là bánh mì mẹ vừa làm xong sáng nay, bạn mau lại nếm thử một miếng đi! |
| 821257 | HSK 3 | `常` | `example_zh` | 奶奶常说：心里有光，日子自然越过越甜。 | 奶奶常说，平时要多锻炼身体，还要多吃新鲜水果。 |
| 821257 | HSK 3 | `常` | `example_pinyin` | Nǎinai cháng shuō: xīn lǐ yǒu guāng, rìzi zìrán yuè guò yuè tián. | Nǎinai cháng shuō, píngshí yào duō duànliàn shēntǐ, hái yào duō chī xīnxiān shuǐguǒ. |
| 821257 | HSK 3 | `常` | `example_vi` | Bà nội hay nói: trong lòng có ánh sáng thì ngày tháng tự nhiên càng sống càng vui. | Bà nội hay bảo ngày thường phải chăm tập thể dục và ăn nhiều trái cây tươi. |
| 821258 | HSK 3 | `常常` | `example_zh` | 放假回到老家，我常常陪爸爸一起去河边钓鱼散心。 | 周末放假的时候，我常常在家里听音乐、看报纸。 |
| 821258 | HSK 3 | `常常` | `example_pinyin` | Fàngjià huídào lǎojiā, wǒ chángcháng péi bàba yìqǐ qù hébiān diàoyú sànxīn. | Zhōumò fàngjià de shíhou, wǒ chángcháng zài jiālǐ tīng yīnyuè, kàn bàozhǐ. |
| 821258 | HSK 3 | `常常` | `example_vi` | Nghỉ lễ về quê mình hay cùng bố ra bờ sông câu cá thư giãn. | Dịp nghỉ cuối tuần tôi thường ở nhà nghe nhạc và đọc báo. |
| 821259 | HSK 3 | `常见` | `example_zh` | 老师专门整理了一份初学者最常见错误对照表发给大家。 | 老师把大家在写汉字时常见的问题写在黑板上了。 |
| 821259 | HSK 3 | `常见` | `example_pinyin` | Lǎoshī zhuānmén zhěnglǐ le yí fèn chūxuézhě zuì cháng jiàn cuòwù duìzhàobiǎo fāgěi dàjiā. | Lǎoshī bǎ dàjiā zài xiě Hànzì shí cháng jiàn de wèntí xiě zài hēibǎn shàng le. |
| 821259 | HSK 3 | `常见` | `example_vi` | Cô giáo biên soạn riêng một bảng đối chiếu lỗi thường gặp nhất của người mới học phát cho lớp. | Thầy giáo đã viết lên bảng đen những lỗi thường gặp của mọi người khi viết chữ Hán. |
| 821260 | HSK 3 | `常用` | `example_zh` | 掌握前三百个常用汉字以后，看路牌和菜单基本就不吃力了。 | 学会前三百个常用词以后，看简单的中文书就不难了。 |
| 821260 | HSK 3 | `常用` | `example_pinyin` | Zhǎngwò qián sānbǎi gè cháng yòng Hànzì yǐhòu, kàn lùpái hé càidān jīběn jiù bù chīlì le. | Xuéhuì qián sān bǎi gè cháng yòng cí yǐhòu, kàn jiǎndān de Zhōngwén shū jiù bù nán le. |
| 821260 | HSK 3 | `常用` | `example_vi` | Nắm được ba trăm chữ Hán thường dùng đầu tiên thì nhìn biển đường và thực đơn cơ bản không còn vất vả. | Học thuộc ba trăm từ thường dùng đầu tiên xong thì đọc sách tiếng Trung đơn giản không còn khó nữa. |
| 821261 | HSK 3 | `衬衫` | `example_zh` | 去面试的时候穿一件浅蓝色的长袖衬衫显得很精神。 | 哥哥今天要去见经理，他穿了一件干净的白色衬衫。 |
| 821261 | HSK 3 | `衬衫` | `example_pinyin` | Qù miànshì de shíhou chuān yí jiàn qiǎnlánsè de chángxiù chènshān xiǎnde hěn jīngshen. | Gēge jīntiān yào qù jiàn jīnglǐ, tā chuān le yí jiàn gānjìng de báisè chènshān. |
| 821261 | HSK 3 | `衬衫` | `example_vi` | Khi đi phỏng vấn mặc chiếc áo sơ mi dài tay xanh nhạt trông rất chỉn chu. | Hôm nay anh trai phải đi gặp giám đốc, anh ấy mặc một chiếc áo sơ mi trắng sạch sẽ gọn gàng. |
| 821262 | HSK 3 | `迟到` | `example_zh` | 他习惯早出门二十分钟，因此上班从来没有迟到过。 | 早上路上的车太多了，所以小李今天上班迟到了十分钟。 |
| 821262 | HSK 3 | `迟到` | `example_pinyin` | Tā xíguàn zǎo chūmén èrshí fēnzhōng, yīncǐ shàngbān cónglái méiyǒu chídàoguò. | Zǎoshang lùshang de chē tài duō le, suǒyǐ Xiǎo Lǐ jīntiān shàngbān chídào le shí fēnzhōng. |
| 821262 | HSK 3 | `迟到` | `example_vi` | Anh ấy quen ra khỏi nhà sớm hai mươi phút nên đi làm chưa bao giờ muộn. | Buổi sáng trên đường đông xe quá nên hôm nay Tiểu Lý đi làm muộn mười phút. |
| 821263 | HSK 3 | `出发` | `example_zh` | 明天早上六点准时在学校大门外集合出发去海边。 | 明天早上六点我们在学校门口出发，一起坐高铁去北京。 |
| 821263 | HSK 3 | `出发` | `example_pinyin` | Míngtiān zǎoshang liù diǎn zhǔnshí zài xuéxiào dàmén wài jíhé chūfā qù hǎibiān. | Míngtiān zǎoshang liù diǎn wǒmen zài xuéxiào ménkǒu chūfā, yìqǐ zuò gāotiě qù Běijīng. |
| 821263 | HSK 3 | `出发` | `example_vi` | Sáu giờ sáng mai tập trung đúng giờ ngoài cổng trường xuất phát đi biển. | Sáu giờ sáng mai chúng ta xuất phát ở cổng trường, cùng đi tàu cao tốc tới Bắc Kinh. |
| 821264 | HSK 3 | `出生` | `example_zh` | 表妹是两千零三年春天在广州出生的。 | 小兰的妹妹是二零二零年春天在河内出生的。 |
| 821264 | HSK 3 | `出生` | `example_pinyin` | Biǎomèi shì liǎng qiān líng sān nián chūntiān zài Guǎngzhōu chūshēng de. | Xiǎolán de mèimei shì èr líng èr líng nián chūntiān zài Hénèi chūshēng de. |
| 821264 | HSK 3 | `出生` | `example_vi` | Em họ sinh vào mùa xuân năm 2003 tại Quảng Châu. | Em gái của Tiểu Lan sinh vào mùa xuân năm 2020 tại Hà Nội. |
| 821265 | HSK 3 | `出院` | `example_zh` | 叔叔的身体恢复得很好，今天上午终于可以顺利出院回家了。 | 叔叔的身体好了很多，医生说他明天就可以出院回家了。 |
| 821265 | HSK 3 | `出院` | `example_pinyin` | Shūshu de shēntǐ huīfù de hěn hǎo, jīntiān shàngwǔ zhōngyú kěyǐ shùnlì chūyuàn huíjiā le. | Shūshu de shēntǐ hǎo le hěn duō, yīshēng shuō tā míngtiān jiù kěyǐ chūyuàn huíjiā le. |
| 821265 | HSK 3 | `出院` | `example_vi` | Sức khỏe của chú hồi phục rất tốt, sáng nay cuối cùng đã được xuất viện về nhà. | Sức khỏe của chú tốt lên nhiều rồi, bác sĩ nói ngày mai chú có thể xuất viện về nhà. |
| 821266 | HSK 3 | `初中` | `example_zh` | 弟弟明年小学毕业以后就要升入初中了。 | 弟弟今年十一岁，明年上完小学就要上初中了。 |
| 821266 | HSK 3 | `初中` | `example_pinyin` | Dìdi míngnián xiǎoxué bìyè yǐhòu jiù yào shēngrù chūzhōng le. | Dìdi jīnnián shíyī suì, míngnián shàngwán xiǎoxué jiù yào shàng chūzhōng le. |
| 821266 | HSK 3 | `初中` | `example_vi` | Sang năm em trai học xong tiểu học sẽ lên cấp hai. | Em trai năm nay mười một tuổi, sang năm học xong tiểu học là sẽ lên cấp hai. |
| 821267 | HSK 3 | `春天` | `example_zh` | 春天一到，柳树发芽，燕子也飞回北方了。 | 春天到了，学校花园里的花都开了，特别好看。 |
| 821267 | HSK 3 | `春天` | `example_pinyin` | Chūntiān yí dào, liǔshù fāyá, yànzi yě fēihuí běifāng le. | Chūntiān dào le, xuéxiào huāyuán lǐ de huā dōu kāi le, tèbié hǎokàn. |
| 821267 | HSK 3 | `春天` | `example_vi` | Xuân vừa sang, cây liễu đâm chồi và chim én cũng bay về phương bắc. | Mùa xuân tới rồi, hoa trong vườn trường đều đã nở rộ, trông đặc biệt đẹp mắt. |
| 821268 | HSK 3 | `词典` | `example_zh` | 这本双语词典不仅释义准确，例句也非常实用。 | 这本汉语词典非常有用，里面还有很多好懂的句子。 |
| 821268 | HSK 3 | `词典` | `example_pinyin` | Zhè běn shuāngyǔ cídiǎn bùjǐn shìyì zhǔnquè, lìjù yě fēicháng shíyòng. | Zhè běn Hànyǔ cídiǎn fēicháng yǒuyòng, lǐmiàn hái yǒu hěn duō hǎo dǒng de jùzi. |
| 821268 | HSK 3 | `词典` | `example_vi` | Cuốn từ điển song ngữ này không những giải nghĩa chuẩn xác mà ví dụ cũng rất thực tế. | Cuốn từ điển tiếng Hán này rất hữu ích, bên trong còn có nhiều câu ví dụ dễ hiểu. |
| 821269 | HSK 3 | `打算` | `example_zh` | 这个春节假期你打算回老家，还是留在城市过节？ | 这个周末你打算在家休息，还是去公园爬山？ |
| 821269 | HSK 3 | `打算` | `example_pinyin` | Zhège Chūnjié jiàqī nǐ dǎsuàn huí lǎojiā, háishi liú zài chéngshì guòjié? | Zhège zhōumò nǐ dǎsuàn zài jiā xiūxi, háishi qù gōngyuán páshān? |
| 821269 | HSK 3 | `打算` | `example_vi` | Kỳ nghỉ Tết này bạn dự định về quê hay ở lại thành phố đón lễ? | Cuối tuần này bạn dự định nghỉ ngơi ở nhà hay đi công viên leo núi? |
| 821270 | HSK 3 | `大概` | `example_zh` | 从学校坐车到机场大概需要五十分钟，别忘了提前出发。 | 从学校坐地铁到飞机场大概要五十分钟。 |
| 821270 | HSK 3 | `大概` | `example_pinyin` | Cóng xuéxiào zuòchē dào jīchǎng dàgài xūyào wǔshí fēnzhōng, bié wàng le tíqián chūfā. | Cóng xuéxiào zuò dìtiě dào fēijīchǎng dàgài yào wǔshí fēnzhōng. |
| 821270 | HSK 3 | `大概` | `example_vi` | Từ trường đi xe ra sân bay ước chừng mất năm mươi phút, nhớ xuất phát sớm nhé. | Đi tàu điện ngầm từ trường ra sân bay ước chừng mất năm mươi phút. |
| 821271 | HSK 3 | `大人` | `example_zh` | 大人说话的时候，小孩子不要随便插嘴。 | 大人都在认真开会呢，小朋友请去外面的草地玩吧。 |
| 821271 | HSK 3 | `大人` | `example_pinyin` | Dàren shuōhuà de shíhou, xiǎoháizi búyào suíbiàn chāzuǐ. | Dàren dōu zài rènzhēn kāihuì ne, xiǎopéngyǒu qǐng qù wàimiàn de cǎodì wán ba. |
| 821271 | HSK 3 | `大人` | `example_vi` | Khi người lớn đang nói chuyện, trẻ con đừng tùy tiện ngắt lời. | Người lớn đều đang họp hành nghiêm túc đấy, các bạn nhỏ ra bãi cỏ bên ngoài chơi nhé. |
| 821272 | HSK 3 | `大小` | `example_zh` | 挑选箱子之前要先量好随身行李的大小。 | 这双白色的鞋大小非常合适，我不换了。 |
| 821272 | HSK 3 | `大小` | `example_pinyin` | Tiāoxuǎn xiāngzi zhīqián yào xiān liánghǎo suíshēn xíngli de dàxiǎo. | Zhè shuāng báisè de xié dàxiǎo fēicháng héshì, wǒ bú huàn le. |
| 821272 | HSK 3 | `大小` | `example_vi` | Trước khi chọn vali cần đo sẵn kích thước hành lý xách tay. | Đôi giày màu trắng này kích cỡ rất vừa vặn, mình không đổi nữa đâu. |
| 821273 | HSK 3 | `大熊猫` | `example_zh` | 动物园里那只正在吃竹子的大熊猫吸引了无数游客拍照。 | 周末我和同学去动物园看见了两只可爱的大熊猫。 |
| 821273 | HSK 3 | `大熊猫` | `example_pinyin` | Dòngwùyuán lǐ nà zhī zhèngzài chī zhúzi de dàxióngmāo xīyǐn le wúshù yóukè pāizhào. | Zhōumò wǒ hé tóngxué qù dòngwùyuán kànjiàn le liǎng zhī kě'ài de dàxióngmāo. |
| 821273 | HSK 3 | `大熊猫` | `example_vi` | Chú gấu trúc lớn đang ăn trúc trong sở thú thu hút rất nhiều du khách chụp ảnh. | Cuối tuần mình cùng bạn học đi sở thú thấy hai chú gấu trúc lớn đáng yêu lắm. |
| 821274 | HSK 3 | `大衣` | `example_zh` | 北方的冬天刮冷风时，穿羽绒服或长款大衣最保暖。 | 冬天北方刮大风的时候，出门必须穿一件长一点儿的大衣。 |
| 821274 | HSK 3 | `大衣` | `example_pinyin` | Běifāng de dōngtiān guā lěngfēng shí, chuān yǔróngfú huò chángkuǎn dàyī zuì bǎonuǎn. | Dōngtiān běifāng guā dàfēng de shíhou, chūmén bìxū chuān yí jiàn cháng yìdiǎnr de dàyī. |
| 821274 | HSK 3 | `大衣` | `example_vi` | Mùa đông miền Bắc khi gió rét thổi, mặc áo phao hoặc áo khoác dài là ấm nhất. | Mùa đông ở miền Bắc khi gió lớn thổi, ra ngoài bắt buộc phải mặc một chiếc áo khoác dài hơn chút. |
| 821275 | HSK 3 | `带` | `example_zh` | 明天学校组织春游，记得带好帽子和水壶。 | 明天早上大家要去动物园，别忘了带手机、雨伞和水。 |
| 821275 | HSK 3 | `带` | `example_pinyin` | Míngtiān xuéxiào zǔzhī chūnyóu, jìde dài hǎo màozi hé shuǐhú. | Míngtiān zǎoshang dàjiā yào qù dòngwùyuán, bié wàng le dài shǒujī, yǔsǎn hé shuǐ. |
| 821275 | HSK 3 | `带` | `example_vi` | Ngày mai trường tổ chức đi dã ngoại mùa xuân, nhớ mang mũ và bình nước nhé. | Sáng mai mọi người sẽ đi sở thú, đừng quên mang theo điện thoại, ô và nước nhé. |
| 821276 | HSK 3 | `担心` | `example_zh` | 已经半夜十一点还没收到消息，爸妈都很担心你的安全。 | 奶奶住院以后，大家都很担心她的身体。 |
| 821276 | HSK 3 | `担心` | `example_pinyin` | Yǐjīng bànyè shíyī diǎn hái méi shōudào xiāoxi, bàmā dōu hěn dānxīn nǐ de ānquán. | Nǎinai zhùyuàn yǐhòu, dàjiā dōu hěn dānxīn tā de shēntǐ. |
| 821276 | HSK 3 | `担心` | `example_vi` | Đã nửa đêm mười một giờ vẫn chưa thấy tin nhắn, bố mẹ đều rất lo cho sự an toàn của con. | Sau khi bà nội nhập viện, mọi người ai cũng rất lo cho sức khỏe của bà. |
| 821277 | HSK 3 | `蛋糕` | `example_zh` | 生日聚会上朋友们买了一个漂亮的草莓奶油蛋糕。 | 妈妈给妹妹买了一个又大又好看的生日蛋糕。 |
| 821277 | HSK 3 | `蛋糕` | `example_pinyin` | Shēngrì jùhuì shàng péngyoumen mǎi le yí gè piàoliang de cǎoméi nǎiyóu dàngāo. | Māma gěi mèimei mǎi le yí gè yòu dà yòu hǎokàn de shēngrì dàngāo. |
| 821277 | HSK 3 | `蛋糕` | `example_vi` | Trong tiệc sinh nhật bạn bè đã mua một chiếc bánh kem dâu tây thật đẹp. | Mẹ mua cho em gái một chiếc bánh kem sinh nhật vừa to vừa đẹp. |
| 821278 | HSK 3 | `当然` | `example_zh` | 遇到好的学习资源，我当然乐意立刻分享给小伙伴们。 | 明天下午我们都有时间，当然很愿意去你家做客。 |
| 821278 | HSK 3 | `当然` | `example_pinyin` | Yùdào hǎo de xuéxí zīyuán, wǒ dāngrán lèyì lìkè fēnxiǎng gěi xiǎohuǒbànmen. | Míngtiān xiàwǔ wǒmen dōu yǒu shíjiān, dāngrán hěn yuànyì qù nǐ jiā zuòkè. |
| 821278 | HSK 3 | `当然` | `example_vi` | Gặp tài liệu học tập hay thì đương nhiên mình sẵn lòng chia sẻ ngay với các bạn. | Chiều mai tụi mình đều rảnh, đương nhiên rất sẵn lòng sang nhà bạn chơi. |
| 821279 | HSK 3 | `到处` | `example_zh` | 春暖花开的时候，校园里到处都能听见鸟儿欢快的歌声。 | 春天来了，公园和校园里到处都能看见漂亮的花。 |
| 821279 | HSK 3 | `到处` | `example_pinyin` | Chūnnuǎn-huākāi de shíhou, xiàoyuán lǐ dàochù dōu néng tīngjiàn niǎor huānkuài de gēshēng. | Chūntiān lái le, gōngyuán hé xiàoyuán lǐ dàochù dōu néng kànjiàn piàoliang de huā. |
| 821279 | HSK 3 | `到处` | `example_vi` | Mùa xuân hoa nở ấm áp, trong sân trường đâu đâu cũng nghe tiếng chim hót rộn ràng. | Mùa xuân về rồi, trong công viên và sân trường đâu đâu cũng thấy hoa đẹp. |
| 821280 | HSK 3 | `得` | `example_zh` | 姐姐参加全省书法比赛，得了一等奖的好成绩。 | 姐姐参加了学校的音乐比赛，得了第一名。 |
| 821280 | HSK 3 | `得` | `example_pinyin` | Jiějie cānjiā quánshěng shūfǎ bǐsài, dé le yìděngjiǎng de hǎo chéngjì. | Jiějie cānjiā le xuéxiào de yīnyuè bǐsài, dé le dì yī míng. |
| 821280 | HSK 3 | `得` | `example_vi` | Chị gái tham gia cuộc thi thư pháp toàn tỉnh và giành được giải Nhất. | Chị gái tham gia cuộc thi âm nhạc của trường và giành được giải Nhất. |
| 821281 | HSK 3 | `得到` | `example_zh` | 他的新方案很快得到了经理和全体同事的支持。 | 因为有王老师的帮助，小李的难题很快就得到了解决。 |
| 821281 | HSK 3 | `得到` | `example_pinyin` | Tā de xīn fāng'àn hěn kuài dédào le jīnglǐ hé quántǐ tóngshì de zhīchí. | Yīnwèi yǒu Wáng lǎoshī de bāngzhù, Xiǎo Lǐ de nántí hěn kuài jiù dédào le jiějué. |
| 821281 | HSK 3 | `得到` | `example_vi` | Phương án mới của anh ấy nhanh chóng nhận được sự ủng hộ của giám đốc và đồng nghiệp. | Nhờ có sự giúp đỡ của cô Vương, bài toán khó của Tiểu Lý đã nhanh chóng được giải quyết. |
| 821282 | HSK 3 | `得分` | `example_zh` | 比赛最后两分钟，队长连续投篮得分，逆转了局势。 | 今天的足球比赛我们班一共三次踢球得分，高兴极了！ |
| 821282 | HSK 3 | `得分` | `example_pinyin` | Bǐsài zuìhòu liǎng fēnzhōng, duìzhǎng liánxù tóulán défēn, nìzhuǎn le júshì. | Jīntiān de zúqiú bǐsài wǒmen bān yígòng sān cì tīqiú défēn, gāoxìng jí le! |
| 821282 | HSK 3 | `得分` | `example_vi` | Hai phút cuối trận đấu, đội trưởng liên tiếp ném rổ ghi điểm lật ngược thế cờ. | Trận bóng đá hôm nay lớp chúng tôi ghi điểm tổng cộng ba lần, vui quá chừng! |
| 821283 | HSK 3 | `的话` | `example_zh` | 时间来得及的话，顺便替我到邮局取一下新到的包裹吧。 | 明天早上如果下雨的话，我们就在图书馆里看书吧。 |
| 821283 | HSK 3 | `的话` | `example_pinyin` | Shíjiān láidejí dehuà, shùnbiàn tì wǒ dào yóujú qǔ yíxià xīndào de bāoguǒ ba. | Míngtiān zǎoshang rúguǒ xià yǔ dehuà, wǒmen jiù zài túshūguǎn lǐ kànshū ba. |
| 821283 | HSK 3 | `的话` | `example_vi` | Nếu kịp thời gian thì tiện đường ghé bưu điện lấy giúp mình bưu kiện mới tới nhé. | Sáng mai nếu trời mưa thì tụi mình ở trong thư viện đọc sách nhé. |
| 821284 | HSK 3 | `得` | `example_zh` | 明天早上六点半的火车，我今晚得早点儿休息才行。 | 明天的飞机很早，今天晚上我得早一点儿睡觉。 |
| 821284 | HSK 3 | `得` | `example_pinyin` | Míngtiān zǎoshang liù diǎn bàn de huǒchē, wǒ jīnwǎn děi zǎodiǎnr xiūxi cái xíng. | Míngtiān de fēijī hěn zǎo, jīntiān wǎnshang wǒ děi zǎo yìdiǎnr shuìjiào. |
| 821284 | HSK 3 | `得` | `example_vi` | Sáng mai tàu chạy lúc sáu rưỡi, tối nay tôi phải nghỉ sớm một chút mới được. | Chuyến bay ngày mai sớm lắm, tối nay tôi phải đi ngủ sớm một chút. |
| 821285 | HSK 3 | `灯` | `example_zh` | 离开教室的时候，最后一个同学记得顺手把灯关掉。 | 晚上九点半下课后，最后走出教室的同学记得把灯关上。 |
| 821285 | HSK 3 | `灯` | `example_pinyin` | Líkāi jiàoshì de shíhou, zuìhòu yí gè tóngxué jìde shùnshǒu bǎ dēng guāndiào. | Wǎnshang jiǔ diǎn bàn xiàkè hòu, zuìhòu zǒuchū jiàoshì de tóngxué jìde bǎ dēng guānshàng. |
| 821285 | HSK 3 | `灯` | `example_vi` | Khi rời phòng học, bạn về cuối cùng nhớ tiện tay tắt đèn nhé. | Sau giờ tan học lúc chín giờ rưỡi tối, bạn về sau cùng nhớ tắt đèn phòng học nhé. |
| 821286 | HSK 3 | `地` | `example_zh` | 下过雨以后地上湿漉漉的，骑自行车拐弯时一定要慢点儿。 | 刚才下过大雨，现在地上还有很多水，走路要小心。 |
| 821286 | HSK 3 | `地` | `example_pinyin` | Xiàguò yǔ yǐhòu dì shàng shīlùlù de, qí zìxíngchē guǎiwān shí yídìng yào màndiǎnr. | Gāngcái xiàguò dàyǔ, xiànzài dì shàng hái yǒu hěn duō shuǐ, zǒulù yào xiǎoxīn. |
| 821286 | HSK 3 | `地` | `example_vi` | Sau cơn mưa mặt đất ướt sũng, đạp xe khi rẽ nhớ đi chậm một chút. | Lúc nãy vừa mưa to xong, bây giờ trên mặt đất vẫn còn nhiều nước, đi lại phải cẩn thận. |
| 821287 | HSK 3 | `地点` | `example_zh` | 具体开会的时间和地点已经在通知上写清楚了。 | 明天下午开会的时间和地点，经理已经发邮件告诉大家了。 |
| 821287 | HSK 3 | `地点` | `example_pinyin` | Jùtǐ kāihuì de shíjiān hé dìdiǎn yǐjīng zài tōngzhī shàng xiě qīngchu le. | Míngtiān xiàwǔ kāihuì de shíjiān hé dìdiǎn, jīnglǐ yǐjīng fā yóujiàn gàosu dàjiā le. |
| 821287 | HSK 3 | `地点` | `example_vi` | Thời gian và địa điểm họp cụ thể đều đã được ghi rõ trong thông báo. | Thời gian và địa điểm họp chiều mai giám đốc đã gửi email báo cho mọi người rồi. |
| 821288 | HSK 3 | `地方` | `example_zh` | 北京有很多既有历史文化又有现代气息的地方。 | 中国有很多有名的地方，我很想和朋友一块儿去旅游。 |
| 821288 | HSK 3 | `地方` | `example_pinyin` | Běijīng yǒu hěn duō jì yǒu lìshǐ wénhuà yòu yǒu xiàndài qìxī de dìfang. | Zhōngguó yǒu hěn duō yǒumíng de dìfang, wǒ hěn xiǎng hé péngyou yíkuàir qù lǚyóu. |
| 821288 | HSK 3 | `地方` | `example_vi` | Bắc Kinh có rất nhiều nơi vừa mang bề dày lịch sử vừa đậm hơi thở hiện đại. | Trung Quốc có rất nhiều nơi nổi tiếng, tôi rất muốn cùng bạn đi du lịch. |
| 821289 | HSK 3 | `电` | `example_zh` | 手机快没电了，赶紧借用一下桌上的充电宝吧。 | 我的手机快没有电了，先不能打电话给你了。 |
| 821289 | HSK 3 | `电` | `example_pinyin` | Shǒujī kuài méidiàn le, gǎnjǐn jièyòng yíxià zhuō shàng de chōngdiànbǎo ba. | Wǒ de shǒujī kuài méiyǒu diàn le, xiān bù néng dǎ diànhuà gěi nǐ le. |
| 821289 | HSK 3 | `电` | `example_vi` | Điện thoại sắp hết pin rồi, mượn tạm sạc dự phòng trên bàn chút nhé. | Điện thoại mình sắp hết pin rồi, tạm thời chưa gọi điện cho bạn được đâu. |
| 821290 | HSK 3 | `电梯` | `example_zh` | 每天早高峰时这栋写字楼等电梯的人都排长队。 | 这边大楼一共有二十层，每天坐电梯的人特别多。 |
| 821290 | HSK 3 | `电梯` | `example_pinyin` | Měitiān zǎo gāofēng shí zhè dòng xiězìlóu děng diàntī de rén dōu pái chángduì. | Zhèbiān dàlóu yígòng yǒu èrshí céng, měitiān zuò diàntī de rén tèbié duō. |
| 821290 | HSK 3 | `电梯` | `example_vi` | Giờ cao điểm buổi sáng tòa văn phòng này người đợi thang máy lúc nào cũng xếp hàng dài. | Tòa nhà bên này có tổng cộng hai mươi tầng, mỗi ngày người đi thang máy rất đông. |
| 821291 | HSK 3 | `电子书` | `example_zh` | 出差坐飞机带纸质书太重，所以我常在平板电脑上看电子书。 | 去外地工作坐飞机带很多书不太方便，所以我常用电脑看电子书。 |
| 821291 | HSK 3 | `电子书` | `example_pinyin` | Chūchāi zuò fēijī dài zhǐzhìshū tài zhòng, suǒyǐ wǒ cháng zài píngbǎn diànnǎo shàng kàn diànzǐshū. | Qù wàidì gōngzuò zuò fēijī dài hěn duō shū bú tài fāngbiàn, suǒyǐ wǒ cháng yòng diànnǎo kàn diànzǐshū. |
| 821291 | HSK 3 | `电子书` | `example_vi` | Đi công tác mang sách giấy nặng quá nên mình hay đọc sách điện tử trên máy tính bảng. | Đi tỉnh khác công tác bằng máy bay mang nhiều sách không tiện lắm, nên tôi hay đọc sách điện tử trên máy tính. |
| 821292 | HSK 3 | `丢` | `example_zh` | 我的学生证昨天不小心丢在操场上了，今天去失物招领处找找。 | 昨天在公园玩的时候，我把我的银行卡丢了。 |
| 821292 | HSK 3 | `丢` | `example_pinyin` | Wǒ de xuéshengzhèng zuótiān bù xiǎoxīn diū zài cāochǎng shàng le, jīntiān qù shīwù zhāolǐngchù zhǎozhao. | Zuótiān zài gōngyuán wán de shíhou, wǒ bǎ wǒ de yínhángkǎ diū le. |
| 821292 | HSK 3 | `丢` | `example_vi` | Thẻ sinh viên của mình hôm qua lỡ đánh rơi ngoài sân tập, nay ra phòng đồ thất lạc tìm xem. | Hôm qua lúc đi chơi ở công viên mình làm rơi mất thẻ ngân hàng rồi. |
| 821293 | HSK 3 | `东` | `example_zh` | 太阳每天早上都是从东边的地平线升起来的。 | 太阳每天早上都是从东边出来的。 |
| 821293 | HSK 3 | `东` | `example_pinyin` | Tàiyáng měitiān zǎoshang dōu shì cóng dōngbiān de dìpíngxiàn shēng qǐlái de. | Tàiyáng měitiān zǎoshang dōu shì cóng dōngbiān chūlái de. |
| 821293 | HSK 3 | `东` | `example_vi` | Mặt trời mỗi sáng đều mọc lên từ đường chân trời phía đông. | Mặt trời mỗi sáng đều mọc lên từ phía đông. |
| 821294 | HSK 3 | `东北` | `example_zh` | 邮局在十字路口东北角那栋白色大楼一层。 | 图书馆在学校东北边那条马路旁边。 |
| 821294 | HSK 3 | `东北` | `example_pinyin` | Yóujú zài shízìlùkǒu dōngběijiǎo nà dòng báisè dàlóu yì céng. | Túshūguǎn zài xuéxiào dōngběi biān nà tiáo mǎlù pángbiān. |
| 821294 | HSK 3 | `东北` | `example_vi` | Bưu điện nằm ở tầng trệt tòa nhà trắng góc đông bắc ngã tư. | Thư viện nằm ở bên cạnh con đường phía đông bắc trường học. |
| 821295 | HSK 3 | `东方` | `example_zh` | 汉字书法艺术是东方文化中一颗璀璨的明珠。 | 我想更多地了解东方国家的文化和历史。 |
| 821295 | HSK 3 | `东方` | `example_pinyin` | Hànzì shūfǎ yìshù shì dōngfāng wénhuà zhōng yì kē cuǐcàn de míngzhū. | Wǒ xiǎng gèng duō de liǎojiě dōngfāng guójiā de wénhuà hé lìshǐ. |
| 821295 | HSK 3 | `东方` | `example_vi` | Nghệ thuật thư pháp chữ Hán là một viên ngọc sáng của văn hóa phương Đông. | Tôi muốn tìm hiểu nhiều hơn về văn hóa và lịch sử của các nước phương Đông. |
| 821296 | HSK 3 | `东南` | `example_zh` | 那座老火车站位于城区的东南方向。 | 那家很有名的医院就在这个城市东南边。 |
| 821296 | HSK 3 | `东南` | `example_pinyin` | Nà zuò lǎo huǒchēzhàn wèiyú chéngqū de dōngnán fāngxiàng. | Nà jiā hěn yǒumíng de yīyuàn jiù zài zhège chéngshì dōngnán biān. |
| 821296 | HSK 3 | `东南` | `example_vi` | Nhà ga xe lửa cũ kia tọa lạc ở hướng đông nam khu nội thành. | Bệnh viện rất nổi tiếng kia nằm ngay ở phía đông nam thành phố này. |
| 821297 | HSK 3 | `冬天` | `example_zh` | 北方的冬天虽然寒冷，但是室内都有暖气。 | 北方冬天的天气虽然很冷，还经常下雪，但是很好看。 |
| 821297 | HSK 3 | `冬天` | `example_pinyin` | Běifāng de dōngtiān suīrán hánlěng, dànshì shìnèi dōu yǒu nuǎnqì. | Běifāng dōngtiān de tiānqì suīrán hěn lěng, hái jīngcháng xiàxuě, dànshì hěn hǎokàn. |
| 821297 | HSK 3 | `冬天` | `example_vi` | Mùa đông miền Bắc tuy giá rét nhưng trong nhà đều có hệ thống sưởi ấm. | Thời tiết mùa đông miền Bắc tuy rất lạnh và hay có tuyết rơi nhưng cảnh rất đẹp. |
| 821298 | HSK 3 | `懂得` | `example_zh` | 随着年纪增长，她越来越懂得体谅父母的辛苦。 | 弟弟越来越懂得关心爸爸妈妈的身体健康了。 |
| 821298 | HSK 3 | `懂得` | `example_pinyin` | Suízhe niánjì zēngzhǎng, tā yuèláiyuè dǒngde tǐliàng fùmǔ de xīnkǔ. | Dìdi yuèláiyuè dǒngde guānxīn bàba māma de shēntǐ jiànkāng le. |
| 821298 | HSK 3 | `懂得` | `example_vi` | Khi trưởng thành hơn, cô ấy càng biết thấu hiểu nỗi vất vả của cha mẹ. | Em trai càng ngày càng biết quan tâm đến sức khỏe của bố mẹ rồi. |
| 821299 | HSK 3 | `动物` | `example_zh` | 小孩子普遍很喜欢去了解各种可爱的野生动物。 | 妹妹非常喜欢小动物，每天都认真照顾家里的小猫和小狗。 |
| 821299 | HSK 3 | `动物` | `example_pinyin` | Xiǎoháizi pǔbiàn hěn xǐhuan qù liǎojiě gè zhǒng kě'ài de yěshēng dòngwù. | Mèimei fēicháng xǐhuan xiǎo dòngwù, měitiān dōu rènzhēn zhàogù jiālǐ de xiǎo māo hé xiǎo gǒu. |
| 821299 | HSK 3 | `动物` | `example_vi` | Trẻ em thường rất thích tìm hiểu về các loài động vật hoang dã đáng yêu. | Em gái rất thích động vật nhỏ, ngày nào cũng chăm sóc chu đáo mèo con và cún con ở nhà. |
| 821300 | HSK 3 | `动物园` | `example_zh` | 这个周末老师带着一年级的小朋友去动物园参观。 | 星期天老师带着一年级的小朋友们一起去动物园玩。 |
| 821300 | HSK 3 | `动物园` | `example_pinyin` | Zhège zhōumò lǎoshī dàizhe yī niánjí de xiǎopéngyǒu qù dòngwùyuán cānguān. | Xīngqītiān lǎoshī dàizhe yī niánjí de xiǎopéngyǒumen yìqǐ qù dòngwùyuán wán. |
| 821300 | HSK 3 | `动物园` | `example_vi` | Cuối tuần này cô giáo dẫn các em nhỏ lớp một đi tham quan sở thú. | Chủ nhật cô giáo dẫn các em nhỏ lớp một cùng đi chơi sở thú. |
| 821301 | HSK 3 | `短` | `example_zh` | 这段短短两分钟的视频简洁生动地介绍了当地美食。 | 虽然在冬天白天很短，但是大家的学习一直非常努力。 |
| 821301 | HSK 3 | `短` | `example_pinyin` | Zhè duàn duǎnduǎn liǎng fēnzhōng de shìpín jiǎnjié shēngdòng de jièshào le dāngdì měishí. | Suīrán zài dōngtiān báitiān hěn duǎn, dànshì dàjiā de xuéxí yìzhí fēicháng nǔlì. |
| 821301 | HSK 3 | `短` | `example_vi` | Đoạn video ngắn vỏn vẹn hai phút này giới thiệu sinh động ẩm thực địa phương. | Tuy vào mùa đông ban ngày rất ngắn, nhưng việc học của mọi người vẫn luôn chăm chỉ. |
| 821303 | HSK 3 | `段` | `example_zh` | 经过一段时间的坚持锻炼，他的睡眠质量好了许多。 | 经过这一段时间的复习，他的汉语水平提高了很多。 |
| 821303 | HSK 3 | `段` | `example_pinyin` | Jīngguò yí duàn shíjiān de jiānchí duànliàn, tā de shuìmián zhìliàng hǎo le xǔduō. | Jīngguò zhè yí duàn shíjiān de fùxí, tā de Hànyǔ shuǐpíng tígāo le hěn duō. |
| 821303 | HSK 3 | `段` | `example_vi` | Sau một thời gian kiên trì tập luyện, chất lượng giấc ngủ của anh ấy tốt hơn hẳn. | Sau khoảng thời gian ôn tập vừa qua, trình độ tiếng Hán của cậu ấy tiến bộ rất nhiều. |
| 821304 | HSK 3 | `锻炼` | `example_zh` | 爷爷每天坚持清晨去公园锻炼身体，精神比年轻人还好。 | 爷爷每天早上去公园锻炼身体，所以比很多年轻人还健康。 |
| 821304 | HSK 3 | `锻炼` | `example_pinyin` | Yéye měitiān jiānchí qīngchén qù gōngyuán duànliàn shēntǐ, jīngshen bǐ niánqīngrén hái hǎo. | Yéye měitiān zǎoshang qù gōngyuán duànliàn shēntǐ, suǒyǐ bǐ hěn duō niánqīngrén hái jiànkāng. |
| 821304 | HSK 3 | `锻炼` | `example_vi` | Sáng nào ông nội cũng kiên trì ra công viên tập thể dục, tinh thần còn khỏe hơn thanh niên. | Sáng nào ông nội cũng ra công viên rèn luyện sức khỏe nên còn khỏe hơn nhiều thanh niên. |
| 821305 | HSK 3 | `对话` | `example_zh` | 两个同学上台表演了一段在饭店点菜的对话。 | 请两位同学一块儿读一下课本里的这段对话。 |
| 821305 | HSK 3 | `对话` | `example_pinyin` | Liǎng gè tóngxué shàngtái biǎoyǎn le yí duàn zài fàndiàn diǎncài de duìhuà. | Qǐng liǎng wèi tóngxué yíkuàir dú yíxià kèběn lǐ de zhè duàn duìhuà. |
| 821305 | HSK 3 | `对话` | `example_vi` | Hai bạn học lên bảng đóng vai một đoạn hội thoại gọi món tại nhà hàng. | Mời hai bạn học cùng đọc đoạn hội thoại này trong sách giáo khoa nhé. |
| 821306 | HSK 3 | `饿` | `han_viet` | Nga | Ngạ |
| 821306 | HSK 3 | `饿` | `example_zh` | 跑完五公里以后肚子饿极了，真想马上吃顿热饭。 | 今天我走了一上午路，现在很饿，真想马上去饭馆吃饭。 |
| 821306 | HSK 3 | `饿` | `example_pinyin` | Pǎowán wǔ gōnglǐ yǐhòu dùzi è jí le, zhēn xiǎng mǎshàng chī dùn rèfàn. | Jīntiān wǒ zǒu le yí shàngwǔ lù, xiànzài hěn è, zhēn xiǎng mǎshàng qù fànguǎn chīfàn. |
| 821306 | HSK 3 | `饿` | `example_vi` | Chạy xong năm cây số bụng đói cồn cào, chỉ muốn ăn ngay một bữa cơm nóng. | Hôm nay tôi đi bộ suốt cả buổi sáng, giờ đói lắm rồi, chỉ muốn vào quán ăn cơm ngay. |
| 821307 | HSK 3 | `耳朵` | `example_zh` | 小兔子的两只长耳朵竖起来特别灵敏。 | 小狗的两只大耳朵非常可爱，大家都喜欢它。 |
| 821307 | HSK 3 | `耳朵` | `example_pinyin` | Xiǎo tùzi de liǎng zhī cháng ěrduo shù qǐlái tèbié língmǐn. | Xiǎo gǒu de liǎng zhī dà ěrduo fēicháng kě'ài, dàjiā dōu xǐhuan tā. |
| 821307 | HSK 3 | `耳朵` | `example_vi` | Hai chiếc tai dài của chú thỏ con dựng lên trông cực kỳ thính nhạy. | Hai chiếc tai to của chú cún con thật đáng yêu, ai cũng quý nó. |
| 821308 | HSK 3 | `耳机` | `example_zh` | 在安静的地铁车厢里看视频，戴上耳机才不会打扰别人。 | 在安静的图书馆里听音乐时，一定要用耳机。 |
| 821308 | HSK 3 | `耳机` | `example_pinyin` | Zài ānjìng de dìtiě chēxiāng lǐ kàn shìpín, dàishàng ěrjī cái bú huì dǎrǎo biérén. | Zài ānjìng de túshūguǎn lǐ tīng yīnyuè shí, yídìng yào yòng ěrjī. |
| 821308 | HSK 3 | `耳机` | `example_vi` | Xem video trên toa tàu điện ngầm yên tĩnh cần đeo tai nghe mới không phiền người khác. | Khi nghe nhạc trong thư viện yên tĩnh, nhất định phải dùng tai nghe. |
| 821309 | HSK 3 | `发` | `example_zh` | 请把会议记录整理好之后，发到部门每个人的工作邮箱。 | 会议结束以后，我把新名单发到你的邮箱里了。 |
| 821309 | HSK 3 | `发` | `example_pinyin` | Qǐng bǎ huìyì jìlù zhěnglǐ hǎo zhīhòu, fādào bùmén měi gè rén de gōngzuò yóuxiāng. | Huìyì jiéshù yǐhòu, wǒ bǎ xīn míngdān fādào nǐ de yóuxiāng lǐ le. |
| 821309 | HSK 3 | `发` | `example_vi` | Sau khi tổng hợp xong biên bản cuộc họp hãy gửi vào email công việc từng người. | Sau khi họp xong, tôi đã gửi danh sách mới vào hòm thư điện tử của bạn rồi. |
| 821310 | HSK 3 | `发生` | `example_zh` | 这些年家乡的交通和环境都发生了翻天覆地的变化。 | 这两年我们学校附近发生了很多变化，新开了一家大超市。 |
| 821310 | HSK 3 | `发生` | `example_pinyin` | Zhèxiē nián jiāxiāng de jiāotōng hé huánjìng dōu fāshēng le fāntiān-fùdì de biànhuà. | Zhè liǎng nián wǒmen xuéxiào fùjìn fāshēng le hěn duō biànhuà, xīn kāi le yì jiā dà chāoshì. |
| 821310 | HSK 3 | `发生` | `example_vi` | Những năm qua giao thông và môi trường quê hương đã có sự thay đổi vượt bậc. | Hai năm nay khu vực gần trường chúng tôi có nhiều thay đổi, mới mở một siêu thị lớn. |
| 821311 | HSK 3 | `发现` | `example_zh` | 仔细检查了一遍句子以后，我发现了两个小错别字。 | 我认真检查了一遍作业，发现了两个错字。 |
| 821311 | HSK 3 | `发现` | `example_pinyin` | Zǐxì jiǎnchá le yí biàn jùzi yǐhòu, wǒ fāxiàn le liǎng gè xiǎo cuòbiézì. | Wǒ rènzhēn jiǎnchá le yí biàn zuòyè, fāxiàn le liǎng gè cuòzì. |
| 821311 | HSK 3 | `发现` | `example_vi` | Sau khi soát kỹ câu văn một lượt, mình phát hiện ra hai lỗi viết nhầm chữ. | Mình kiểm tra kỹ bài tập một lượt, phát hiện ra hai chữ viết sai. |
| 821312 | HSK 3 | `发展` | `example_zh` | 近年来这座小城的旅游业和交通设施发展得非常迅速。 | 这几年这个城市发展得很快，也有了很多新医院和好学校。 |
| 821312 | HSK 3 | `发展` | `example_pinyin` | Jìnnián lái zhè zuò xiǎochéng de lǚyóuyè hé jiāotōng shèshī fāzhǎn de fēicháng xùnsù. | Zhè jǐ nián zhège chéngshì fāzhǎn de hěn kuài, yě yǒu le hěn duō xīn yīyuàn hé hǎo xuéxiào. |
| 821312 | HSK 3 | `发展` | `example_vi` | Những năm gần đây ngành du lịch và hạ tầng giao thông của thành phố nhỏ này phát triển rất nhanh. | Mấy năm nay thành phố này phát triển rất nhanh, có thêm nhiều bệnh viện mới và trường học tốt. |
| 821313 | HSK 3 | `方便面` | `example_zh` | 加班太晚懒得做饭时，很多人会煮一包方便面加个鸡蛋。 | 如果下班回家太晚不想做饭，吃一碗热方便面也行。 |
| 821313 | HSK 3 | `方便面` | `example_pinyin` | Jiābān tài wǎn lǎnde zuò fàn shí, hěn duō rén huì zhǔ yì bāo fāngbiànmiàn jiā gè jīdàn. | Rúguǒ xiàbān huíjiā tài wǎn bù xiǎng zuò fàn, chī yì wǎn rè fāngbiànmiàn yě xíng. |
| 821313 | HSK 3 | `方便面` | `example_vi` | Tăng ca muộn lười nấu cơm thì nhiều người hay nấu gói mì ăn liền thêm quả trứng. | Nếu tan làm về muộn quá ngại nấu cơm, ăn một bát mì ăn liền nóng cũng được. |
| 821314 | HSK 3 | `方法` | `example_zh` | 掌握了正确的复习方法，记词汇就能事半功倍。 | 老师介绍的学习方法非常有用，我学汉字比以前快多了。 |
| 821314 | HSK 3 | `方法` | `example_pinyin` | Zhǎngwò le zhèngquè de fùxí fāngfǎ, jì cíhuì jiù néng shìbàn-gōngbèi. | Lǎoshī jièshào de xuéxí fāngfǎ fēicháng yǒuyòng, wǒ xué Hànzì bǐ yǐqián kuài duō le. |
| 821314 | HSK 3 | `方法` | `example_vi` | Nắm được phương pháp ôn tập đúng đắn thì ghi nhớ từ vựng sẽ đạt hiệu quả gấp đôi. | Phương pháp học thầy giáo giới thiệu rất hữu ích, tôi học chữ Hán nhanh hơn trước nhiều. |
| 821315 | HSK 3 | `方向` | `example_zh` | 在陌生的路口看清方向牌再走，才不容易走错路。 | 别着急，咱们先看一下地图再找路的方向吧。 |
| 821315 | HSK 3 | `方向` | `example_pinyin` | Zài mòshēng de lùkǒu kànqīng fāngxiàngpái zài zǒu, cái bù róngyì zǒucuò lù. | Bié zháojí, zánmen xiān kàn yíxià dìtú zài zhǎo lù de fāngxiàng ba. |
| 821315 | HSK 3 | `方向` | `example_vi` | Ở ngã tư lạ nhìn kỹ biển chỉ hướng rồi hãy đi mới đỡ bị lạc đường. | Đừng sốt ruột, tụi mình xem qua bản đồ trước rồi tìm hướng đi nhé. |
| 821316 | HSK 3 | `房子` | `example_zh` | 父母花了好几年积蓄终于在郊区买了一套新房子。 | 爸爸妈妈今年打算在地铁站附近买一个新房子。 |
| 821316 | HSK 3 | `房子` | `example_pinyin` | Fùmǔ huā le hǎo jǐ nián jīxù zhōngyú zài jiāoqū mǎi le yí tào xīn fángzi. | Bàba māma jīnnián dǎsuàn zài dìtiězhàn fùjìn mǎi yí gè xīn fángzi. |
| 821316 | HSK 3 | `房子` | `example_vi` | Bố mẹ dành dụm mấy năm cuối cùng cũng mua được một căn hộ mới ở ngoại ô. | Bố mẹ năm nay dự định mua một căn nhà mới gần ga tàu điện ngầm. |
| 821317 | HSK 3 | `放` | `example_zh` | 看完的杂志请放回原处的架子上，方便别人查找。 | 我把明天上学要带的课本、词典和铅笔都放进书包里了。 |
| 821317 | HSK 3 | `放` | `example_pinyin` | Kànwán de zázhì qǐng fànghuí yuánchù de jiàzi shàng, fāngbiàn biérén cházhǎo. | Wǒ bǎ míngtiān shàngxué yào dài de kèběn, cídiǎn hé qiānbǐ dōu fàngjìn shūbāo lǐ le. |
| 821317 | HSK 3 | `放` | `example_vi` | Tạp chí xem xong xin đặt lại đúng chỗ trên giá cho người khác tiện tìm. | Mình đã bỏ hết sách giáo khoa, từ điển và bút chì cần mang đi học ngày mai vào cặp rồi. |
| 821318 | HSK 3 | `放假` | `example_zh` | 再上完两周课，学校就要放寒假了。 | 再上两个星期课，学生们就要放假回家过节了。 |
| 821318 | HSK 3 | `放假` | `example_pinyin` | Zài shàngwán liǎng zhōu kè, xuéxiào jiù yào fàng hánjià le. | Zài shàng liǎng gè xīngqī kè, xuéshēngmen jiù yào fàngjià huíjiā guòjié le. |
| 821318 | HSK 3 | `放假` | `example_vi` | Học nốt hai tuần nữa là trường sẽ được nghỉ đông rồi. | Học thêm hai tuần nữa là các bạn học sinh sẽ được nghỉ lễ về nhà đón tết rồi. |
| 821319 | HSK 3 | `放心` | `example_zh` | 家里一切都好，你在外面安心学习工作，不用担心，请放心吧！ | 爸爸妈妈不用太担心我的生活，我在北京过得很好，请放心！ |
| 821319 | HSK 3 | `放心` | `example_pinyin` | Jiā lǐ yíqiè dōu hǎo, nǐ zài wàimiàn ānxīn xuéxí gōngzuò, búyòng dānxīn, qǐng fàngxīn ba! | Bàba māma búyòng tài dānxīn wǒ de shēnghuó, wǒ zài Běijīng guò de hěn hǎo, qǐng fàngxīn! |
| 821319 | HSK 3 | `放心` | `example_vi` | Ở nhà mọi việc đều ổn, con cứ yên tâm học hành làm việc, đừng lo nhé! | Bố mẹ đừng quá lo cho cuộc sống của con, con ở Bắc Kinh sống rất tốt, xin hãy yên tâm! |
| 821320 | HSK 3 | `放学` | `example_zh` | 每天下午四点半放学时，小学门口都会停满接孩子的车。 | 每天下午四点半放学时，小兰和同学一起走路回家。 |
| 821320 | HSK 3 | `放学` | `example_pinyin` | Měitiān xiàwǔ sì diǎn bàn fàngxué shí, xiǎoxué ménkǒu dōu huì tíngmǎn jiē háizi de chē. | Měitiān xiàwǔ sì diǎn bàn fàngxué shí, Xiǎolán hé tóngxué yìqǐ zǒulù huíjiā. |
| 821320 | HSK 3 | `放学` | `example_vi` | Bốn giờ rưỡi chiều tan học ngày nào trước cổng trường tiểu học cũng đậu đầy xe đón con. | Bốn giờ rưỡi chiều tan học mỗi ngày, Tiểu Lan cùng bạn học đi bộ về nhà. |
| 821321 | HSK 3 | `分开` | `example_zh` | 可回收垃圾和厨余垃圾应当先在家分开再下楼投放。 | 虽然现在我们分开了，但是还会经常打电话聊天儿。 |
| 821321 | HSK 3 | `分开` | `example_pinyin` | Kěhuíshōu lājī hé chúyú lājī yīngdāng xiān zài jiā fēnkāi zài xiàlóu tóufàng. | Suīrán xiànzài wǒmen fēnkāi le, dànshì hái huì jīngcháng dǎ diànhuà liáotiānr. |
| 821321 | HSK 3 | `分开` | `example_vi` | Rác tái chế và rác thực phẩm nên phân tách sẵn tại nhà trước khi mang xuống bỏ. | Tuy bây giờ tụi mình chia tay hai nơi, nhưng vẫn sẽ thường xuyên gọi điện trò chuyện. |
| 821322 | HSK 3 | `风` | `example_zh` | 秋风轻轻吹过湖面，泛起一阵阵细小的波纹。 | 今天外面风很大，出门前多穿一件大衣吧。 |
| 821322 | HSK 3 | `风` | `example_pinyin` | Qiūfēng qīngqīng chuīguò húmiàn, fànqǐ yí zhènzhèn xìxiǎo de bōwén. | Jīntiān wàimiàn fēng hěn dà, chūmén qián duō chuān yí jiàn dàyī ba. |
| 821322 | HSK 3 | `风` | `example_vi` | Gió thu khẽ thổi qua mặt hồ, làm gợn lên từng làn sóng lăn tăn. | Hôm nay bên ngoài gió to lắm, trước khi ra cửa mặc thêm chiếc áo khoác đi nhé. |
| 821323 | HSK 3 | `封` | `example_zh` | 刚才在邮箱里收到了一封来自母校老师的祝福邮件。 | 今天上午我在邮箱里收到了一封来自老朋友的信。 |
| 821323 | HSK 3 | `封` | `example_pinyin` | Gāngcái zài yóuxiāng lǐ shōudào le yì fēng láizì mǔxiào lǎoshī de zhùfú yóujiàn. | Jīntiān shàngwǔ wǒ zài yóuxiāng lǐ shōudào le yì fēng láizì lǎo péngyou de xìn. |
| 821323 | HSK 3 | `封` | `example_vi` | Lúc nãy trong hộp thư tôi vừa nhận được một email chúc mừng từ thầy giáo trường cũ. | Sáng nay tôi nhận được một bức thư từ người bạn cũ trong hộp thư. |
| 821324 | HSK 3 | `夫妻` | `example_zh` | 他们夫妻俩互相体谅，日子过得特别和睦。 | 李老师他们夫妻两个人都非常热情，很愿意帮助学生。 |
| 821324 | HSK 3 | `夫妻` | `example_pinyin` | Tāmen fūqī liǎ hùxiāng tǐliàng, rìzi guò de tèbié hémù. | Lǐ lǎoshī tāmen fūqī liǎng gè rén dōu fēicháng rèqíng, hěn yuànyì bāngzhù xuéshēng. |
| 821324 | HSK 3 | `夫妻` | `example_vi` | Hai vợ chồng họ biết cảm thông cho nhau nên cuộc sống rất êm ấm. | Hai vợ chồng cô Lý đều rất nhiệt tình, rất sẵn lòng giúp đỡ học sinh. |
| 821325 | HSK 3 | `服务` | `example_zh` | 这家社区书店热情为读者服务，还提供免费热水和安静的阅读座位。 | 这家酒店的服务特别好，客人们都非常满意。 |
| 821325 | HSK 3 | `服务` | `example_pinyin` | Zhè jiā shèqū shūdiàn rèqíng wèi dúzhě fúwù, hái tígōng miǎnfèi rèshuǐ hé ānjìng de yuèdú zuòwèi. | Zhè jiā jiǔdiàn de fúwù tèbié hǎo, kèrénmen dōu fēicháng mǎnyì. |
| 821325 | HSK 3 | `服务` | `example_vi` | Hiệu sách cộng đồng này phục vụ bạn đọc rất nhiệt tình, còn cung cấp nước nóng miễn phí và chỗ đọc yên tĩnh. | Dịch vụ của khách sạn này đặc biệt tốt, các vị khách ai cũng rất hài lòng. |
| 821327 | HSK 3 | `复习` | `example_zh` | 每天睡前花十五分钟复习当天学过的新词效果最好。 | 每天晚上我都认真复习今天学过的汉字和句子。 |
| 821327 | HSK 3 | `复习` | `example_pinyin` | Měitiān shuìqián huā shíwǔ fēnzhōng fùxí dāngtiān xuéguò de xīncí xiàoguǒ zuìhǎo. | Měitiān wǎnshang wǒ dōu rènzhēn fùxí jīntiān xuéguò de Hànzì hé jùzi. |
| 821327 | HSK 3 | `复习` | `example_vi` | Mỗi tối trước khi ngủ dành mười lăm phút ôn từ mới học trong ngày là hiệu quả nhất. | Mỗi tối tôi đều ôn tập kỹ chữ Hán và câu đã học trong ngày hôm nay. |
| 821329 | HSK 3 | `干净` | `example_zh` | 房间打扫得窗明几净，地面一尘不染，非常干净。 | 房间已经打扫得非常干净了，我们坐下喝一点儿茶吧。 |
| 821329 | HSK 3 | `干净` | `example_pinyin` | Fángjiān dǎsǎo de chuāngmíng-jījìng, dìmiàn yìchén-bùrǎn, fēicháng gānjìng. | Fángjiān yǐjīng dǎsǎo de fēicháng gānjìng le, wǒmen zuòxià hē yìdiǎnr chá ba. |
| 821329 | HSK 3 | `干净` | `example_vi` | Căn phòng được dọn dẹp cửa kính sáng bóng, sàn nhà không hạt bụi, vô cùng sạch sẽ. | Căn phòng đã được dọn dẹp rất sạch sẽ rồi, tụi mình ngồi xuống uống một chút trà đi. |
| 821330 | HSK 3 | `感到` | `example_zh` | 得到陌生朋友的热心指路，他心里感到十分温暖。 | 看到朋友写来的信，她心里感到非常高兴。 |
| 821330 | HSK 3 | `感到` | `example_pinyin` | Dédào mòshēng péngyou de rèxīn zhǐlù, tā xīn lǐ gǎndào shífēn wēnnuǎn. | Kàndào péngyou xiělái de xìn, tā xīn lǐ gǎndào fēicháng gāoxìng. |
| 821330 | HSK 3 | `感到` | `example_vi` | Nhận được sự chỉ đường tận tình của người bạn xa lạ, lòng anh ấy thấy rất ấm áp. | Đọc thấy bức thư bạn gửi tới, trong lòng cô ấy cảm thấy vô cùng vui mừng. |
| 821331 | HSK 3 | `干` | `example_zh` | 小李干起工作来既认真又有条理，大家都愿意跟他合作。 | 今天下午没有课，你们打算去外面干什么呢？ |
| 821331 | HSK 3 | `干` | `example_pinyin` | Xiǎo Lǐ gànqǐ gōngzuò lái jì rènzhēn yòu yǒu tiáolǐ, dàjiā dōu yuànyì gēn tā hézuò. | Jīntiān xiàwǔ méiyǒu kè, nǐmen dǎsuàn qù wàimiàn gàn shénme ne? |
| 821331 | HSK 3 | `干` | `example_vi` | Tiểu Lý bắt tay vào làm việc vừa chăm chỉ vừa ngăn nắp nên ai cũng thích hợp tác. | Chiều nay không có tiết học, các bạn định ra ngoài làm gì thế? |
| 821332 | HSK 3 | `刚` | `example_zh` | 姐姐去年刚大学毕业，今年就适应了新工作。 | 姐姐去年刚来这家公司工作，现在已经习惯了。 |
| 821332 | HSK 3 | `刚` | `example_pinyin` | Jiějie qùnián gāng dàxué bìyè, jīnnián jiù shìyìng le xīn gōngzuò. | Jiějie qùnián gāng lái zhè jiā gōngsī gōngzuò, xiànzài yǐjīng xíguàn le. |
| 821332 | HSK 3 | `刚` | `example_vi` | Chị gái năm ngoái vừa mới tốt nghiệp đại học, năm nay đã quen với công việc mới rồi. | Chị gái năm ngoái vừa mới tới công ty này làm việc, giờ đã quen rồi. |
| 821333 | HSK 3 | `刚才` | `example_zh` | 刚才外面好像有人敲门，你快去门口看看是谁。 | 刚才外面好像有人在叫你的名字，你快去门口看看吧。 |
| 821333 | HSK 3 | `刚才` | `example_pinyin` | Gāngcái wàimiàn hǎoxiàng yǒu rén qiāomén, nǐ kuài qù ménkǒu kànkan shì shéi. | Gāngcái wàimiàn hǎoxiàng yǒu rén zài jiào nǐ de míngzi, nǐ kuài qù ménkǒu kànkan ba. |
| 821333 | HSK 3 | `刚才` | `example_vi` | Lúc nãy ngoài cửa hình như có người gõ cửa, bạn ra xem là ai đi. | Lúc nãy ngoài cửa hình như có người gọi tên bạn đấy, mau ra cổng xem thử đi. |
| 821335 | HSK 3 | `高铁` | `example_zh` | 坐高铁从北京去上海只需要四个多小时，非常准点。 | 坐高铁从北京去上海只需要四个多小时，非常方便。 |
| 821335 | HSK 3 | `高铁` | `example_pinyin` | Zuò gāotiě cóng Běijīng qù Shànghǎi zhǐ xūyào sì gè duō xiǎoshí, fēicháng zhǔndiǎn. | Zuò gāotiě cóng Běijīng qù Shànghǎi zhǐ xūyào sì gè duō xiǎoshí, fēicháng fāngbiàn. |
| 821335 | HSK 3 | `高铁` | `example_vi` | Đi tàu cao tốc từ Bắc Kinh tới Thượng Hải chỉ mất hơn bốn tiếng và rất đúng giờ. | Đi tàu cao tốc từ Bắc Kinh tới Thượng Hải chỉ mất hơn bốn tiếng, rất thuận tiện. |
| 821336 | HSK 3 | `工作日` | `example_zh` | 银行周末不办理对公业务，您需要工作日再来一趟。 | 工作日的时候，我爸爸早上七点就出门去上班了。 |
| 821336 | HSK 3 | `工作日` | `example_pinyin` | Yínháng zhōumò bú bànlǐ duìgōng yèwù, nín xūyào gōngzuòrì zài lái yí tàng. | Gōngzuòrì de shíhou, wǒ bàba zǎoshang qī diǎn jiù chūmén qù shàngbān le. |
| 821336 | HSK 3 | `工作日` | `example_vi` | Ngân hàng cuối tuần không giải quyết giao dịch doanh nghiệp, anh cần quay lại vào ngày làm việc. | Vào các ngày làm việc trong tuần, bảy giờ sáng bố tôi đã ra khỏi nhà đi làm rồi. |
| 821337 | HSK 3 | `公园` | `example_zh` | 每天清晨都有很多附近居民在公园里散步打拳。 | 周末天气晴的时候，公园里有很多老人和小孩儿在玩。 |
| 821337 | HSK 3 | `公园` | `example_pinyin` | Měitiān qīngchén dōu yǒu hěn duō fùjìn jūmín zài gōngyuán lǐ sànbù dǎquán. | Zhōumò tiānqì qíng de shíhou, gōngyuán lǐ yǒu hěn duō lǎorén hé xiǎoháir zài wán. |
| 821337 | HSK 3 | `公园` | `example_vi` | Sáng sớm nào cũng có nhiều người dân gần đây đi dạo và tập võ trong công viên. | Cuối tuần khi trời nắng đẹp, trong công viên có rất nhiều người già và trẻ nhỏ vui chơi. |
| 821338 | HSK 3 | `故事` | `example_zh` | 这本书通过十二个小故事讲解了常见汉字的来历。 | 这本书里有很多有意思的中国故事，我每天看两页。 |
| 821338 | HSK 3 | `故事` | `example_pinyin` | Zhè běn shū tōngguò shí'èr gè xiǎo gùshi jiǎngjiě le chángjiàn Hànzì de láilì. | Zhè běn shū lǐ yǒu hěn duō yǒu yìsi de Zhōngguó gùshi, wǒ měitiān kàn liǎng yè. |
| 821338 | HSK 3 | `故事` | `example_vi` | Cuốn sách này thông qua mười hai câu chuyện nhỏ giải thích nguồn gốc chữ Hán thường gặp. | Trong cuốn sách này có nhiều câu chuyện Trung Quốc thú vị, ngày nào mình cũng đọc hai trang. |
| 821339 | HSK 3 | `刮` | `example_zh` | 今天早上忽然刮起了大风，把院子里的落叶吹得满地都是。 | 今天外面刮起大风了，快把屋子的门关上吧。 |
| 821339 | HSK 3 | `刮` | `example_pinyin` | Jīntiān zǎoshang hūrán guāqǐ le dàfēng, bǎ yuànzi lǐ de luòyè chuī de mǎndì dōu shì. | Jīntiān wàimiàn guāqǐ dàfēng le, kuài bǎ wūzi de mén guānshàng ba. |
| 821339 | HSK 3 | `刮` | `example_vi` | Sáng nay bỗng nhiên nổi cơn gió lớn, thổi lá rụng khắp mặt sân. | Hôm nay bên ngoài nổi gió to rồi, mau đóng cửa căn phòng lại nhé. |
| 821340 | HSK 3 | `关` | `example_zh` | 晚上睡觉前请确认所有煤气阀门和窗户都已经关紧。 | 离开教室以前，别忘了把灯和空调都关上。 |
| 821340 | HSK 3 | `关` | `example_pinyin` | Wǎnshang shuìjiào qián qǐng quèrèn suǒyǒu méiqì fámén hé chuānghu dōu yǐjīng guānjǐn. | Líkāi jiàoshì yǐqián, bié wàng le bǎ dēng hé kōngtiáo dōu guānshàng. |
| 821340 | HSK 3 | `关` | `example_vi` | Tối trước khi đi ngủ hãy kiểm tra xem van ga và cửa sổ đều đã khóa kín chưa. | Trước khi rời khỏi phòng học, đừng quên tắt hết đèn và điều hòa nhé. |
| 821341 | HSK 3 | `关机` | `example_zh` | 在飞机起飞和降落期间，需要按提示将手机调为飞行模式或关机。 | 在医院检查身体或开会时，最好先让手机关机。 |
| 821341 | HSK 3 | `关机` | `example_pinyin` | Zài fēijī qǐfēi hé jiàngluò qījiān, xūyào àn tíshì jiāng shǒujī tiáowéi fēixíng móshì huò guānjī. | Zài yīyuàn jiǎnchá shēntǐ huò kāihuì shí, zuìhǎo xiān ràng shǒujī guānjī. |
| 821341 | HSK 3 | `关机` | `example_vi` | Trong lúc máy bay cất hạ cánh cần bật chế độ máy bay hoặc tắt nguồn điện thoại. | Khi khám bệnh ở bệnh viện hoặc họp hành, tốt nhất nên tắt nguồn điện thoại trước. |
| 821342 | HSK 3 | `关系` | `example_zh` | 他和大学室友们的关系至今都非常亲密。 | 他们两个人的关系非常好，总是一块儿吃午饭。 |
| 821342 | HSK 3 | `关系` | `example_pinyin` | Tā hé dàxué shìyǒumen de guānxì zhìjīn dōu fēicháng qīnmì. | Tāmen liǎng gè rén de guānxì fēicháng hǎo, zǒngshì yíkuàir chī wǔfàn. |
| 821342 | HSK 3 | `关系` | `example_vi` | Quan hệ giữa cậu ấy và các bạn cùng phòng đại học đến nay vẫn rất gắn bó. | Quan hệ của hai người họ rất tốt, lúc nào cũng ăn trưa cùng nhau. |
| 821343 | HSK 3 | `关心` | `example_zh` | 父母远在老家，却依然天天打电话关心我们的饮食起居。 | 王老师不但教我们学汉语，而且很关心我们的生活。 |
| 821343 | HSK 3 | `关心` | `example_pinyin` | Fùmǔ yuǎn zài lǎojiā, què yīrán tiāntiān dǎ diànhuà guānxīn wǒmen de yǐnshí qǐjū. | Wáng lǎoshī búdàn jiāo wǒmen xué Hànyǔ, érqiě hěn guānxīn wǒmen de shēnghuó. |
| 821343 | HSK 3 | `关心` | `example_vi` | Bố mẹ ở xa dưới quê nhưng ngày nào cũng gọi điện hỏi han từng bữa ăn giấc ngủ. | Thầy Vương không chỉ dạy chúng tôi học tiếng Hán mà còn rất quan tâm đến cuộc sống của chúng tôi. |
| 821344 | HSK 3 | `关于` | `example_zh` | 关于下周户外考察的详细通知已经发在班级网站上了。 | 关于明天什么时候出发，大家等一下再一起问一问经理吧。 |
| 821344 | HSK 3 | `关于` | `example_pinyin` | Guānyú xià zhōu hùwài kǎochá de xiángxì tōngzhī yǐjīng fā zài bānjí wǎngzhàn shàng le. | Guānyú míngtiān shénme shíhou chūfā, dàjiā děng yíxià zài yìqǐ wèn yi wèn jīnglǐ ba. |
| 821344 | HSK 3 | `关于` | `example_vi` | Thông báo chi tiết về chuyến khảo sát thực tế tuần tới đã đăng lên trang web của lớp. | Về việc ngày mai mấy giờ xuất phát, lát nữa mọi người cùng hỏi giám đốc nhé. |
| 821345 | HSK 3 | `关注` | `example_zh` | 最近大家都很关注低碳环保和新能源出行的变化。 | 大家最近都非常关注这个城市的天气变化和旅游新闻。 |
| 821345 | HSK 3 | `关注` | `example_pinyin` | Zuìjìn dàjiā dōu hěn guānzhù dītàn huánbǎo hé xīn néngyuán chūxíng de biànhuà. | Dàjiā zuìjìn dōu fēicháng guānzhù zhège chéngshì de tiānqì biànhuà hé lǚyóu xīnwén. |
| 821345 | HSK 3 | `关注` | `example_vi` | Gần đây mọi người đều rất quan tâm đến sống xanh và xu hướng đi lại năng lượng sạch. | Gần đây mọi người đều rất quan tâm đến sự thay đổi thời tiết và tin tức du lịch của thành phố này. |
| 821346 | HSK 3 | `国家` | `example_zh` | 每个国家都有值得尊重和了解的传统礼仪和风俗。 | 我们学校有来自很多不同国家的留学生。 |
| 821346 | HSK 3 | `国家` | `example_pinyin` | Měi gè guójiā dōu yǒu zhídé zūnzhòng hé liǎojiě de chuántǒng lǐyí hé fēngsú. | Wǒmen xuéxiào yǒu láizì hěn duō bù tóng guójiā de liúxuéshēng. |
| 821346 | HSK 3 | `国家` | `example_vi` | Mỗi quốc gia đều có phong tục và lễ nghi truyền thống đáng được tôn trọng và tìm hiểu. | Trường chúng tôi có lưu học sinh đến từ rất nhiều quốc gia khác nhau. |
| 821347 | HSK 3 | `过节` | `example_zh` | 一到过节的时候，商场里总是人山人海，热闹非凡。 | 今年过节的时候，我们一家人打算去北方看雪。 |
| 821347 | HSK 3 | `过节` | `example_pinyin` | Yí dào guòjié de shíhou, shāngchǎng lǐ zǒngshì rénshān-rénhǎi, rènao fēifán. | Jīnnián guòjié de shíhou, wǒmen yì jiā rén dǎsuàn qù běifāng kàn xuě. |
| 821347 | HSK 3 | `过节` | `example_vi` | Hễ đến dịp lễ tết là trung tâm thương mại lúc nào cũng đông nghịt, nhộn nhịp tưng bừng. | Dịp lễ năm nay, cả gia đình tôi dự định đi miền Bắc ngắm tuyết. |
| 821348 | HSK 3 | `过去` | `example_zh` | 记住过去的教训很重要，更重要的是把握好现在和将来。 | 过去这里的路很少，现在马路和地铁都很方便了。 |
| 821348 | HSK 3 | `过去` | `example_pinyin` | Jìzhù guòqù de jiàoxun hěn zhòngyào, gèng zhòngyào de shì bǎwòhǎo xiànzài hé jiānglái. | Guòqù zhèlǐ de lù hěn shǎo, xiànzài mǎlù hé dìtiě dōu hěn fāngbiàn le. |
| 821348 | HSK 3 | `过去` | `example_vi` | Ghi nhớ bài học quá khứ rất quan trọng, nhưng quan trọng hơn là nắm chắc hiện tại và tương lai. | Trước đây ở đây ít đường lắm, bây giờ đường lớn và tàu điện ngầm đều rất thuận tiện rồi. |
| 821349 | HSK 3 | `海` | `example_zh` | 站在海边吹着海风，听着海浪声，一切烦恼都忘了。 | 我非常想去海边看大海和天上白色的鸟。 |
| 821349 | HSK 3 | `海` | `example_pinyin` | Zhàn zài hǎibiān chuīzhe hǎifēng, tīngzhe hǎilàngshēng, yíqiè fánnǎo dōu wàng le. | Wǒ fēicháng xiǎng qù hǎibiān kàn dàhǎi hé tiān shàng báisè de niǎo. |
| 821349 | HSK 3 | `海` | `example_vi` | Đứng bên bờ biển hóng gió, nghe tiếng sóng vỗ, mọi phiền muộn đều tan biến. | Tôi rất muốn ra bờ biển ngắm biển lớn và những chú chim trắng trên trời. |
| 821350 | HSK 3 | `好多` | `example_zh` | 假期里我们去博物馆拍了好多既有意思又有纪念意义的照片。 | 妈妈从超市买来了好多新鲜的水果和饮料。 |
| 821350 | HSK 3 | `好多` | `example_pinyin` | Jiàqī lǐ wǒmen qù bówùguǎn pāi le hǎoduō jì yǒu yìsi yòu yǒu jìniàn yìyì de zhàopiàn. | Māma cóng chāoshì mǎilái le hǎoduō xīnxiān de shuǐguǒ hé yǐnliào. |
| 821350 | HSK 3 | `好多` | `example_vi` | Trong kỳ nghỉ tụi mình đi bảo tàng chụp rất nhiều bức ảnh vừa thú vị vừa ý nghĩa. | Mẹ mua ở siêu thị về rất nhiều trái cây tươi và đồ uống. |
| 821351 | HSK 3 | `好久` | `example_zh` | 好久没见老同学了，这个周末真想找大家聚一聚。 | 我们好久没有见面了，这个星期天一块儿出来喝茶聊天儿吧。 |
| 821351 | HSK 3 | `好久` | `example_pinyin` | Hǎojiǔ méi jiàn lǎo tóngxué le, zhège zhōumò zhēn xiǎng zhǎo dàjiā jù yi jù. | Wǒmen hǎojiǔ méiyǒu jiànmiàn le, zhège xīngqītiān yíkuàir chūlái hē chá liáotiānr ba. |
| 821351 | HSK 3 | `好久` | `example_vi` | Lâu lắm không gặp bạn học cũ rồi, cuối tuần này thật muốn hẹn mọi người tụ họp một bữa. | Lâu lắm rồi tụi mình chưa gặp mặt, Chủ nhật này cùng ra ngoài uống trà trò chuyện nhé. |
| 821352 | HSK 3 | `好像` | `example_zh` | 他好像忘记了今天下午有集体排练的事，快给他发个信息提醒一下。 | 现在外面的风越刮越大，看来今天下午好像要下大雨了。 |
| 821352 | HSK 3 | `好像` | `example_pinyin` | Tā hǎoxiàng wàngjì le jīntiān xiàwǔ yǒu jítǐ páiliàn de shì, kuài gěi tā fā gè xìnxī tíxǐng yíxià. | Xiànzài wàimiàn de fēng yuè guā yuè dà, kànlái jīntiān xiàwǔ hǎoxiàng yào xià dàyǔ le. |
| 821352 | HSK 3 | `好像` | `example_vi` | Cậu ấy hình như quên mất chiều nay có buổi tập chung, mau nhắn tin nhắc cậu ấy đi. | Bây giờ bên ngoài gió thổi càng lúc càng to, xem ra chiều nay hình như sắp mưa lớn rồi. |
| 821354 | HSK 3 | `合适` | `example_zh` | 这条裤子大小非常合适，不用再改了。 | 这条黄色的裤子大小非常合适，我不用换别的了。 |
| 821354 | HSK 3 | `合适` | `example_pinyin` | Zhè tiáo kùzi dàxiǎo fēicháng héshì, búyòng zài gǎi le. | Zhè tiáo huángsè de kùzi dàxiǎo fēicháng héshì, wǒ búyòng huàn biéde le. |
| 821354 | HSK 3 | `合适` | `example_vi` | Chiếc quần này kích cỡ vừa vặn lắm rồi, không cần sửa nữa. | Chiếc quần màu vàng này kích cỡ rất vừa vặn, mình không cần đổi cái khác nữa đâu. |
| 821355 | HSK 3 | `河` | `example_zh` | 这条清亮的小河穿过村子一直流向大海。 | 我们学校旁边有一条干净的小河，河边有很多绿色的小草。 |
| 821355 | HSK 3 | `河` | `example_pinyin` | Zhè tiáo qīngliàng de xiǎohé chuānguò cūnzi yìzhí liúxiàng dàhǎi. | Wǒmen xuéxiào pángbiān yǒu yì tiáo gānjìng de xiǎohé, hébiān yǒu hěn duō lǜsè de xiǎocǎo. |
| 821355 | HSK 3 | `河` | `example_vi` | Con sông nhỏ trong vắt này chảy xuyên qua ngôi làng hướng thẳng ra biển. | Bên cạnh trường chúng tôi có một con sông nhỏ sạch sẽ, ven sông có nhiều thảm cỏ xanh. |
| 821356 | HSK 3 | `黑板` | `example_zh` | 老师在黑板上用红笔写出这个字的偏旁部首。 | 老师每天上课都用黑板写出我们应该记住的常用汉字。 |
| 821356 | HSK 3 | `黑板` | `example_pinyin` | Lǎoshī zài hēibǎn shàng yòng hóngbǐ xiěchū zhège zì de piānpáng bùshǒu. | Lǎoshī měitiān shàngkè dōu yòng hēibǎn xiěchū wǒmen yīnggāi jìzhù de cháng yòng Hànzì. |
| 821356 | HSK 3 | `黑板` | `example_vi` | Thầy giáo dùng phấn đỏ viết bộ thủ của chữ Hán này lên bảng đen. | Thầy giáo ngày nào lên lớp cũng viết lên bảng đen những chữ Hán thường dùng mà chúng tôi cần nhớ. |
| 821357 | HSK 3 | `红绿灯` | `example_zh` | 不管是行人还是司机，经过红绿灯时都要严格遵守规则。 | 过马路时大家一定先看清楚红绿灯，一定要注意安全。 |
| 821357 | HSK 3 | `红绿灯` | `example_pinyin` | Bùguǎn shì xíngrén háishi sījī, jīngguò hóng-lǜdēng shí dōu yào yángé zūnshǒu guīzé. | Guò mǎlù shí dàjiā yídìng xiān kàn qīngchu hónglǜdēng, yídìng yào zhùyì ānquán. |
| 821357 | HSK 3 | `红绿灯` | `example_vi` | Dù là người đi bộ hay tài xế, khi qua đèn giao thông đều phải tuân thủ luật lệ. | Khi sang đường mọi người nhất định phải nhìn rõ đèn giao thông trước, nhớ chú ý an toàn. |
| 821358 | HSK 3 | `后来` | `example_zh` | 起初大家觉得发音难，后来天天练习就顺口多了。 | 刚来中国时我听不懂大家说的话，后来多练习就明白了。 |
| 821358 | HSK 3 | `后来` | `example_pinyin` | Qǐchū dàjiā juéde fāyīn nán, hòulái tiāntiān liànxí jiù shùnkǒu duō le. | Gāng lái Zhōngguó shí wǒ tīng bù dǒng dàjiā shuō de huà, hòulái duō liànxí jiù míngbai le. |
| 821358 | HSK 3 | `后来` | `example_vi` | Ban đầu mọi người thấy phát âm khó, về sau luyện hằng ngày nên trôi chảy hơn hẳn. | Lúc mới sang Trung Quốc tôi nghe không hiểu mọi người nói gì, sau này luyện nhiều rồi hiểu ngay. |
| 821359 | HSK 3 | `后年` | `example_zh` | 这所中学的新校区预计后年秋天正式投入使用。 | 弟弟去年开始上初中，后年他就要考高中了。 |
| 821359 | HSK 3 | `后年` | `example_pinyin` | Zhè suǒ zhōngxué de xīn xiàoqū yùjì hòunián qiūtiān zhèngshì tóurù shǐyòng. | Dìdi qùnián kāishǐ shàng chūzhōng, hòunián tā jiù yào kǎo gāozhōng le. |
| 821359 | HSK 3 | `后年` | `example_vi` | Cơ sở mới của trường trung học này dự kiến mùa thu hai năm nữa sẽ chính thức hoạt động. | Em trai năm ngoái bắt đầu học cấp hai, hai năm nữa em ấy sẽ thi vào cấp ba. |
| 821360 | HSK 3 | `后天` | `example_zh` | 后天早上八点要乘飞机，今晚先把箱子整理好吧。 | 明天和后天爸爸要坐高铁去上海开一个重要会议。 |
| 821360 | HSK 3 | `后天` | `example_pinyin` | Hòutiān zǎoshang bā diǎn yào chéng fēijī, jīnwǎn xiān bǎ xiāngzi zhěnglǐ hǎo ba. | Míngtiān hé hòutiān bàba yào zuò gāotiě qù Shànghǎi kāi yí gè zhòngyào huìyì. |
| 821360 | HSK 3 | `后天` | `example_vi` | Tám giờ sáng ngày kia phải lên máy bay rồi, tối nay xếp gọn vali trước đi nhé. | Ngày mai và ngày kia bố phải đi tàu cao tốc tới Thượng Hải họp một cuộc họp quan trọng. |
| 821361 | HSK 3 | `花园` | `example_zh` | 社区后面的小花园里种着月季花和桂花树。 | 我们小区中间有一个漂亮的小花园，老人喜欢在那里聊天儿。 |
| 821361 | HSK 3 | `花园` | `example_pinyin` | Shèqū hòumiàn de xiǎo huāyuán lǐ zhòngzhe yuèjìhuā hé guìhuāshù. | Wǒmen xiǎoqū zhōngjiān yǒu yí gè piàoliang de xiǎo huāyuán, lǎorén xǐhuan zài nàlǐ liáotiānr. |
| 821361 | HSK 3 | `花园` | `example_vi` | Trong vườn hoa nhỏ phía sau khu dân cư có trồng hoa hồng và cây hoa quế. | Ở giữa khu dân cư chúng tôi có một vườn hoa nhỏ xinh đẹp, các cụ già thích trò chuyện ở đó. |
| 821362 | HSK 3 | `画家` | `example_zh` | 这位老画家擅长画水墨山水，作品在国内外都很有名。 | 那位穿黑色大衣的先生是一位很有名的中国画家。 |
| 821362 | HSK 3 | `画家` | `example_pinyin` | Zhè wèi lǎo huàjiā shàncháng huà shuǐmò shānshuǐ, zuòpǐn zài guónèiwài dōu hěn yǒumíng. | Nà wèi chuān hēisè dàyī de xiānsheng shì yí wèi hěn yǒumíng de Zhōngguó huàjiā. |
| 821362 | HSK 3 | `画家` | `example_vi` | Vị họa sĩ cao tuổi này giỏi vẽ tranh thủy mặc sơn thủy, tác phẩm rất nổi tiếng trong và ngoài nước. | Vị tiên sinh mặc áo khoác đen kia là một họa sĩ Trung Quốc rất nổi tiếng. |
| 821363 | HSK 3 | `黄色` | `example_zh` | 秋天街道两旁落满黄色的银杏叶，十分好看。 | 秋天的时候，很多树都变成黄色的了，特别好看。 |
| 821363 | HSK 3 | `黄色` | `example_pinyin` | Qiūtiān jiēdào liǎng páng luòmǎn huángsè de yínxìngyè, shífēn hǎokàn. | Qiūtiān de shíhou, hěn duō shù dōu biànchéng huángsè de le, tèbié hǎokàn. |
| 821363 | HSK 3 | `黄色` | `example_vi` | Mùa thu hai bên đường phủ đầy lá ngân hạnh màu vàng trông thật đẹp mắt. | Vào mùa thu, nhiều cây cối chuyển sang màu vàng, trông cực kỳ đẹp mắt. |
| 821364 | HSK 3 | `会` | `example_zh` | 下午两点半有一个讨论下季度计划的小会，请你准时参加。 | 下午三点半在办公室里有一个会，请大家不要迟到。 |
| 821364 | HSK 3 | `会` | `example_pinyin` | Xiàwǔ liǎng diǎn bàn yǒu yí gè tǎolùn xià jìdù jìhuà de xiǎohuì, qǐng nǐ zhǔnshí cānjiā. | Xiàwǔ sān diǎn bàn zài bàngōngshì lǐ yǒu yí gè huì, qǐng dàjiā búyào chídào. |
| 821364 | HSK 3 | `会` | `example_vi` | Hai giờ rưỡi chiều có cuộc họp nhỏ bàn kế hoạch quý tới, mời bạn tham gia đúng giờ. | Ba giờ rưỡi chiều trong văn phòng có một cuộc họp, mời mọi người đừng đến muộn. |
| 821365 | HSK 3 | `会议` | `example_zh` | 这场重要会议持续了整整两个小时才顺利结束。 | 这次重要会议一直开到晚上六点才结束。 |
| 821365 | HSK 3 | `会议` | `example_pinyin` | Zhè chǎng zhòngyào huìyì chíxù le zhěngzhěng liǎng gè xiǎoshí cái shùnlì jiéshù. | Zhè cì zhòngyào huìyì yìzhí kāidào wǎnshang liù diǎn cái jiéshù. |
| 821365 | HSK 3 | `会议` | `example_vi` | Cuộc họp quan trọng này kéo dài suốt hai tiếng đồng hồ mới kết thúc thuận lợi. | Cuộc họp quan trọng lần này kéo dài mãi tới sáu giờ tối mới kết thúc. |
| 821366 | HSK 3 | `或` | `example_zh` | 周末你可以通过电话或邮件联系客服咨询办理流程。 | 如果有不认识的汉字，你可以查词典或手机，也可以问老师。 |
| 821366 | HSK 3 | `或` | `example_pinyin` | Zhōumò nǐ kěyǐ tōngguò diànhuà huò yóujiàn liánxì kèfú zīxún bànlǐ liúchéng. | Rúguǒ yǒu bú rènshi de Hànzì, nǐ kěyǐ chá cídiǎn huò shǒujī, yě kěyǐ wèn lǎoshī. |
| 821366 | HSK 3 | `或` | `example_vi` | Cuối tuần bạn có thể liên hệ qua điện thoại hoặc email để hỏi quy trình thủ tục. | Nếu có chữ Hán nào chưa biết, bạn có thể tra từ điển hoặc điện thoại, cũng có thể hỏi thầy cô. |
| 821368 | HSK 3 | `几乎` | `example_zh` | 全校几乎所有的班级都报名参加了今年的秋季运动会。 | 我们班几乎每个同学都参加了今年的学校运动会。 |
| 821368 | HSK 3 | `几乎` | `example_pinyin` | Quánxiào jīhū suǒyǒu de bānjí dōu bàomíng cānjiā le jīnnián de qiūjì yùndònghuì. | Wǒmen bān jīhū měi gè tóngxué dōu cānjiā le jīnnián de xuéxiào yùndònghuì. |
| 821368 | HSK 3 | `几乎` | `example_vi` | Gần như tất cả các lớp toàn trường đều đăng ký tham gia hội thao mùa thu năm nay. | Gần như bạn học nào trong lớp chúng tôi cũng tham gia hội thao của trường năm nay. |
| 821369 | HSK 3 | `机会` | `example_zh` | 这次出国交换实习是一次非常难得的学习机会。 | 明年能去中国留学，对我来说是一次非常重要的学习机会。 |
| 821369 | HSK 3 | `机会` | `example_pinyin` | Zhè cì chūguó jiāohuàn shíxí shì yí cì fēicháng nándé de xuéxí jīhuì. | Míngnián néng qù Zhōngguó liúxué, duì wǒ láishuō shì yí cì fēicháng zhòngyào de xuéxí jīhuì. |
| 821369 | HSK 3 | `机会` | `example_vi` | Chuyến thực tập trao đổi ở nước ngoài lần này là cơ hội học tập rất hiếm có. | Sang năm được đi Trung Quốc du học, đối với tôi là một cơ hội học tập vô cùng quan trọng. |
| 821370 | HSK 3 | `鸡` | `example_zh` | 奶奶在乡下院子里养了十几只下蛋的母鸡。 | 奶奶在家里养了十几只白色的鸡，每天早上都有新鲜鸡蛋吃。 |
| 821370 | HSK 3 | `鸡` | `example_pinyin` | Nǎinai zài xiāngxià yuànzi lǐ yǎng le shíjǐ zhī xiàdàn de mǔjī. | Nǎinai zài jiālǐ yǎng le shíjǐ zhī báisè de jī, měitiān zǎoshang dōu yǒu xīnxiān jīdàn chī. |
| 821370 | HSK 3 | `鸡` | `example_vi` | Bà nội ở quê nuôi hơn chục con gà mái đẻ trứng trong sân. | Bà nội nuôi hơn chục con gà trắng ở nhà, sáng nào cũng có trứng gà tươi để ăn. |
| 821371 | HSK 3 | `极` | `example_zh` | 站在山顶吹着凉风俯瞰云海，景色真是美极了！ | 今天在动物园看到的大熊猫真是可爱极了！ |
| 821371 | HSK 3 | `极` | `example_pinyin` | Zhàn zài shāndǐng chuīzhe liángfēng fǔkàn yúnhǎi, jǐngsè zhēnshì měi jí le! | Jīntiān zài dòngwùyuán kàndào de dàxióngmāo zhēnshì kě'ài jí le! |
| 821371 | HSK 3 | `极` | `example_vi` | Đứng trên đỉnh núi đón gió mát ngắm biển mây, khung cảnh thật đẹp hết sảy! | Chú gấu trúc lớn hôm nay xem ở sở thú thật sự đáng yêu cực kỳ! |
| 821372 | HSK 3 | `急` | `example_zh` | 离开演还有三十分钟，大家不用急，坐地铁两站就到了。 | 现在离开车还有半个小时呢，大家不用急，慢慢走过去就行。 |
| 821372 | HSK 3 | `急` | `example_pinyin` | Lí kāiyǎn hái yǒu sānshí fēnzhōng, dàjiā búyòng jí, zuò dìtiě liǎng zhàn jiù dào le. | Xiànzài lí kāichē hái yǒu bàn gè xiǎoshí ne, dàjiā búyòng jí, mànmàn zǒu guòqù jiù xíng. |
| 821372 | HSK 3 | `急` | `example_vi` | Còn ba mươi phút nữa mới mở màn, mọi người đừng vội, đi tàu điện hai bến là tới. | Bây giờ còn tận nửa tiếng nữa xe mới chạy mà, mọi người đừng vội, cứ từ từ đi sang là được. |
| 821373 | HSK 3 | `记` | `example_zh` | 好记性不如烂笔头，重要的安排还是顺手记在手机里保险。 | 好多人认为用笔记本把新学的词记下来，就会更容易记得。 |
| 821373 | HSK 3 | `记` | `example_pinyin` | Hǎo jìxing bùrú làn bǐtóu, zhòngyào de ānpái háishi shùnshǒu jì zài shǒujī lǐ bǎoxiǎn. | Hǎoduō rén rènwéi yòng bǐjìběn bǎ xīn xué de cí jì xiàlái, jiù huì gèng róngyì jìde. |
| 821373 | HSK 3 | `记` | `example_vi` | Trí nhớ tốt không bằng đầu bút cùn, lịch trình quan trọng cứ ghi vào điện thoại cho chắc. | Rất nhiều người cho rằng dùng sổ tay ghi chép lại từ mới học thì sẽ càng dễ nhớ hơn. |
| 821374 | HSK 3 | `季` | `example_zh` | 雨季到来前，社区工作人员提前清理了排水道。 | 四季里我最喜欢的季是秋天，因为不冷也不热。 |
| 821374 | HSK 3 | `季` | `example_pinyin` | Yǔjì dàolái qián, shèqū gōngzuò rényuán tíqián qīnglǐ le páishuǐdào. | Sìjì lǐ wǒ zuì xǐhuan de jì shì qiūtiān, yīnwèi bù lěng yě bú rè. |
| 821374 | HSK 3 | `季` | `example_vi` | Trước khi mùa mưa đến, nhân viên khu dân cư đã khơi thông sẵn đường thoát nước. | Trong bốn mùa, mùa tôi thích nhất là mùa thu vì trời không lạnh cũng chẳng nóng. |
| 821375 | HSK 3 | `季节` | `example_zh` | 更换季节的时候昼夜温差大，最容易感冒发烧。 | 一年有四个季节：春天、夏天、秋天和冬天。 |
| 821375 | HSK 3 | `季节` | `example_pinyin` | Gēnghuàn jìjié de shíhou zhòuyè wēnchā dà, zuì róngyì gǎnmào fāshāo. | Yì nián yǒu sì gè jìjié: chūntiān, xiàtiān, qiūtiān hé dōngtiān. |
| 821375 | HSK 3 | `季节` | `example_vi` | Vào lúc chuyển mùa chênh lệch nhiệt độ ngày đêm lớn, dễ bị cảm sốt nhất. | Một năm có bốn mùa: mùa xuân, mùa hạ, mùa thu và mùa đông. |
| 821376 | HSK 3 | `加` | `example_zh` | 这杯柠檬水太酸了，稍微加一点儿蜂蜜吧。 | 夏天很热的时候，妈妈喜欢在红茶里面加一点儿冰和糖。 |
| 821376 | HSK 3 | `加` | `example_pinyin` | Zhè bēi níngméngshuǐ tài suān le, shāowēi jiā yìdiǎnr fēngmì ba. | Xiàtiān hěn rè de shíhou, māma xǐhuan zài hóngchá lǐmiàn jiā yìdiǎnr bīng hé táng. |
| 821376 | HSK 3 | `加` | `example_vi` | Ly nước chanh này chua quá, cho thêm chút mật ong nhé. | Mùa hè khi trời nóng, mẹ thích cho thêm một ít đá và đường vào hồng trà. |
| 821377 | HSK 3 | `假期` | `example_zh` | 今年的国庆假期你有什么旅行或者学习计划吗？ | 这个假期哥哥不想一直在家里休息，他打算和朋友去南方旅游。 |
| 821377 | HSK 3 | `假期` | `example_pinyin` | Jīnnián de Guóqìng jiàqī nǐ yǒu shénme lǚxíng huòzhě xuéxí jìhuà ma? | Zhège jiàqī gēge bù xiǎng yìzhí zài jiālǐ xiūxi, tā dǎsuàn hé péngyou qù nánfāng lǚyóu. |
| 821377 | HSK 3 | `假期` | `example_vi` | Kỳ nghỉ Quốc khánh năm nay bạn có kế hoạch du lịch hay học tập gì không? | Kỳ nghỉ này anh trai không muốn cứ ở mãi nhà nghỉ ngơi, anh định đi du lịch miền Nam cùng bạn. |
| 821378 | HSK 3 | `检票` | `example_zh` | 距离发车还有二十分钟，请旅客到五号检票口排队检票。 | 明天早上坐高铁的人很多，我们需要早一点儿去检票上车。 |
| 821378 | HSK 3 | `检票` | `example_pinyin` | Jùlí fāchē hái yǒu èrshí fēnzhōng, qǐng lǚkè dào wǔ hào jiǎnpiàokǒu páiduì jiǎnpiào. | Míngtiān zǎoshang zuò gāotiě de rén hěn duō, wǒmen xūyào zǎo yìdiǎnr qù jiǎnpiào shàngchē. |
| 821378 | HSK 3 | `检票` | `example_vi` | Còn hai mươi phút nữa tàu chạy, xin hành khách xếp hàng soát vé tại cửa số 5. | Sáng mai người đi tàu cao tốc đông lắm, tụi mình cần đi sớm một chút để soát vé lên tàu. |
| 821379 | HSK 3 | `见面` | `example_zh` | 好久没联系了，我们约个时间出来见见面吧。 | 好久没有跟老同学见面了，今天我们一块儿去吃午饭吧。 |
| 821379 | HSK 3 | `见面` | `example_pinyin` | Hǎojiǔ méi liánxì le, wǒmen yuē gè shíjiān chūlái jiànjian miàn ba. | Hǎojiǔ méiyǒu gēn lǎo tóngxué jiànmiàn le, jīntiān wǒmen yíkuàir qù chī wǔfàn ba. |
| 821379 | HSK 3 | `见面` | `example_vi` | Lâu rồi không liên lạc, tụi mình hẹn bữa nào ra ngoài gặp mặt nhé. | Lâu lắm rồi không gặp mặt bạn học cũ, hôm nay tụi mình cùng nhau đi ăn trưa nhé. |
| 821380 | HSK 3 | `讲` | `example_zh` | 李教授今天用浅显易懂的语言讲完了整个章节。 | 李老师讲汉语课文的时候，大家都听得非常认真。 |
| 821380 | HSK 3 | `讲` | `example_pinyin` | Lǐ jiàoshòu jīntiān yòng qiǎnxiǎn yìdǒng de yǔyán jiǎngwán le zhěnggè zhāngjié. | Lǐ lǎoshī jiǎng Hànyǔ kèwén de shíhou, dàjiā dōu tīng de fēicháng rènzhēn. |
| 821380 | HSK 3 | `讲` | `example_vi` | Giáo sư Lý hôm nay dùng ngôn từ dễ hiểu giảng xong trọn vẹn cả chương. | Khi cô Lý giảng bài khóa tiếng Hán, mọi người ai cũng nghe rất chăm chú. |
| 821381 | HSK 3 | `角` | `example_zh` | 超市发票上清晰地写着一共十五元六角。 | 这两本笔记本一共九元八角，你还有两角钱吗？ |
| 821381 | HSK 3 | `角` | `example_pinyin` | Chāoshì fāpiào shàng qīngxī de xiězhe yígòng shíwǔ yuán liù jiǎo. | Zhè liǎng běn bǐjìběn yígòng jiǔ yuán bā jiǎo, nǐ hái yǒu liǎng jiǎo qián ma? |
| 821381 | HSK 3 | `角` | `example_vi` | Trên hóa đơn siêu thị ghi rõ tổng cộng mười lăm đồng sáu hào. | Hai quyển sổ tay này tổng cộng chín đồng tám hào, bạn còn hai hào tiền lẻ không? |
| 821382 | HSK 3 | `脚` | `example_zh` | 这双运动鞋底很软，走远路也不会磨脚。 | 妹妹昨天骑自行车走太远了，今天觉得两只脚有点儿疼。 |
| 821382 | HSK 3 | `脚` | `example_pinyin` | Zhè shuāng yùndòngxié dǐ hěn ruǎn, zǒu yuǎnlù yě bú huì mó jiǎo. | Mèimei zuótiān qí zìxíngchē zǒu tài yuǎn le, jīntiān juéde liǎng zhī jiǎo yǒudiǎnr téng. |
| 821382 | HSK 3 | `脚` | `example_vi` | Đôi giày thể thao này đế rất êm, đi đường xa cũng không bị phồng chân. | Hôm qua em gái đạp xe đi xa quá, hôm nay thấy hai bàn chân hơi đau một chút. |
| 821383 | HSK 3 | `接` | `example_zh` | 下午五点我去幼儿园门口接小侄子回家。 | 今天下午四点爸爸开车去学校接弟弟回家。 |
| 821383 | HSK 3 | `接` | `example_pinyin` | Xiàwǔ wǔ diǎn wǒ qù yòu'éryuán ménkǒu jiē xiǎo zhízi huíjiā. | Jīntiān xiàwǔ sì diǎn bàba kāichē qù xuéxiào jiē dìdi huíjiā. |
| 821383 | HSK 3 | `接` | `example_vi` | Năm giờ chiều mình ra cổng trường mẫu giáo đón cháu nhỏ về nhà. | Bốn giờ chiều nay bố lái xe đến trường đón em trai về nhà. |
| 821384 | HSK 3 | `街` | `han_viet` | Giai | Nhai |
| 821384 | HSK 3 | `街` | `example_zh` | 这条百年老街两边保留着许多传统茶馆和手工艺小店。 | 这条老街上面有很多小饭馆，也有一家非常有名的书店。 |
| 821384 | HSK 3 | `街` | `example_pinyin` | Zhè tiáo bǎinián lǎojiē liǎng biān bǎoliú zhe xǔduō chuántǒng cháguǎn hé shǒugōngyì xiǎodiàn. | Zhè tiáo lǎo jiē shàngmiàn yǒu hěn duō xiǎo fànguǎn, yě yǒu yì jiā fēicháng yǒumíng de shūdiàn. |
| 821384 | HSK 3 | `街` | `example_vi` | Hai bên con phố cổ trăm năm này vẫn giữ nhiều quán trà truyền thống và tiệm thủ công nhỏ. | Trên con phố cổ này có nhiều quán cơm nhỏ và còn có một hiệu sách rất nổi tiếng. |
| 821385 | HSK 3 | `节` | `example_zh` | 周三上午我们有两节连续的口语和听力实践课。 | 星期三上午我们班有两节汉语课和一节体育课。 |
| 821385 | HSK 3 | `节` | `example_pinyin` | Zhōusān shàngwǔ wǒmen yǒu liǎng jié liánxù de kǒuyǔ hé tīnglì shíjiàn kè. | Xīngqīsān shàngwǔ wǒmen bān yǒu liǎng jié Hànyǔ kè hé yì jié tǐyù kè. |
| 821385 | HSK 3 | `节` | `example_vi` | Sáng thứ Tư chúng tôi có hai tiết thực hành nói và nghe liên tiếp. | Sáng thứ Tư lớp chúng tôi có hai tiết tiếng Hán và một tiết thể dục. |
| 821386 | HSK 3 | `节目` | `example_zh` | 春节联欢晚会上各个地方的戏曲和歌舞节目都很精彩。 | 今天晚上的新年晚会，哪个节目让你觉得最有意思？ |
| 821386 | HSK 3 | `节目` | `example_pinyin` | Chūnjié liánhuān wǎnhuì shàng gègè dìfang de xìqǔ hé gēwǔ jiémù dōu hěn jīngcǎi. | Jīntiān wǎnshang de xīnnián wǎnhuì, nǎge jiémù ràng nǐ juéde zuì yǒu yìsi? |
| 821386 | HSK 3 | `节目` | `example_vi` | Trong gala Tết có nhiều tiết mục ca múa nhạc và kịch truyền thống đặc sắc. | Trong đêm dạ hội năm mới tối nay, tiết mục nào khiến bạn thấy thú vị nhất? |
| 821387 | HSK 3 | `节日` | `example_zh` | 中秋节和端午节都是中国人非常重视的传统节日。 | 春节是中国人最重要的节日。 |
| 821387 | HSK 3 | `节日` | `example_pinyin` | Zhōngqiūjié hé Duānwǔjié dōu shì Zhōngguórén fēicháng zhòngshì de chuántǒng jiérì. | Chūnjié shì Zhōngguórén zuì zhòngyào de jiérì. |
| 821387 | HSK 3 | `节日` | `example_vi` | Tết Trung thu và Tết Đoan ngọ đều là ngày lễ truyền thống rất được người Trung Quốc coi trọng. | Tết Nguyên đán là ngày lễ quan trọng nhất của người Trung Quốc. |
| 821388 | HSK 3 | `结婚` | `example_zh` | 表姐和男朋友谈了五年恋爱，决定今年十月结婚。 | 姐姐跟她的男朋友决定今年十月一日结婚。 |
| 821388 | HSK 3 | `结婚` | `example_pinyin` | Biǎojiě hé nánpéngyou tán le wǔ nián liàn'ài, juédìng jīnnián shí yuè jiéhūn. | Jiějie gēn tā de nánpéngyou juédìng jīnnián shí yuè yī rì jiéhūn. |
| 821388 | HSK 3 | `结婚` | `example_vi` | Chị họ và bạn trai quen nhau năm năm, quyết định tháng Mười năm nay làm đám cưới. | Chị gái và bạn trai quyết định kết hôn vào ngày 1 tháng 10 năm nay. |
| 821389 | HSK 3 | `结束` | `example_zh` | 精彩的文艺晚会九点半结束，大家边走边笑着讨论刚才的节目。 | 今天上午的会议十一点就结束了，大家一块儿去饭馆吃饭吧。 |
| 821389 | HSK 3 | `结束` | `example_pinyin` | Jīngcǎi de wényì wǎnhuì jiǔ diǎn bàn jiéshù, dàjiā biān zǒu biān xiàozhe tǎolùn gāngcái de jiémù. | Jīntiān shàngwǔ de huìyì shíyī diǎn jiù jiéshù le, dàjiā yíkuàir qù fànguǎn chīfàn ba. |
| 821389 | HSK 3 | `结束` | `example_vi` | Đêm văn nghệ đặc sắc khép lại lúc chín giờ rưỡi, mọi người vừa đi vừa cười nói bàn tán. | Cuộc họp sáng nay mười một giờ đã kết thúc rồi, mọi người cùng ra quán ăn cơm nhé. |
| 821390 | HSK 3 | `姐妹` | `han_viet` | Tỷ muội | Thư muội |
| 821390 | HSK 3 | `姐妹` | `meaning_vi` | Chị em gái · chị em thân thiết | Chị em gái · chị em thân thiết (âm Hán–Việt của 姐妹 là Thư muội, dạng 姊妹 đọc Tỷ muội) |
| 821390 | HSK 3 | `姐妹` | `example_zh` | 她们姐妹俩长得非常像，声音也几乎一样。 | 她们两姐妹长得非常像，声音也几乎一样。 |
| 821390 | HSK 3 | `姐妹` | `example_pinyin` | Tāmen jiěmèi liǎ zhǎng de fēicháng xiàng, shēngyīn yě jīhū yíyàng. | Tāmen liǎng jiěmèi zhǎng de fēicháng xiàng, shēngyīn yě jīhū yíyàng. |
| 821391 | HSK 3 | `斤` | `example_vi` | Sáng nay đi chợ mình mua ba cân táo tàu (1,5 kg) tươi rói mà chỉ có mười hai tệ. | Ở chợ sáng mình mua ba cân táo Fuji đỏ tươi mà chỉ hết mười hai tệ (từ vượt cấp: 早市 zǎoshì = chợ sáng, 红富士 hóngfùshì = giống táo Fuji đỏ, 3 cân Trung Quốc = 1,5 kg). |
| 821392 | HSK 3 | `经过` | `example_zh` | 每天早上坐公交车上班都会经过那座漂亮的湖心公园。 | 每天早上坐公交车上班都会经过那个大公园。 |
| 821392 | HSK 3 | `经过` | `example_pinyin` | Měitiān zǎoshang zuò gōngjiāochē shàngbān dōu huì jīngguò nà zuò piàoliang de húxīn gōngyuán. | Měitiān zǎoshang zuò gōngjiāochē shàngbān dōu huì jīngguò nàge dà gōngyuán. |
| 821392 | HSK 3 | `经过` | `example_vi` | Sáng nào đi xe buýt đi làm cũng đi ngang qua công viên hồ xinh đẹp kia. | Sáng nào đi xe buýt đi làm cũng đều đi ngang qua công viên lớn kia. |
| 821393 | HSK 3 | `经理` | `example_zh` | 刘经理今天一早就去机场接重要的海外客户了。 | 刘经理今天上午七点就去机场接重要的客人了。 |
| 821393 | HSK 3 | `经理` | `example_pinyin` | Liú jīnglǐ jīntiān yì zǎo jiù qù jīchǎng jiē zhòngyào de hǎiwài kèhù le. | Liú jīnglǐ jīntiān shàngwǔ qī diǎn jiù qù jīchǎng jiē zhòngyào de kèrén le. |
| 821393 | HSK 3 | `经理` | `example_vi` | Giám đốc Lưu sáng sớm nay đã ra sân bay đón khách hàng nước ngoài quan trọng. | Sáng nay bảy giờ giám đốc Lưu đã ra sân bay đón vị khách quan trọng rồi. |
| 821394 | HSK 3 | `久` | `example_zh` | 从车站走到酒店没多久，也就十分钟左右的路程。 | 从地铁站走路到酒店要不了多久，也就十分钟。 |
| 821394 | HSK 3 | `久` | `example_pinyin` | Cóng chēzhàn zǒudào jiǔdiàn méi duōjiǔ, yě jiù shí fēnzhōng zuǒyòu de lùchéng. | Cóng dìtiězhàn zǒulù dào jiǔdiàn yào bu liǎo duōjiǔ, yě jiù shí fēnzhōng. |
| 821394 | HSK 3 | `久` | `example_vi` | Từ bến xe đi bộ tới khách sạn chẳng lâu đâu, chỉ khoảng mười phút đường thôi. | Từ ga tàu điện ngầm đi bộ tới khách sạn chẳng mất bao lâu, chỉ tầm mười phút thôi. |
| 821395 | HSK 3 | `酒` | `example_zh` | 记住一条安全规则：只要喝了酒，就绝对不要开车。 | 只要你刚喝了啤酒或其他酒，就一定不要自己开车！ |
| 821395 | HSK 3 | `酒` | `example_pinyin` | Jìzhù yì tiáo ānquán guīzé: zhǐyào hē le jiǔ, jiù juéduì búyào kāichē. | Zhǐyào nǐ gāng hē le píjiǔ huò qítā jiǔ, jiù yídìng búyào zìjǐ kāichē! |
| 821395 | HSK 3 | `酒` | `example_vi` | Hãy nhớ một quy tắc an toàn: hễ đã uống rượu bia thì tuyệt đối không lái xe. | Chỉ cần bạn vừa uống bia hay rượu khác, nhất định không được tự mình lái xe! |
| 821396 | HSK 3 | `旧` | `example_zh` | 我把小时候穿不下的旧衣服洗干净捐给了需要的人。 | 我把我的旧课本和旧词典都送给弟弟了。 |
| 821396 | HSK 3 | `旧` | `example_pinyin` | Wǒ bǎ xiǎoshíhou chuān bu xià de jiù yīfu xǐ gānjìng juāngěi le xūyào de rén. | Wǒ bǎ wǒ de jiù kèběn hé jiù cídiǎn dōu sònggěi dìdi le. |
| 821396 | HSK 3 | `旧` | `example_vi` | Mình giặt sạch chỗ quần áo cũ hồi nhỏ không mặc vừa nữa để quyên tặng người cần. | Tôi đã tặng hết sách giáo khoa cũ và từ điển cũ của mình cho em trai rồi. |
| 821397 | HSK 3 | `句` | `example_zh` | 临别前老师送给每位同学一句温暖的话。 | 这句汉语不太好懂，你能用简单一点儿的话再说一遍吗？ |
| 821397 | HSK 3 | `句` | `example_pinyin` | Línbié qián lǎoshī sònggěi měi wèi tóngxué yí jù wēnnuǎn de huà. | Zhè jù Hànyǔ bú tài hǎo dǒng, nǐ néng yòng jiǎndān yìdiǎnr de huà zài shuō yí biàn ma? |
| 821397 | HSK 3 | `句` | `example_vi` | Trước lúc chia tay thầy giáo tặng mỗi học sinh một câu nói ấm áp. | Câu tiếng Hán này hơi khó hiểu, bạn có thể nói lại một lượt bằng lời đơn giản hơn không? |
| 821398 | HSK 3 | `句子` | `example_zh` | 学习生词时把词放进完整的句子里会记得更牢。 | 学习新词的时候，把词放在简单的句子里更容易记住。 |
| 821398 | HSK 3 | `句子` | `example_pinyin` | Xuéxí shēngcí shí bǎ cí fàngjìn wánzhěng de jùzi lǐ huì jì de gèng láo. | Xuéxí xīn cí de shíhou, bǎ cí fàng zài jiǎndān de jùzi lǐ gèng róngyì jìzhù. |
| 821398 | HSK 3 | `句子` | `example_vi` | Khi học từ mới, đặt từ vào câu hoàn chỉnh sẽ giúp ghi nhớ lâu hơn. | Khi học từ mới, đặt từ vào trong câu đơn giản sẽ càng dễ ghi nhớ hơn. |
| 821399 | HSK 3 | `卡` | `example_zh` | 进出学校图书馆和宿舍大楼都需要刷校园卡。 | 出门别忘了带上你的银行卡和手机。 |
| 821399 | HSK 3 | `卡` | `example_pinyin` | Jìnchū xuéxiào túshūguǎn hé sùshè dàlóu dōu xūyào shuā xiàoyuánkǎ. | Chūmén bié wàng le dàishàng nǐ de yínhángkǎ hé shǒujī. |
| 821399 | HSK 3 | `卡` | `example_vi` | Ra vào thư viện và khu ký túc xá đều cần quẹt thẻ sinh viên. | Ra khỏi nhà đừng quên mang theo thẻ ngân hàng và điện thoại nhé. |
| 821400 | HSK 3 | `开花` | `example_zh` | 等天气暖和一点儿，院子里的桃树就要开花了。 | 春天到了，小花园里的花都开始开花了。 |
| 821400 | HSK 3 | `开花` | `example_pinyin` | Děng tiānqì nuǎnhuo yìdiǎnr, yuànzi lǐ de táoshù jiù yào kāihuā le. | Chūntiān dào le, xiǎo huāyuán lǐ de huā dōu kāishǐ kāihuā le. |
| 821400 | HSK 3 | `开花` | `example_vi` | Đợi thời tiết ấm áp hơn chút nữa, cây đào trong sân sẽ nở hoa thôi. | Mùa xuân tới rồi, hoa trong vườn hoa nhỏ đều đã bắt đầu nở rộ. |
| 821401 | HSK 3 | `开会` | `example_zh` | 经理此刻正在三楼会议室跟各个部门负责人开会。 | 经理现在正在办公室里跟大家一块儿开会呢。 |
| 821401 | HSK 3 | `开会` | `example_pinyin` | Jīnglǐ cǐkè zhèngzài sān lóu huìyìshì gēn gègè bùmén fùzérén kāihuì. | Jīnglǐ xiànzài zhèngzài bàngōngshì lǐ gēn dàjiā yíkuàir kāihuì ne. |
| 821401 | HSK 3 | `开会` | `example_vi` | Lúc này giám đốc đang họp với trưởng các bộ phận ở phòng họp tầng ba. | Giám đốc hiện giờ đang họp cùng mọi người trong văn phòng đấy. |
| 821402 | HSK 3 | `开机` | `example_zh` | 刚买的笔记本电脑开机速度非常快，三秒就能打开桌面。 | 这个新电脑开机很快，马上就能上网。 |
| 821402 | HSK 3 | `开机` | `example_pinyin` | Gāng mǎi de bǐjìběn diànnǎo kāijī sùdù fēicháng kuài, sān miǎo jiù néng dǎkāi zhuōmiàn. | Zhège xīn diànnǎo kāijī hěn kuài, mǎshàng jiù néng shàngwǎng. |
| 821402 | HSK 3 | `开机` | `example_vi` | Chiếc laptop mới mua khởi động cực nhanh, ba giây đã vào màn hình chính. | Chiếc máy tính mới này khởi động rất nhanh, lập tức vào mạng được ngay. |
| 821403 | HSK 3 | `开心` | `example_zh` | 看到妹妹画的漂亮全家福画，奶奶笑得特别开心。 | 看见妹妹画的小猫这么好看，奶奶笑得特别开心。 |
| 821403 | HSK 3 | `开心` | `example_pinyin` | Kàndào mèimei huà de piàoliang quánjiāfúhuà, nǎinai xiào de tèbié kāixīn. | Kànjiàn mèimei huà de xiǎo māo zhème hǎokàn, nǎinai xiào de tèbié kāixīn. |
| 821403 | HSK 3 | `开心` | `example_vi` | Nhìn bức tranh cả nhà em gái vẽ đẹp quá, bà nội cười tươi rạng rỡ. | Nhìn chú mèo con em gái vẽ đẹp thế này, bà nội cười tươi vui lắm. |
| 821404 | HSK 3 | `看来` | `example_zh` | 风越刮越大，天空乌云低沉，看来下午这场比赛要推迟了。 | 外面的风越刮越大，看来今天下午要下雨了。 |
| 821404 | HSK 3 | `看来` | `example_pinyin` | Fēng yuè guā yuè dà, tiānkōng wūyún dīchén, kànlái xiàwǔ zhè chǎng bǐsài yào tuīchí le. | Wàimiàn de fēng yuè guā yuè dà, kànlái jīntiān xiàwǔ yào xià yǔ le. |
| 821404 | HSK 3 | `看来` | `example_vi` | Gió thổi ngày càng mạnh, mây đen sà xuống thấp, xem ra trận đấu chiều nay phải hoãn rồi. | Gió bên ngoài thổi càng lúc càng lớn, xem ra chiều nay trời sắp mưa rồi. |
| 821405 | HSK 3 | `可` | `example_zh` | 这件衬衫样子很不错，可袖子对我来说稍长了一点儿。 | 这件衬衫非常好看，可就是太贵了一点儿。 |
| 821405 | HSK 3 | `可` | `example_pinyin` | Zhè jiàn chènshān yàngzi hěn búcuò, kě xiùzi duì wǒ láishuō shāo cháng le yìdiǎnr. | Zhè jiàn chènshān fēicháng hǎokàn, kě jiùshì tài guì le yìdiǎnr. |
| 821405 | HSK 3 | `可` | `example_vi` | Chiếc sơ mi này kiểu dáng rất ổn, nhưng tay áo với mình hơi dài một chút. | Chiếc áo sơ mi này đẹp lắm, nhưng mỗi tội hơi đắt một chút. |
| 821406 | HSK 3 | `可爱` | `example_zh` | 动物园里刚出生的小熊猫实在太可爱了。 | 动物园里那只刚出生的小大熊猫真是太可爱了！ |
| 821406 | HSK 3 | `可爱` | `example_pinyin` | Dòngwùyuán lǐ gāng chūshēng de xiǎo xióngmāo shízài tài kě'ài le. | Dòngwùyuán lǐ nà zhī gāng chūshēng de xiǎo dàxióngmāo zhēnshì tài kě'ài le! |
| 821406 | HSK 3 | `可爱` | `example_vi` | Chú gấu trúc con mới sinh trong sở thú thật sự đáng yêu quá đi mất. | Chú gấu trúc con mới sinh trong sở thú thật sự đáng yêu quá đi mất! |
| 821407 | HSK 3 | `可是` | `example_zh` | 本来计划周末去海边野餐，可是昨天突然降温刮风了。 | 我们以前打算今天去爬山，可是上午突然下雨了。 |
| 821407 | HSK 3 | `可是` | `example_pinyin` | Běnlái jìhuà zhōumò qù hǎibiān yěcān, kěshì zuótiān tūrán jiàngwēn guāfēng le. | Wǒmen yǐqián dǎsuàn jīntiān qù páshān, kěshì shàngwǔ tūrán xià yǔ le. |
| 821407 | HSK 3 | `可是` | `example_vi` | Vốn định cuối tuần ra biển dã ngoại, nhưng mà hôm qua trời tự dưng trở gió hạ nhiệt. | Trước đó tụi mình định hôm nay đi leo núi, thế nhưng buổi sáng trời bất ngờ đổ mưa. |
| 821408 | HSK 3 | `渴` | `example_zh` | 爬山爬得满头大汗，觉得有点儿渴，快喝口矿泉水吧。 | 爬山爬了两个小时以后，大家都渴了，快喝一点儿水吧。 |
| 821408 | HSK 3 | `渴` | `example_pinyin` | Páshān pá de mǎntóu dàhàn, juéde yǒudiǎnr kě, kuài hē kǒu kuàngquánshuǐ ba. | Páshān pá le liǎng gè xiǎoshí yǐhòu, dàjiā dōu kě le, kuài hē yìdiǎnr shuǐ ba. |
| 821408 | HSK 3 | `渴` | `example_vi` | Leo núi mồ hôi nhễ nhại thấy hơi khát rồi, uống ngụm nước khoáng đi nhé. | Leo núi được hai tiếng xong ai cũng khát rồi, mau uống chút nước đi nhé. |
| 821409 | HSK 3 | `刻` | `example_zh` | 电影七点一刻开场，我们六点半就从地铁站出发吧。 | 电影七点一刻开始，我们六点半就从地铁站出发吧。 |
| 821409 | HSK 3 | `刻` | `example_pinyin` | Diànyǐng qī diǎn yí kè kāichǎng, wǒmen liù diǎn bàn jiù cóng dìtiězhàn chūfā ba. | Diànyǐng qī diǎn yí kè kāishǐ, wǒmen liù diǎn bàn jiù cóng dìtiězhàn chūfā ba. |
| 821409 | HSK 3 | `刻` | `example_vi` | Phim chiếu lúc bảy giờ mười lăm, sáu giờ rưỡi tụi mình xuất phát từ ga tàu điện nhé. | Phim bắt đầu lúc bảy giờ mười lăm, sáu giờ rưỡi tụi mình xuất phát từ ga tàu điện nhé. |
| 821410 | HSK 3 | `客人` | `example_zh` | 家里下午要来客人，妈妈正在客厅擦桌子、泡茶。 | 家里下午要来客人，妈妈正在屋子里打扫桌子和椅子呢。 |
| 821410 | HSK 3 | `客人` | `example_pinyin` | Jiā lǐ xiàwǔ yào lái kèrén, māma zhèngzài kètīng cā zhuōzi, pào chá. | Jiālǐ xiàwǔ yào lái kèrén, māma zhèngzài wūzi lǐ dǎsǎo zhuōzi hé yǐzi ne. |
| 821410 | HSK 3 | `客人` | `example_vi` | Chiều nay nhà có khách tới chơi, mẹ đang lau bàn và pha trà ở phòng khách. | Chiều nay nhà có khách tới chơi, mẹ đang lau dọn bàn ghế trong phòng đấy. |
| 821411 | HSK 3 | `课本` | `example_zh` | 请大家在预习的时候先把新课本通读一遍。 | 上课以前，请大家先把这本新课本认真看一遍。 |
| 821411 | HSK 3 | `课本` | `example_pinyin` | Qǐng dàjiā zài yùxí de shíhou xiān bǎ xīn kèběn tōngdú yí biàn. | Shàngkè yǐqián, qǐng dàjiā xiān bǎ zhè běn xīn kèběn rènzhēn kàn yí biàn. |
| 821411 | HSK 3 | `课本` | `example_vi` | Mọi người khi chuẩn bị bài nhớ đọc lướt qua sách giáo khoa mới trước một lượt. | Trước khi vào lớp, mời mọi người xem kỹ cuốn sách giáo khoa mới này một lượt trước. |
| 821412 | HSK 3 | `课文` | `example_zh` | 这篇课文通过对话介绍了中国传统的过年习俗。 | 课本里的这段课文介绍了中国人怎么过春节。 |
| 821412 | HSK 3 | `课文` | `example_pinyin` | Zhè piān kèwén tōngguò duìhuà jièshào le Zhōngguó chuántǒng de guònián xísú. | Kèběn lǐ de zhè duàn kèwén jièshào le Zhōngguórén zěnme guò Chūnjié. |
| 821412 | HSK 3 | `课文` | `example_vi` | Bài khóa này thông qua hội thoại đã giới thiệu phong tục đón Tết truyền thống Trung Quốc. | Đoạn bài khóa này trong sách giáo khoa giới thiệu cách người Trung Quốc đón Tết. |
| 821413 | HSK 3 | `哭` | `example_zh` | 看这部感人至深的电影时，好多观众都感动得哭了。 | 看到妈妈生病住院，妹妹难过得都哭了。 |
| 821413 | HSK 3 | `哭` | `example_pinyin` | Kàn zhè bù gǎnrén zhìshēn de diànyǐng shí, hǎo duō guānzhòng dōu gǎndòng de kū le. | Kàndào māma shēngbìng zhùyuàn, mèimei nánguò de dōu kū le. |
| 821413 | HSK 3 | `哭` | `example_vi` | Khi xem bộ phim cảm động sâu sắc này, nhiều khán giả xúc động đến rơi nước mắt. | Thấy mẹ bị ốm phải nằm viện, em gái buồn bã đến nỗi bật khóc. |
| 821414 | HSK 3 | `筷子` | `example_zh` | 刚学用筷子的外国朋友总是小心翼翼地夹花生米。 | 外国朋友刚开始学用筷子时，常常觉得有点儿难。 |
| 821414 | HSK 3 | `筷子` | `example_pinyin` | Gāng xué yòng kuàizi de wàiguó péngyou zǒngshì xiǎoxīnyìyì de jiā huāshēngmǐ. | Wàiguó péngyou gāng kāishǐ xué yòng kuàizi shí, chángcháng juéde yǒudiǎnr nán. |
| 821414 | HSK 3 | `筷子` | `example_vi` | Các bạn nước ngoài mới tập dùng đũa bao giờ cũng cẩn thận gắp từng hạt lạc. | Các bạn nước ngoài lúc mới tập dùng đũa thường cảm thấy hơi khó một chút. |
| 821415 | HSK 3 | `矿泉水` | `example_zh` | 包里随时备一瓶矿泉水，出门就不怕口渴了。 | 去爬山以前，我买了矿泉水和面包放在书包里。 |
| 821415 | HSK 3 | `矿泉水` | `example_pinyin` | Bāo lǐ suíshí bèi yì píng kuàngquánshuǐ, chūmén jiù bú pà kǒukě le. | Qù páshān yǐqián, wǒ mǎi le kuàngquánshuǐ hé miànbāo fàng zài shūbāo lǐ. |
| 821415 | HSK 3 | `矿泉水` | `example_vi` | Trong túi lúc nào cũng chuẩn bị sẵn một chai nước khoáng, ra ngoài khỏi sợ khát. | Trước khi đi leo núi, tôi mua nước khoáng và bánh mì bỏ vào trong ba lô. |
| 821417 | HSK 3 | `蓝` | `example_zh` | 雨后天空放晴，天蓝得像被清水洗过一样。 | 今天下过雨以后，天变蓝了，特别好看。 |
| 821417 | HSK 3 | `蓝` | `example_pinyin` | Yǔ hòu tiānkōng fàngqíng, tiān lán de xiàng bèi qīngshuǐ xǐguò yíyàng. | Jīntiān xiàguò yǔ yǐhòu, tiān biàn lán le, tèbié hǎokàn. |
| 821417 | HSK 3 | `蓝` | `example_vi` | Sau cơn mưa trời quang đãng, bầu trời xanh biếc như vừa được rửa bằng nước trong. | Hôm nay sau trận mưa, bầu trời chuyển xanh trong trở lại, trông cực kỳ đẹp mắt. |
| 821418 | HSK 3 | `老` | `example_zh` | 这张木头椅子虽然很老，但坐上去依然结实。 | 虽然这把椅子有点儿老，但是坐上去还很舒服。 |
| 821418 | HSK 3 | `老` | `example_pinyin` | Zhè zhāng mùtou yǐzi suīrán hěn lǎo, dàn zuò shàngqù yīrán jiēshi. | Suīrán zhè bǎ yǐzi yǒudiǎnr lǎo, dànshì zuò shàngqù hái hěn shūfu. |
| 821418 | HSK 3 | `老` | `example_vi` | Chiếc ghế gỗ này tuy rất cũ lâu năm rồi nhưng ngồi lên vẫn chắc chắn. | Tuy chiếc ghế này hơi cũ lâu năm rồi nhưng ngồi lên vẫn còn rất thoải mái. |
| 821419 | HSK 3 | `老人` | `example_zh` | 坐公交车时大家主动把座位让给了老人。 | 坐公交车时，年轻人会起来让老人先坐。 |
| 821419 | HSK 3 | `老人` | `example_pinyin` | Zuò gōngjiāochē shí dàjiā zhǔdòng bǎ zuòwèi rànggěi le lǎorén. | Zuò gōngjiāochē shí, niánqīngrén huì qǐlái ràng lǎorén xiān zuò. |
| 821419 | HSK 3 | `老人` | `example_vi` | Khi đi xe buýt mọi người chủ động nhường ghế cho người cao tuổi. | Khi đi xe buýt, người trẻ sẽ đứng dậy nhường người già ngồi trước. |
| 821420 | HSK 3 | `离开` | `example_zh` | 马上就要离开校园去外地实习了，心里真有点儿舍不得。 | 下个月哥哥就要离开北京去上海工作了。 |
| 821420 | HSK 3 | `离开` | `example_pinyin` | Mǎshàng jiù yào líkāi xiàoyuán qù wàidì shíxí le, xīn lǐ zhēn yǒudiǎnr shěbude. | Xià gè yuè gēge jiù yào líkāi Běijīng qù Shànghǎi gōngzuò le. |
| 821420 | HSK 3 | `离开` | `example_vi` | Sắp rời khỏi giảng đường để đi tỉnh khác thực tập rồi, trong lòng cũng hơi quyến luyến. | Tháng sau anh trai sẽ rời Bắc Kinh tới Thượng Hải làm việc rồi. |
| 821421 | HSK 3 | `历史` | `example_zh` | 我对古代历史非常感兴趣，读过很多相关书籍。 | 我对中国和越南的历史非常感兴趣。 |
| 821421 | HSK 3 | `历史` | `example_pinyin` | Wǒ duì gǔdài lìshǐ fēicháng gǎn xìngqù, dúguò hěn duō xiāngguān shūjí. | Wǒ duì Zhōngguó hé Yuènán de lìshǐ fēicháng gǎn xìngqù. |
| 821421 | HSK 3 | `历史` | `example_vi` | Tôi rất hứng thú với lịch sử cổ đại, đã đọc nhiều sách liên quan. | Tôi rất có hứng thú với lịch sử Trung Quốc và Việt Nam. |
| 821422 | HSK 3 | `脸` | `example_zh` | 运动完出了一身汗，快用清水洗洗脸吧。 | 早上起床以后，我先用水洗脸，然后再吃早饭。 |
| 821422 | HSK 3 | `脸` | `example_pinyin` | Yùndòngwán chū le yì shēn hàn, kuài yòng qīngshuǐ xǐxi liǎn ba. | Zǎoshang qǐchuáng yǐhòu, wǒ xiān yòng shuǐ xǐliǎn, ránhòu zài chī zǎofàn. |
| 821422 | HSK 3 | `脸` | `example_vi` | Tập xong đổ mồ hôi nhiều quá, mau rửa mặt bằng nước sạch đi nhé. | Sáng thức dậy xong, tôi rửa mặt bằng nước trước rồi mới ăn sáng. |
| 821423 | HSK 3 | `练` | `example_zh` | 妹妹每天下午都在钢琴前练一个小时琴。 | 妹妹每天下午都在房间里练一个小时字。 |
| 821423 | HSK 3 | `练` | `example_pinyin` | Mèimei měitiān xiàwǔ dōu zài gāngqín qián liàn yì xiǎoshí qín. | Mèimei měitiān xiàwǔ dōu zài fángjiān lǐ liàn yí gè xiǎoshí zì. |
| 821423 | HSK 3 | `练` | `example_vi` | Chiều nào em gái cũng ngồi trước đàn piano tập một tiếng đồng hồ. | Chiều nào em gái cũng ngồi trong phòng luyện viết chữ một tiếng đồng hồ. |
| 821424 | HSK 3 | `练习` | `example_zh` | 课本后面的发音练习非常有助于纠正声调。 | 每天多做汉语对话练习，对提高汉语水平很有帮助。 |
| 821424 | HSK 3 | `练习` | `example_pinyin` | Kèběn hòumiàn de fāyīn liànxí fēicháng yǒuzhùyú jiūzhèng shēngdiào. | Měitiān duō zuò Hànyǔ duìhuà liànxí, duì tígāo Hànyǔ shuǐpíng hěn yǒu bāngzhù. |
| 821424 | HSK 3 | `练习` | `example_vi` | Phần bài tập phát âm cuối sách rất hữu ích để chỉnh lại thanh điệu. | Mỗi ngày luyện tập hội thoại tiếng Hán nhiều hơn sẽ rất giúp ích cho việc nâng cao trình độ tiếng Hán. |
| 821425 | HSK 3 | `凉快` | `example_zh` | 下过雨以后傍晚特别凉快，出门散步真舒服。 | 下午下过雨以后，外面变得特别凉快。 |
| 821425 | HSK 3 | `凉快` | `example_pinyin` | Xiàguò yǔ yǐhòu bàngwǎn tèbié liángkuai, chūmén sànbù zhēn shūfu. | Xiàwǔ xiàguò yǔ yǐhòu, wàimiàn biànde tèbié liángkuai. |
| 821425 | HSK 3 | `凉快` | `example_vi` | Sau cơn mưa buổi chiều tối mát mẻ hẳn, ra ngoài đi dạo thật thoải mái. | Chiều nay sau cơn mưa, bên ngoài trở nên mát mẻ dễ chịu hẳn. |
| 821426 | HSK 3 | `辆` | `example_zh` | 小区大门口平时总是停着十多辆方便居民使用的共享单车。 | 那家饭馆前面有两辆黑色的出租车。 |
| 821426 | HSK 3 | `辆` | `example_pinyin` | Xiǎoqū dàménkǒu píngshí zǒngshì tíngzhe shí duō liàng fāngbiàn jūmín shǐyòng de gòngxiǎng dānchē. | Nà jiā fànguǎn qiánmiàn yǒu liǎng liàng hēisè de chūzūchē. |
| 821426 | HSK 3 | `辆` | `example_vi` | Trước cổng khu chung cư ngày thường luôn đậu hơn chục chiếc xe đạp công cộng. | Phía trước quán cơm kia có hai chiếc taxi màu đen. |
| 821427 | HSK 3 | `聊` | `example_zh` | 老同学几年没见了，坐下来边喝茶边聊一聊近况吧。 | 好久没有见老朋友了，咱们坐下来一边喝茶一边聊一聊吧。 |
| 821427 | HSK 3 | `聊` | `example_pinyin` | Lǎo tóngxué jǐ nián méi jiàn le, zuò xiàlái biān hē chá biān liáo yi liáo jìnkuàng ba. | Hǎojiǔ méiyǒu jiàn lǎo péngyou le, zánmen zuò xiàlái yìbiān hē chá yìbiān liáo yi liáo ba. |
| 821427 | HSK 3 | `聊` | `example_vi` | Bạn cũ mấy năm không gặp rồi, ngồi xuống vừa uống trà vừa hàn huyên chuyện gần đây nhé. | Lâu lắm không gặp bạn cũ rồi, tụi mình ngồi xuống vừa uống trà vừa hàn huyên chút đi. |
| 821428 | HSK 3 | `聊天儿` | `example_zh` | 晚饭后家人常常坐在客厅里喝水果茶、聊天儿。 | 晚饭以后，爷爷奶奶喜欢坐在花园里一边喝红茶一边聊天儿。 |
| 821428 | HSK 3 | `聊天儿` | `example_pinyin` | Wǎnfàn hòu jiārén chángcháng zuò zài kètīng lǐ hē shuǐguǒchá, liáotiānr. | Wǎnfàn yǐhòu, yéye nǎinai xǐhuan zuò zài huāyuán lǐ yìbiān hē hóngchá yìbiān liáotiānr. |
| 821428 | HSK 3 | `聊天儿` | `example_vi` | Sau bữa tối cả nhà hay ngồi ở phòng khách uống trà trái cây và trò chuyện. | Sau bữa tối, ông bà nội thích ngồi trong vườn hoa vừa uống hồng trà vừa trò chuyện. |
| 821429 | HSK 3 | `了解` | `example_zh` | 去新地方工作前，最好先了解当地的风俗习惯和气候。 | 去新城市工作以前，最好先了解一下那里的天气和文化。 |
| 821429 | HSK 3 | `了解` | `example_pinyin` | Qù xīn dìfang gōngzuò qián, zuìhǎo xiān liǎojiě dāngdì de fēngsú xíguàn hé qìhòu. | Qù xīn chéngshì gōngzuò yǐqián, zuìhǎo xiān liǎojiě yíxià nàlǐ de tiānqì hé wénhuà. |
| 821429 | HSK 3 | `了解` | `example_vi` | Trước khi sang nơi mới làm việc, tốt nhất hãy tìm hiểu trước phong tục và khí hậu địa phương. | Trước khi sang thành phố mới làm việc, tốt nhất nên tìm hiểu qua thời tiết và văn hóa ở đó. |
| 821430 | HSK 3 | `邻居` | `example_zh` | 远亲不如近邻，邻居家有急事我们都会帮忙。 | 我们的新邻居李阿姨非常热情，常常帮助大家。 |
| 821430 | HSK 3 | `邻居` | `example_pinyin` | Yuǎnqīn bùrú jìnlín, línjū jiā yǒu jíshì wǒmen dōu huì bāngmáng. | Wǒmen de xīn línjū Lǐ āyí fēicháng rèqíng, chángcháng bāngzhù dàjiā. |
| 821430 | HSK 3 | `邻居` | `example_vi` | Bà con xa không bằng láng giềng gần, nhà hàng xóm có việc gấp chúng tôi đều hỗ trợ. | Hàng xóm mới của chúng tôi là cô Lý rất nhiệt tình, hay giúp đỡ mọi người. |
| 821431 | HSK 3 | `留学` | `example_zh` | 为了深入学习中文和中华文化，她决定来北京留学。 | 为了学好汉语和了解中国文化，她决定去北京留学两年。 |
| 821431 | HSK 3 | `留学` | `example_pinyin` | Wèile shēnrù xuéxí Zhōngwén hé Zhōnghuá wénhuà, tā juédìng lái Běijīng liúxué. | Wèile xuéhǎo Hànyǔ hé liǎojiě Zhōngguó wénhuà, tā juédìng qù Běijīng liúxué liǎng nián. |
| 821431 | HSK 3 | `留学` | `example_vi` | Để học sâu tiếng Trung và văn hóa Trung Hoa, cô ấy quyết định sang Bắc Kinh du học. | Để học tốt tiếng Hán và tìm hiểu văn hóa Trung Quốc, cô ấy quyết định sang Bắc Kinh du học hai năm. |
| 821432 | HSK 3 | `留学生` | `example_zh` | 学校为外国留学生安排了专门的汉语辅导老师。 | 学校里的外国留学生们都很努力地学习写汉字。 |
| 821432 | HSK 3 | `留学生` | `example_pinyin` | Xuéxiào wèi wàiguó liúxuéshēng ānpái le zhuānmén de Hànyǔ fǔdǎo lǎoshī. | Xuéxiào lǐ de wàiguó liúxuéshēngmen dōu hěn nǔlì de xuéxí xiě Hànzì. |
| 821432 | HSK 3 | `留学生` | `example_vi` | Nhà trường bố trí riêng giáo viên phụ đạo tiếng Hán cho lưu học sinh nước ngoài. | Các bạn lưu học sinh nước ngoài ở trường đều chăm chỉ học viết chữ Hán. |
| 821433 | HSK 3 | `楼梯` | `example_zh` | 大楼停电了，大家只好走楼梯下楼。 | 这边大楼电梯坏了，今天大家只能走楼梯上去了。 |
| 821433 | HSK 3 | `楼梯` | `example_pinyin` | Dàlóu tíngdiàn le, dàjiā zhǐhǎo zǒu lóutī xiàlóu. | Zhèbiān dàlóu diàntī huài le, jīntiān dàjiā zhǐ néng zǒu lóutī shàngqù le. |
| 821433 | HSK 3 | `楼梯` | `example_vi` | Tòa nhà mất điện rồi, mọi người đành đi cầu thang bộ xuống lầu. | Thang máy tòa nhà bên này hỏng rồi, hôm nay mọi người đành đi cầu thang bộ lên thôi. |
| 821434 | HSK 3 | `路边` | `example_zh` | 秋天路边开满了黄色的小野花，给街道添了不少生气。 | 春天来了，学校旁边的路边开了很多漂亮的花。 |
| 821434 | HSK 3 | `路边` | `example_pinyin` | Qiūtiān lùbiān kāimǎn le huángsè de xiǎo yěhuā, gěi jiēdào tiān le bù shǎo shēngqì. | Chūntiān lái le, xuéxiào pángbiān de lùbiān kāi le hěn duō piàoliang de huā. |
| 821434 | HSK 3 | `路边` | `example_vi` | Mùa thu ven đường nở đầy hoa dại vàng nhỏ khiến con phố thêm phần sức sống. | Mùa xuân đến rồi, ven đường bên cạnh trường học nở rất nhiều hoa đẹp. |
| 821435 | HSK 3 | `路口` | `example_zh` | 顺着这条街一直走到前方那个十字路口再右转。 | 从地铁站出来往前走，到前面的红绿灯路口就向右走。 |
| 821435 | HSK 3 | `路口` | `example_pinyin` | Shùnzhe zhè tiáo jiē yìzhí zǒudào qiánfāng nàge shízìlùkǒu zài yòu zhuǎn. | Cóng dìtiězhàn chūlái wǎng qián zǒu, dào qiánmiàn de hónglǜdēng lùkǒu jiù xiàng yòu zǒu. |
| 821435 | HSK 3 | `路口` | `example_vi` | Đi thẳng dọc con phố này đến ngã tư phía trước rồi rẽ phải. | Ra khỏi ga tàu điện ngầm đi thẳng, tới ngã tư đèn giao thông phía trước thì rẽ phải. |
| 821436 | HSK 3 | `马` | `example_zh` | 草原上几匹棕色的骏马正在迎着风奔跑。 | 草地上有很多白色的羊，还有黄色的牛和马正在吃草。 |
| 821436 | HSK 3 | `马` | `example_pinyin` | Cǎoyuán shàng jǐ pǐ zōngsè de jùnmǎ zhèngzài yíngzhe fēng bēnpǎo. | Cǎodì shàng yǒu hěn duō báisè de yáng, hái yǒu huángsè de niú hé mǎ zhèngzài chī cǎo. |
| 821436 | HSK 3 | `马` | `example_vi` | Trên thảo nguyên mấy chú ngựa nâu đang chạy băng băng ngược gió. | Trên bãi cỏ có rất nhiều cừu trắng, còn có cả bò và ngựa màu vàng đang ăn cỏ. |
| 821437 | HSK 3 | `马路` | `example_zh` | 过马路之前记得先左右看看有没有转弯的汽车。 | 过马路以前，一定要先看清楚左边和右边。 |
| 821437 | HSK 3 | `马路` | `example_pinyin` | Guò mǎlù zhīqián jìde xiān zuǒyòu kànkan yǒu méiyǒu zhuǎnwān de qìchē. | Guò mǎlù yǐqián, yídìng yào xiān kàn qīngchu zuǒbian hé yòubian. |
| 821437 | HSK 3 | `马路` | `example_vi` | Trước khi sang đường cái nhớ nhìn hai bên xem có xe nào đang rẽ không. | Trước khi sang đường, nhất định phải nhìn rõ bên trái và bên phải trước đã. |
| 821438 | HSK 3 | `马上` | `example_zh` | 请你在大厅座位稍等片刻，服务人员马上就把单子拿过来。 | 你在椅子上等一会儿，老师马上就过来了。 |
| 821438 | HSK 3 | `马上` | `example_pinyin` | Qǐng nǐ zài dàtīng zuòwèi shāoděng piànkè, fúwù rényuán mǎshàng jiù bǎ dānzi náguòlái. | Nǐ zài yǐzi shàng děng yíhuìr, lǎoshī mǎshàng jiù guòlái le. |
| 821438 | HSK 3 | `马上` | `example_vi` | Mời anh ngồi sảnh chờ một chút, nhân viên phục vụ mang hóa đơn ra ngay đây. | Bạn ngồi trên ghế đợi một lát, thầy giáo sẽ qua ngay bây giờ. |
| 821439 | HSK 3 | `毛` | `example_zh` | 这张邮票面值八毛，现在买起来还很便宜。 | 这本新笔记本一共三块五毛钱。 |
| 821439 | HSK 3 | `毛` | `example_pinyin` | Zhè zhāng yóupiào miànzhí bā máo, xiànzài mǎi qǐlái hái hěn piányi. | Zhè běn xīn bǐjìběn yígòng sān kuài wǔ máo qián. |
| 821439 | HSK 3 | `毛` | `example_vi` | Con tem thư này mệnh giá tám hào, bây giờ mua vẫn rất rẻ. | Cuốn sổ tay mới này tổng cộng ba đồng năm hào. |
| 821441 | HSK 3 | `面前` | `example_zh` | 站在陌生观众面前演讲时，深呼吸能帮助你稳住心态。 | 站在老师面前回答问题时，她一点儿也不害怕。 |
| 821441 | HSK 3 | `面前` | `example_pinyin` | Zhàn zài mòshēng guānzhòng miànqián yǎnjiǎng shí, shēnhūxī néng bāngzhù nǐ wěnzhù xīntài. | Zhàn zài lǎoshī miànqián huídá wèntí shí, tā yìdiǎnr yě bú hàipà. |
| 821441 | HSK 3 | `面前` | `example_vi` | Khi đứng trước khán giả xa lạ thuyết trình, hít thở sâu sẽ giúp bạn giữ bình tĩnh. | Khi đứng trước mặt thầy giáo trả lời câu hỏi, cô ấy không hề sợ hãi chút nào. |
| 821442 | HSK 3 | `名单` | `example_zh` | 今年校园歌唱比赛的获奖名单明天上午公布在公告栏。 | 今年运动会比赛的名单明天早上就会出来。 |
| 821442 | HSK 3 | `名单` | `example_pinyin` | Jīnnián xiàoyuán gēchàng bǐsài de huòjiǎng míngdān míngtiān shàngwǔ gōngbù zài gōnggàolán. | Jīnnián yùndònghuì bǐsài de míngdān míngtiān zǎoshang jiù huì chūlái. |
| 821442 | HSK 3 | `名单` | `example_vi` | Danh sách đạt giải cuộc thi hát toàn trường năm nay sáng mai sẽ niêm yết trên bảng tin. | Danh sách thi đấu hội thao năm nay sáng mai sẽ có. |
| 821443 | HSK 3 | `名人` | `example_zh` | 学校邀请了几位本地历史名人来作专题讲座。 | 这本历史书里写了很多有名的中国历史名人。 |
| 821443 | HSK 3 | `名人` | `example_pinyin` | Xuéxiào yāoqǐng le jǐ wèi běndì lìshǐ míngrén lái zuò zhuāntí jiǎngzuò. | Zhè běn lìshǐ shū lǐ xiě le hěn duō yǒumíng de Zhōngguó lìshǐ míngrén. |
| 821443 | HSK 3 | `名人` | `example_vi` | Nhà trường mời vài danh nhân lịch sử địa phương tới thuyết trình chuyên đề. | Trong quyển sách lịch sử này viết về rất nhiều danh nhân lịch sử nổi tiếng Trung Quốc. |
| 821444 | HSK 3 | `明白` | `example_zh` | 经过学长的示范，我终于明白了这道题的关键步骤。 | 王老师刚才说的话，同学们都听明白了吗？ |
| 821444 | HSK 3 | `明白` | `example_pinyin` | Jīngguò xuézhǎng de shìfàn, wǒ zhōngyú míngbai le zhè dào tí de guānjiàn bùzhòu. | Wáng lǎoshī gāngcái shuō de huà, tóngxuémen dōu tīng míngbai le ma? |
| 821444 | HSK 3 | `明白` | `example_vi` | Nhờ anh khóa trên làm mẫu, cuối cùng tôi đã hiểu ra bước mấu chốt của bài toán này. | Lời thầy Vương vừa nói lúc nãy, các bạn học đều nghe hiểu rõ chưa? |
| 821445 | HSK 3 | `男生` | `example_zh` | 操场上那群穿白球衣的男生正在准备比赛。 | 我们班的男生下午常常一块儿去球场踢足球。 |
| 821445 | HSK 3 | `男生` | `example_pinyin` | Cāochǎng shàng nà qún chuān bái qiúyī de nánshēng zhèngzài zhǔnbèi bǐsài. | Wǒmen bān de nánshēng xiàwǔ chángcháng yíkuàir qù qiúchǎng tī zúqiú. |
| 821445 | HSK 3 | `男生` | `example_vi` | Nhóm nam sinh mặc áo đấu trắng trên sân đang chuẩn bị thi đấu. | Các bạn nam lớp chúng tôi buổi chiều hay cùng nhau ra sân đá bóng. |
| 821446 | HSK 3 | `南` | `example_zh` | 坐北朝南的房间冬天晒得到太阳，比较暖和。 | 那间房子的门向南开着，冬天里面一点儿也不冷。 |
| 821446 | HSK 3 | `南` | `example_pinyin` | Zuòběi-cháonán de fángjiān dōngtiān shài dedào tàiyáng, bǐjiào nuǎnhuo. | Nà jiān fángzi de mén xiàng nán kāizhe, dōngtiān lǐmiàn yìdiǎnr yě bù lěng. |
| 821446 | HSK 3 | `南` | `example_vi` | Căn phòng quay mặt hướng nam mùa đông đón được nắng nên khá ấm áp. | Cửa căn nhà kia mở về hướng nam, mùa đông bên trong không lạnh chút nào. |
| 821447 | HSK 3 | `南方` | `example_zh` | 南方空气比较湿润，一年四季常绿的植物很多。 | 春节假期我打算跟家人一起去南方旅游几天。 |
| 821447 | HSK 3 | `南方` | `example_pinyin` | Nánfāng kōngqì bǐjiào shīrùn, yì nián sì jì chánglǜ de zhíwù hěn duō. | Chūnjié jiàqī wǒ dǎsuàn gēn jiārén yìqǐ qù nánfāng lǚyóu jǐ tiān. |
| 821447 | HSK 3 | `南方` | `example_vi` | Khí hậu miền Nam khá ẩm ướt, thực vật xanh quanh năm rất phong phú. | Kỳ nghỉ Tết tôi dự định cùng gia đình đi du lịch miền Nam mấy ngày. |
| 821448 | HSK 3 | `难` | `example_zh` | 万事开头难，只要坚持过最初三个月就会轻松很多。 | 刚开始学汉字时觉得有点儿难，后来习惯了就容易多了。 |
| 821448 | HSK 3 | `难` | `example_pinyin` | Wànshì kāitóu nán, zhǐyào jiānchí guò zuìchū sān gè yuè jiù huì qīngsōng hěn duō. | Gāng kāishǐ xué Hànzì shí juéde yǒudiǎnr nán, hòulái xíguàn le jiù róngyì duō le. |
| 821448 | HSK 3 | `难` | `example_vi` | Vạn sự khởi đầu nan, chỉ cần kiên trì vượt qua ba tháng đầu là sẽ nhẹ nhàng hơn nhiều. | Lúc mới học chữ Hán thấy hơi khó một chút, sau này quen rồi thì dễ hơn nhiều. |
| 821449 | HSK 3 | `难过` | `example_zh` | 小猫走丢的那两天，妹妹伤心难过得饭都吃不下。 | 听到那只可爱的小猫丢了，妹妹心里非常难过。 |
| 821449 | HSK 3 | `难过` | `example_pinyin` | Xiǎo māo zǒudiū de nà liǎng tiān, mèimei shāngxīn nánguò de fàn dōu chībuxià. | Tīngdào nà zhī kě'ài de xiǎo māo diū le, mèimei xīn lǐ fēicháng nánguò. |
| 821449 | HSK 3 | `难过` | `example_vi` | Mấy hôm chú mèo bị lạc, em gái buồn bã đến nỗi ăn cơm không nuốt nổi. | Nghe tin chú mèo con đáng yêu bị lạc mất, trong lòng em gái buồn bã lắm. |
| 821450 | HSK 3 | `难看` | `example_zh` | 字写得慢一点儿没关系，总比写得乱七八糟难看强。 | 这件大衣的颜色有点儿难看，换那件白色的吧。 |
| 821450 | HSK 3 | `难看` | `example_pinyin` | Zì xiě de màn yìdiǎnr méi guānxi, zǒng bǐ xiě de luànqībāzāo nánkàn qiáng. | Zhè jiàn dàyī de yánsè yǒudiǎnr nánkàn, huàn nà jiàn báisè de ba. |
| 821450 | HSK 3 | `难看` | `example_vi` | Viết chữ chậm một chút không sao, còn hơn viết nguệch ngoạc khó nhìn. | Màu chiếc áo khoác này trông hơi xấu, đổi sang chiếc màu trắng kia đi. |
| 821451 | HSK 3 | `难题` | `example_zh` | 这道难题我们讨论了半小时才找到解题思路。 | 他想了半天，还是没有想出这个数学难题的办法。 |
| 821451 | HSK 3 | `难题` | `example_pinyin` | Zhè dào nántí wǒmen tǎolùn le bàn xiǎoshí cái zhǎodào jiětí sīlù. | Tā xiǎng le bàntiān, háishi méiyǒu xiǎngchū zhège shùxué nántí de bànfǎ. |
| 821451 | HSK 3 | `难题` | `example_vi` | Bài toán khó này tụi mình thảo luận nửa tiếng mới tìm ra hướng giải. | Cậu ấy suy nghĩ cả buổi mà vẫn chưa tìm ra cách giải bài toán khó này. |
| 821452 | HSK 3 | `难听` | `example_zh` | 虽然那几句实话听起来有些难听，但确实是为了你好。 | 虽然她说的话有点儿难听，但其实她是为了大家好。 |
| 821452 | HSK 3 | `难听` | `example_pinyin` | Suīrán nà jǐ jù shíhuà tīng qǐlái yǒuxiē nántīng, dàn quèshí shì wèile nǐ hǎo. | Suīrán tā shuō de huà yǒudiǎnr nántīng, dàn qíshí tā shì wèile dàjiā hǎo. |
| 821452 | HSK 3 | `难听` | `example_vi` | Tuy mấy câu nói thật đó nghe hơi chói tai, nhưng thực sự là vì muốn tốt cho bạn. | Tuy lời cô ấy nói hơi khó nghe, nhưng thực ra cô ấy chỉ vì muốn tốt cho mọi người. |
| 821453 | HSK 3 | `年级` | `example_zh` | 她在大学二年级时去上海当过半年交换生。 | 妹妹今年上小学三年级，弟弟上一年级。 |
| 821453 | HSK 3 | `年级` | `example_pinyin` | Tā zài dàxué èr niánjí shí qù Shànghǎi dāngguò bàn nián jiāohuànshēng. | Mèimei jīnnián shàng xiǎoxué sān niánjí, dìdi shàng yī niánjí. |
| 821453 | HSK 3 | `年级` | `example_vi` | Hồi năm hai đại học cô ấy từng sang Thượng Hải làm sinh viên trao đổi nửa năm. | Em gái năm nay học lớp ba tiểu học, em trai học lớp một. |
| 821454 | HSK 3 | `年轻` | `example_zh` | 爷爷虽然七十多岁了，心态依然像年轻人一样。 | 王老师非常年轻，但是她教汉语已经好几年了。 |
| 821454 | HSK 3 | `年轻` | `example_pinyin` | Yéye suīrán qīshí duō suì le, xīntài yīrán xiàng niánqīngrén yíyàng. | Wáng lǎoshī fēicháng niánqīng, dànshì tā jiāo Hànyǔ yǐjīng hǎo jǐ nián le. |
| 821454 | HSK 3 | `年轻` | `example_vi` | Ông nội tuy đã hơn bảy mươi tuổi nhưng tâm hồn vẫn tươi trẻ như thanh niên. | Cô Vương rất trẻ, nhưng cô đã dạy tiếng Hán mấy năm rồi. |
| 821455 | HSK 3 | `牛` | `example_zh` | 远处的山坡上有几头黑白花色的奶牛在吃草。 | 草地上有很多白色的羊，还有黄色的牛正在吃草。 |
| 821455 | HSK 3 | `牛` | `example_pinyin` | Yuǎnchù de shānpō shàng yǒu jǐ tóu hēibái huāsè de nǎiniú zài chī cǎo. | Cǎodì shàng yǒu hěn duō báisè de yáng, hái yǒu huángsè de niú zhèngzài chī cǎo. |
| 821455 | HSK 3 | `牛` | `example_vi` | Trên sườn núi đằng xa có mấy con bò sữa khoang đen trắng đang gặm cỏ. | Trên bãi cỏ có nhiều cừu trắng, còn có bò vàng đang gặm cỏ. |
| 821456 | HSK 3 | `女生` | `example_zh` | 我们班的女生几乎都对书法非常感兴趣。 | 我们班的女生几乎都喜欢听音乐和跳舞。 |
| 821456 | HSK 3 | `女生` | `example_pinyin` | Wǒmen bān de nǚshēng jīhū dōu duì shūfǎ fēicháng gǎn xìngqù. | Wǒmen bān de nǚshēng jīhū dōu xǐhuan tīng yīnyuè hé tiàowǔ. |
| 821456 | HSK 3 | `女生` | `example_vi` | Các bạn nữ lớp tôi hầu như ai cũng rất hứng thú với thư pháp. | Các bạn nữ lớp chúng tôi gần như ai cũng thích nghe nhạc và nhảy múa. |
| 821457 | HSK 3 | `爬` | `example_zh` | 今天停电，提着两大袋菜爬六楼真把人累坏了。 | 今天电梯坏了，大家只能自己爬楼梯上六楼。 |
| 821457 | HSK 3 | `爬` | `example_pinyin` | Jīntiān tíngdiàn, tízhe liǎng dà dài cài pá liù lóu zhēn bǎ rén lèihuài le. | Jīntiān diàntī huài le, dàjiā zhǐ néng zìjǐ pá lóutī shàng liù lóu. |
| 821457 | HSK 3 | `爬` | `example_vi` | Hôm nay mất điện, xách hai túi thức ăn to leo sáu tầng lầu mệt bở hơi tai. | Hôm nay thang máy hỏng rồi, mọi người đành tự leo cầu thang bộ lên tầng sáu. |
| 821458 | HSK 3 | `怕` | `example_zh` | 只要心里有充分准备，就不怕站在台上面对大家。 | 今天外面的风太大了，我怕下午还会下大雨。 |
| 821458 | HSK 3 | `怕` | `example_pinyin` | Zhǐyào xīn lǐ yǒu chōngfèn zhǔnbèi, jiù bú pà zhàn zài tái shàng miànduì dàjiā. | Jīntiān wàimiàn de fēng tài dà le, wǒ pà xiàwǔ hái huì xià dàyǔ. |
| 821458 | HSK 3 | `怕` | `example_vi` | Chỉ cần trong lòng đã chuẩn bị kỹ càng thì không ngại đứng trên sân khấu đối diện mọi người. | Hôm nay bên ngoài gió to quá, mình e chiều nay còn mưa lớn nữa đấy. |
| 821459 | HSK 3 | `拍照` | `example_zh` | 春天樱花盛开的时候，总有许多游人在树下拍照留念。 | 秋天公园里的花这么好看，我们一块儿去拍照吧！ |
| 821459 | HSK 3 | `拍照` | `example_pinyin` | Chūntiān yīnghuā shèngkāi de shíhou, zǒng yǒu xǔduō yóurén zài shù xià pāizhào liúniàn. | Qiūtiān gōngyuán lǐ de huā zhème hǎokàn, wǒmen yíkuàir qù pāizhào ba! |
| 821459 | HSK 3 | `拍照` | `example_vi` | Mùa xuân khi hoa anh đào nở rộ, luôn có nhiều du khách chụp ảnh kỷ niệm dưới gốc cây. | Mùa thu hoa trong công viên đẹp thế này, tụi mình cùng đi chụp ảnh đi! |
| 821460 | HSK 3 | `盘子` | `example_zh` | 服务员手里稳稳地端着好几个装满菜的盘子。 | 桌子上放着三个白色的盘子和四个干净的碗。 |
| 821460 | HSK 3 | `盘子` | `example_pinyin` | Fúwùyuán shǒu lǐ wěnwěn de duānzhe hǎo jǐ gè zhuāngmǎn cài de pánzi. | Zhuōzi shàng fàngzhe sān gè báisè de pánzi hé sì gè gānjìng de wǎn. |
| 821460 | HSK 3 | `盘子` | `example_vi` | Nhân viên phục vụ bưng trên tay rất vững mấy chiếc đĩa đầy ắp thức ăn. | Trên bàn có đặt ba chiếc đĩa màu trắng và bốn chiếc bát sạch sẽ. |
| 821461 | HSK 3 | `胖` | `example_zh` | 这只橘猫天天睡懒觉，越吃越胖了。 | 这只小猫天天吃饭就睡觉，越来越胖了。 |
| 821461 | HSK 3 | `胖` | `example_pinyin` | Zhè zhī júmāo tiāntiān shuì lǎnjiào, yuè chī yuè pàng le. | Zhè zhī xiǎo māo tiāntiān chīfàn jiù shuìjiào, yuèláiyuè pàng le. |
| 821461 | HSK 3 | `胖` | `example_vi` | Chú mèo cam này ngày nào cũng ngủ nướng, càng ăn càng béo tròn ra. | Chú mèo con này ngày nào ăn xong cũng lăn ra ngủ, càng lúc càng mũm mĩm. |
| 821462 | HSK 3 | `啤酒` | `example_zh` | 看球赛的时候大家吃着花生，喝着冰镇啤酒。 | 如果明天早上还要上班，今天晚上就别喝太多啤酒了。 |
| 821462 | HSK 3 | `啤酒` | `example_pinyin` | Kàn qiúsài de shíhou dàjiā chīzhe huāshēng, hēzhe bīngzhèn píjiǔ. | Rúguǒ míngtiān zǎoshang hái yào shàngbān, jīntiān wǎnshang jiù bié hē tài duō píjiǔ le. |
| 821462 | HSK 3 | `啤酒` | `example_vi` | Lúc xem bóng đá mọi người vừa ăn lạc vừa uống bia ướp lạnh. | Nếu sáng mai vẫn phải đi làm, tối nay đừng uống quá nhiều bia nhé. |
| 821463 | HSK 3 | `平时` | `example_zh` | 平时每天养成按时复盘的好习惯，考前就不用熬夜突击了。 | 平时每天坚持复习，考试前就不用那么着急了。 |
| 821463 | HSK 3 | `平时` | `example_pinyin` | Píngshí měitiān yǎngchéng ànshí fùpán de hǎo xíguàn, kǎoqián jiù búyòng áoyè tūjī le. | Píngshí měitiān jiānchí fùxí, kǎoshì qián jiù búyòng nàme zháojí le. |
| 821463 | HSK 3 | `平时` | `example_vi` | Ngày thường rèn thói quen tổng kết đúng hạn thì trước kỳ thi khỏi phải thức đêm ôn gấp. | Ngày thường kiên trì ôn tập mỗi ngày thì trước khi thi khỏi phải sốt ruột thế. |
| 821464 | HSK 3 | `瓶子` | `example_zh` | 用完的塑料矿泉水瓶子请放进可回收垃圾桶。 | 桌子上那个绿色的瓶子里有很多漂亮的花。 |
| 821464 | HSK 3 | `瓶子` | `example_pinyin` | Yòngwán de sùliào kuàngquánshuǐ píngzi qǐng fàngjìn kěhuíshōu lājītǒng. | Zhuōzi shàng nàge lǜsè de píngzi lǐ yǒu hěn duō piàoliang de huā. |
| 821464 | HSK 3 | `瓶子` | `example_vi` | Vỏ chai nước khoáng nhựa dùng xong xin bỏ vào thùng rác tái chế. | Trong chiếc bình màu xanh lá trên bàn kia có rất nhiều hoa đẹp. |
| 821465 | HSK 3 | `其他` | `example_zh` | 除了参加合唱团以外，他平时还报名了其他几门兴趣班。 | 除了游泳以外，他还喜欢踢足球和打篮球等其他运动。 |
| 821465 | HSK 3 | `其他` | `example_pinyin` | Chúle cānjiā héchàngtuán yǐwài, tā píngshí hái bàomíng le qítā jǐ mén xìngqùbān. | Chúle yóuyǒng yǐwài, tā hái xǐhuan tī zúqiú hé dǎ lánqiú děng qítā yùndòng. |
| 821465 | HSK 3 | `其他` | `example_vi` | Ngoài tham gia đội hợp xướng, ngày thường cậu ấy còn đăng ký vài lớp năng khiếu khác. | Ngoài bơi lội ra, cậu ấy còn thích các môn thể thao khác như đá bóng và bóng rổ. |
| 821466 | HSK 3 | `骑` | `example_zh` | 小时候爸爸经常在星期天教我骑二轮自行车。 | 妹妹小时候不会骑自行车，后来爸爸教了她几天。 |
| 821466 | HSK 3 | `骑` | `example_pinyin` | Xiǎoshíhou bàba jīngcháng zài xīngqītiān jiāo wǒ qí èrlún zìxíngchē. | Mèimei xiǎoshíhou bú huì qí zìxíngchē, hòulái bàba jiāo le tā jǐ tiān. |
| 821466 | HSK 3 | `骑` | `example_vi` | Hồi nhỏ vào Chủ nhật bố hay dạy tôi tập đi xe đạp hai bánh. | Hồi nhỏ em gái không biết đi xe đạp, sau này bố đã dạy em mấy hôm. |
| 821467 | HSK 3 | `起` | `example_zh` | 从下周一早上起，图书馆将延长晚间开放时间至十点。 | 从下星期一起，学校图书馆早上七点半开门。 |
| 821467 | HSK 3 | `起` | `example_pinyin` | Cóng xià zhōuyī zǎoshang qǐ, túshūguǎn jiāng yáncháng wǎnjiān kāifàng shíjiān zhì shí diǎn. | Cóng xià xīngqīyī qǐ, xuéxiào túshūguǎn zǎoshang qī diǎn bàn kāimén. |
| 821467 | HSK 3 | `起` | `example_vi` | Bắt đầu từ sáng thứ Hai tới, thư viện sẽ kéo dài giờ mở cửa buổi tối tới mười giờ. | Bắt đầu từ thứ Hai tuần sau, thư viện trường mở cửa lúc bảy giờ rưỡi sáng. |
| 821468 | HSK 3 | `起飞` | `example_zh` | 航班将于十五分钟后起飞，请各位乘客系好安全带。 | 飞机还有十五分钟就要起飞了，请大家快一点儿检票。 |
| 821468 | HSK 3 | `起飞` | `example_pinyin` | Hángbān jiāng yú shíwǔ fēnzhōng hòu qǐfēi, qǐng gèwèi chéngkè jìhǎo ānquándài. | Fēijī hái yǒu shíwǔ fēnzhōng jiù yào qǐfēi le, qǐng dàjiā kuài yìdiǎnr jiǎnpiào. |
| 821468 | HSK 3 | `起飞` | `example_vi` | Chuyến bay sẽ cất cánh sau mười lăm phút nữa, xin quý khách thắt dây an toàn. | Máy bay chỉ còn mười lăm phút nữa là cất cánh, mời mọi người soát vé nhanh một chút. |
| 821469 | HSK 3 | `汽车` | `example_zh` | 这条新建的高速公路大大缩短了两座城市的汽车通行时间。 | 马路上现在有好多黑色的汽车和白色的公交车。 |
| 821469 | HSK 3 | `汽车` | `example_pinyin` | Zhè tiáo xīnjiàn de gāosù gōnglù dàdà suōduǎn le liǎng zuò chéngshì de qìchē tōngxíng shíjiān. | Mǎlù shàng xiànzài yǒu hǎoduō hēisè de qìchē hé báisè de gōngjiāochē. |
| 821469 | HSK 3 | `汽车` | `example_vi` | Tuyến cao tốc mới xây này rút ngắn đáng kể thời gian đi ô tô giữa hai thành phố. | Trên đường lớn hiện giờ có rất nhiều ô tô màu đen và xe buýt màu trắng. |
| 821470 | HSK 3 | `铅笔` | `example_zh` | 弟弟喜欢用彩色铅笔在画本上画太阳和小鸟。 | 小学生常用黑色的铅笔学写汉字。 |
| 821470 | HSK 3 | `铅笔` | `example_pinyin` | Dìdi xǐhuan yòng cǎisè qiānbǐ zài huàběn shàng huà tàiyáng hé xiǎoniǎo. | Xiǎoxuéshēng cháng yòng hēisè de qiānbǐ xué xiě Hànzì. |
| 821470 | HSK 3 | `铅笔` | `example_vi` | Em trai thích dùng bút chì màu vẽ mặt trời và chim chóc lên vở tập vẽ. | Học sinh tiểu học hay dùng bút chì màu đen tập viết chữ Hán. |
| 821471 | HSK 3 | `前年` | `example_zh` | 哥哥前年考上了研究生，明年夏天就要毕业了。 | 姐姐前年考上了北京的一家好大学。 |
| 821471 | HSK 3 | `前年` | `example_pinyin` | Gēge qiánnián kǎoshàng le yánjiūshēng, míngnián xiàtiān jiù yào bìyè le. | Jiějie qiánnián kǎoshàng le Běijīng de yì jiā hǎo dàxué. |
| 821471 | HSK 3 | `前年` | `example_vi` | Anh trai năm kia thi đỗ cao học, mùa hè sang năm là tốt nghiệp rồi. | Chị gái năm kia đã thi đỗ một trường đại học tốt ở Bắc Kinh. |
| 821472 | HSK 3 | `前天` | `example_zh` | 前天下了一场及时春雨，空气一下子清净了不少。 | 前天上午下了好几个小时大雨，今天终于晴了。 |
| 821472 | HSK 3 | `前天` | `example_pinyin` | Qiántiān xià le yì chǎng jíshí chūnyǔ, kōngqì yíxiàzi qīngjìng le bù shǎo. | Qiántiān shàngwǔ xià le hǎo jǐ gè xiǎoshí dàyǔ, jīntiān zhōngyú qíng le. |
| 821472 | HSK 3 | `前天` | `example_vi` | Hôm kia có một trận mưa xuân đúng lúc, không khí trong trẻo hẳn lên. | Sáng hôm kia mưa to suốt mấy tiếng liền, hôm nay cuối cùng trời cũng hửng nắng. |
| 821473 | HSK 3 | `清楚` | `example_zh` | 抱歉，电话里信号有点儿弱，我没听清楚您刚才说的话。 | 对不起，外面的风声太大，我刚才没有听清楚您的话。 |
| 821473 | HSK 3 | `清楚` | `example_pinyin` | Bàoqiàn, diànhuà lǐ xìnhào yǒudiǎnr ruò, wǒ méi tīng qīngchu nín gāngcái shuō de huà. | Duìbuqǐ, wàimiàn de fēngshēng tài dà, wǒ gāngcái méiyǒu tīng qīngchu nín de huà. |
| 821473 | HSK 3 | `清楚` | `example_vi` | Xin lỗi, tín hiệu điện thoại hơi yếu nên tôi nghe chưa rõ lời ngài vừa nói. | Xin lỗi, ngoài trời tiếng gió lớn quá, lúc nãy tôi nghe chưa rõ lời của ngài. |
| 821474 | HSK 3 | `请假` | `example_zh` | 今天早上有点儿发烧，我得给老师发消息请一天假。 | 弟弟今天感冒发烧了，所以向老师请假一天。 |
| 821474 | HSK 3 | `请假` | `example_pinyin` | Jīntiān zǎoshang yǒudiǎnr fāshāo, wǒ děi gěi lǎoshī fā xiāoxi qǐng yì tiān jià. | Dìdi jīntiān gǎnmào fāshāo le, suǒyǐ xiàng lǎoshī qǐngjià yì tiān. |
| 821474 | HSK 3 | `请假` | `example_vi` | Sáng nay người hơi sốt nên mình phải nhắn tin xin thầy nghỉ phép một ngày. | Hôm nay em trai bị cảm sốt rồi nên xin thầy nghỉ phép một ngày. |
| 821475 | HSK 3 | `请客` | `example_zh` | 今天是我发第一笔工资的日子，我请客，大家别客气！ | 今天是我妈妈的生日，我请客，大家多吃一点儿菜！ |
| 821475 | HSK 3 | `请客` | `example_pinyin` | Jīntiān shì wǒ fā dì yī bǐ gōngzī de rìzi, wǒ qǐngkè, dàjiā bié kèqi! | Jīntiān shì wǒ māma de shēngrì, wǒ qǐngkè, dàjiā duō chī yìdiǎnr cài! |
| 821475 | HSK 3 | `请客` | `example_vi` | Hôm nay là ngày mình lĩnh tháng lương đầu tiên, mình khao nhé, mọi người đừng ngại! | Hôm nay là sinh nhật mẹ tôi, tôi khao nhé, mọi người ăn thêm nhiều món nữa đi! |
| 821476 | HSK 3 | `秋天` | `example_zh` | 秋天的香山满山红叶，周末游客特别多。 | 秋天到了，天气变得很凉快，真舒服！ |
| 821476 | HSK 3 | `秋天` | `example_pinyin` | Qiūtiān de Xiāngshān mǎnshān hóngyè, zhōumò yóukè tèbié duō. | Qiūtiān dào le, tiānqì biànde hěn liángkuai, zhēn shūfu! |
| 821476 | HSK 3 | `秋天` | `example_vi` | Hương Sơn vào mùa thu lá đỏ rợp núi, cuối tuần du khách cực kỳ đông. | Mùa thu tới rồi, thời tiết trở nên thật mát mẻ, dễ chịu quá! |
| 821477 | HSK 3 | `球场` | `example_zh` | 傍晚时分，小区附近的免费球场上总是最热闹。 | 每天下午四点以后，学校的球场上都有很多男生在踢足球。 |
| 821477 | HSK 3 | `球场` | `example_pinyin` | Bàngwǎn shífēn, xiǎoqū fùjìn de miǎnfèi qiúchǎng shàng zǒngshì zuì rènao. | Měitiān xiàwǔ sì diǎn yǐhòu, xuéxiào de qiúchǎng shàng dōu yǒu hěn duō nánshēng zài tī zúqiú. |
| 821477 | HSK 3 | `球场` | `example_vi` | Lúc chiều tà, sân bóng miễn phí gần khu dân cư bao giờ cũng nhộn nhịp nhất. | Sau bốn giờ chiều mỗi ngày, trên sân bóng trường học đều có nhiều nam sinh đá bóng. |
| 821478 | HSK 3 | `裙子` | `example_zh` | 这条淡黄色的裙子穿在她身上显得特别年轻。 | 姐姐今天穿了一条白色的裙子，看起来非常年轻。 |
| 821478 | HSK 3 | `裙子` | `example_pinyin` | Zhè tiáo dànhuángsè de qúnzi chuān zài tā shēnshang xiǎnde tèbié niánqīng. | Jiějie jīntiān chuān le yì tiáo báisè de qúnzi, kàn qǐlái fēicháng niánqīng. |
| 821478 | HSK 3 | `裙子` | `example_vi` | Chiếc váy màu vàng nhạt này cô ấy mặc lên trông rất trẻ trung. | Chị gái hôm nay mặc một chiếc váy màu trắng, trông rất trẻ trung. |
| 821479 | HSK 3 | `然后` | `example_zh` | 早上我先绕着湖边慢跑二十分钟，然后再回家吃早饭。 | 早上我先去公园跑步半小时，然后回家吃早饭。 |
| 821479 | HSK 3 | `然后` | `example_pinyin` | Zǎoshang wǒ xiān ràozhe húbiān mànpǎo èrshí fēnzhōng, ránhòu zài huíjiā chī zǎofàn. | Zǎoshang wǒ xiān qù gōngyuán pǎobù bàn xiǎoshí, ránhòu huíjiā chī zǎofàn. |
| 821479 | HSK 3 | `然后` | `example_vi` | Buổi sáng tôi chạy bộ chậm quanh hồ hai mươi phút trước, sau đó về nhà ăn sáng. | Buổi sáng tôi ra công viên chạy bộ nửa tiếng trước, sau đó về nhà ăn sáng. |
| 821480 | HSK 3 | `认得` | `example_zh` | 六年没见，你变化太大了，我差点儿没认得出来！ | 这么多年不见，你变化真大，我刚才差不多没有认得你！ |
| 821480 | HSK 3 | `认得` | `example_pinyin` | Liù nián méi jiàn, nǐ biànhuà tài dà le, wǒ chàdiǎnr méi rènde chūlái! | Zhème duō nián bú jiàn, nǐ biànhuà zhēn dà, wǒ gāngcái chàbuduō méiyǒu rènde nǐ! |
| 821480 | HSK 3 | `认得` | `example_vi` | Sáu năm không gặp, cậu thay đổi nhiều quá, tớ suýt nữa không nhận ra luôn! | Bao nhiêu năm không gặp, cậu thay đổi nhiều quá, lúc nãy tớ suýt chút nữa không nhận ra luôn! |
| 821481 | HSK 3 | `认为` | `example_zh` | 很多语言老师认为每天大声朗读有助于培养语感。 | 老师认为只要每天坚持读课文，就能提高汉语水平。 |
| 821481 | HSK 3 | `认为` | `example_pinyin` | Hěn duō yǔyán lǎoshī rènwéi měitiān dàshēng lǎngdú yǒuzhùyú péiyǎng yǔgǎn. | Lǎoshī rènwéi zhǐyào měitiān jiānchí dú kèwén, jiù néng tígāo Hànyǔ shuǐpíng. |
| 821481 | HSK 3 | `认为` | `example_vi` | Nhiều giáo viên ngôn ngữ cho rằng đọc to mỗi ngày giúp hình thành cảm thức ngôn ngữ. | Thầy giáo cho rằng chỉ cần mỗi ngày kiên trì đọc bài khóa thì sẽ nâng cao được trình độ tiếng Hán. |
| 821482 | HSK 3 | `容易` | `example_zh` | 在手机备忘录里设好提醒，就不容易忘记重要安排。 | 这个汉语问题非常简单，大家很容易就能回答出来。 |
| 821482 | HSK 3 | `容易` | `example_pinyin` | Zài shǒujī bèiwànglù lǐ shèhǎo tíxǐng, jiù bù róngyì wàngjì zhòngyào ānpái. | Zhège Hànyǔ wèntí fēicháng jiǎndān, dàjiā hěn róngyì jiù néng huídá chūlái. |
| 821482 | HSK 3 | `容易` | `example_vi` | Đặt sẵn nhắc nhở trong ghi chú điện thoại thì sẽ đỡ dễ quên lịch trình quan trọng. | Câu hỏi tiếng Hán này rất đơn giản, mọi người dễ dàng trả lời ra ngay. |
| 821483 | HSK 3 | `如果` | `example_zh` | 如果明天上午不下雨，我们就按原计划骑自行车去郊外公园。 | 如果明天上午天气晴，我们就一块儿骑自行车去公园玩。 |
| 821483 | HSK 3 | `如果` | `example_pinyin` | Rúguǒ míngtiān shàngwǔ bú xià yǔ, wǒmen jiù àn yuán jìhuà qí zìxíngchē qù jiāowài gōngyuán. | Rúguǒ míngtiān shàngwǔ tiānqì qíng, wǒmen jiù yíkuàir qí zìxíngchē qù gōngyuán wán. |
| 821483 | HSK 3 | `如果` | `example_vi` | Nếu sáng mai trời không mưa thì tụi mình theo đúng kế hoạch đạp xe ra công viên ngoại ô. | Nếu sáng mai trời nắng đẹp, tụi mình cùng nhau đạp xe ra công viên chơi nhé. |
| 821484 | HSK 3 | `伞` | `example_zh` | 天阴沉沉的，看样子快下雨了，别忘了在包里放把伞。 | 外面的天这么阴，好像快要下雨了，出门记得带一把伞。 |
| 821484 | HSK 3 | `伞` | `example_pinyin` | Tiān yīnchénchén de, kàn yàngzi kuài xià yǔ le, bié wàng le zài bāo lǐ fàng bǎ sǎn. | Wàimiàn de tiān zhème yīn, hǎoxiàng kuàiyào xià yǔ le, chūmén jìde dài yì bǎ sǎn. |
| 821484 | HSK 3 | `伞` | `example_vi` | Trời âm u sầm xì, trông chừng sắp mưa rồi, đừng quên bỏ chiếc ô vào túi nhé. | Ngoài trời âm u thế này, hình như sắp mưa rồi, ra cửa nhớ mang theo một chiếc ô. |
| 821485 | HSK 3 | `扫` | `example_zh` | 弟弟正拿着扫把在院子里扫掉落的树叶。 | 明天家里要来客人，弟弟正在房间里扫地呢。 |
| 821485 | HSK 3 | `扫` | `example_pinyin` | Dìdi zhèng názhe sàobǎ zài yuànzi lǐ sǎo diàoluò de shùyè. | Míngtiān jiālǐ yào lái kèrén, dìdi zhèngzài fángjiān lǐ sǎodì ne. |
| 821485 | HSK 3 | `扫` | `example_vi` | Em trai đang cầm chổi quét lá rụng ngoài sân. | Ngày mai nhà có khách tới chơi, em trai đang quét nhà trong phòng đấy. |
| 821486 | HSK 3 | `沙发` | `example_zh` | 累了一天回到家，坐在软软的沙发上看会儿书很放松。 | 哥哥每天下班回家后，最喜欢坐在沙发上看一会儿书。 |
| 821486 | HSK 3 | `沙发` | `example_pinyin` | Lèi le yì tiān huídào jiā, zuò zài ruǎnruǎn de shāfā shàng kànhuìr shū hěn fàngsōng. | Gēge měitiān xiàbān huíjiā hòu, zuì xǐhuan zuò zài shāfā shàng kàn yíhuìr shū. |
| 821486 | HSK 3 | `沙发` | `example_vi` | Mệt cả ngày về đến nhà, ngồi trên chiếc sô-pha êm ái đọc chút sách thấy thật thư giãn. | Anh trai mỗi ngày tan làm về nhà thích nhất là ngồi trên ghế sô-pha đọc sách một lát. |
| 821487 | HSK 3 | `山` | `example_zh` | 周末我们去爬山锻炼身体，顺便呼吸山里的新鲜空气。 | 星期天天气这么好，咱们一块儿去公园爬山吧！ |
| 821487 | HSK 3 | `山` | `example_pinyin` | Zhōumò wǒmen qù páshān duànliàn shēntǐ, shùnbiàn hūxī shān lǐ de xīnxiān kōngqì. | Xīngqītiān tiānqì zhème hǎo, zánmen yíkuàir qù gōngyuán páshān ba! |
| 821487 | HSK 3 | `山` | `example_vi` | Cuối tuần tụi mình đi leo núi rèn luyện sức khỏe, tiện thể hít thở không khí trong lành. | Chủ nhật thời tiết đẹp thế này, tụi mình cùng nhau đi công viên leo núi nhé! |
| 821488 | HSK 3 | `上衣` | `example_zh` | 这件白色棉质上衣洗完了千万别直接暴晒。 | 这件白色的上衣洗得真干净，也很好看。 |
| 821488 | HSK 3 | `上衣` | `example_pinyin` | Zhè jiàn báisè miánzhì shàngyī xǐwán le qiānwàn bié zhíjiē bàoshài. | Zhè jiàn báisè de shàngyī xǐ de zhēn gānjìng, yě hěn hǎokàn. |
| 821488 | HSK 3 | `上衣` | `example_vi` | Chiếc áo cotton trắng này giặt xong tuyệt đối đừng phơi trực tiếp dưới nắng gắt. | Chiếc áo màu trắng này giặt sạch sẽ thật đấy, trông cũng rất đẹp. |
| 821489 | HSK 3 | `勺子` | `example_zh` | 吃碗里的热粥和汤圆时用勺子最方便。 | 吃热面条儿的时候，我喜欢用筷子和勺子。 |
| 821489 | HSK 3 | `勺子` | `example_pinyin` | Chī wǎn lǐ de rèzhōu hé tāngyuán shí yòng sháozi zuì fāngbiàn. | Chī rè miàntiáor de shíhou, wǒ xǐhuan yòng kuàizi hé sháozi. |
| 821489 | HSK 3 | `勺子` | `example_vi` | Khi ăn cháo nóng và bánh trôi tàu trong bát thì dùng thìa là tiện nhất. | Khi ăn mì nóng, tôi thích dùng đũa và thìa. |
| 821490 | HSK 3 | `身边` | `example_zh` | 外出旅游时记得把重要证件和手机带在身边。 | 去外地旅游时，一定要把护照和手机带在身边。 |
| 821490 | HSK 3 | `身边` | `example_pinyin` | Wàichū lǚyóu shí jìde bǎ zhòngyào zhèngjiàn hé shǒujī dài zài shēnbiān. | Qù wàidì lǚyóu shí, yídìng yào bǎ hùzhào hé shǒujī dài zài shēnbiān. |
| 821490 | HSK 3 | `身边` | `example_vi` | Khi đi du lịch nhớ mang giấy tờ quan trọng và điện thoại bên mình. | Khi đi du lịch tỉnh khác, nhất định phải mang hộ chiếu và điện thoại bên mình. |
| 821491 | HSK 3 | `身高` | `example_zh` | 哥哥高中三年身高长了将近十五厘米。 | 弟弟今年十三岁了，身高已经有一米六了。 |
| 821491 | HSK 3 | `身高` | `example_pinyin` | Gēge gāozhōng sān nián shēngāo zhǎng le jiāngjìn shíwǔ límǐ. | Dìdi jīnnián shísān suì le, shēngāo yǐjīng yǒu yì mǐ liù le. |
| 821491 | HSK 3 | `身高` | `example_vi` | Suốt ba năm cấp ba anh trai cao thêm gần mười lăm xăng-ti-mét. | Em trai năm nay mười ba tuổi rồi, chiều cao đã đạt một mét sáu rồi. |
| 821492 | HSK 3 | `生活` | `example_zh` | 只要用心感受，普通平凡的生活中也能发现很多小快乐。 | 刚来中国的时候不太习惯，现在这里的学习和生活我都非常喜欢。 |
| 821492 | HSK 3 | `生活` | `example_pinyin` | Zhǐyào yòngxīn gǎnshòu, pǔtōng píngfán de shēnghuó zhōng yě néng fāxiàn hěn duō xiǎo kuàilè. | Gāng lái Zhōngguó de shíhou bú tài xíguàn, xiànzài zhèlǐ de xuéxí hé shēnghuó wǒ dōu fēicháng xǐhuan. |
| 821492 | HSK 3 | `生活` | `example_vi` | Chỉ cần cảm nhận bằng trái tim, ngay trong cuộc sống bình dị cũng tìm thấy nhiều niềm vui nhỏ. | Lúc mới sang Trung Quốc chưa quen lắm, bây giờ việc học và cuộc sống ở đây tôi đều rất thích. |
| 821493 | HSK 3 | `生气` | `example_zh` | 误会解释清楚以后，他也就不再跟朋友生气了。 | 弟弟忘了做作业，妈妈看见了有点儿生气。 |
| 821493 | HSK 3 | `生气` | `example_pinyin` | Wùhuì jiěshì qīngchu yǐhòu, tā yě jiù bú zài gēn péngyou shēngqì le. | Dìdi wàng le zuò zuòyè, māma kànjiàn le yǒudiǎnr shēngqì. |
| 821493 | HSK 3 | `生气` | `example_vi` | Khi hiểu lầm được giải thích rõ ràng, cậu ấy cũng không giận bạn nữa. | Em trai quên làm bài tập, mẹ thấy thế nên hơi giận một chút. |
| 821494 | HSK 3 | `声` | `example_zh` | 清晨窗外传来几声清脆的鸟叫，让人心情格外舒畅。 | 大家正在认真复习呢，教室里一点儿声都没有。 |
| 821494 | HSK 3 | `声` | `example_pinyin` | Qīngchén chuāngwài chuánlái jǐ shēng qīngcuì de niǎojiào, ràng rén xīnqíng géwài shūchàng. | Dàjiā zhèngzài rènzhēn fùxí ne, jiàoshì lǐ yìdiǎnr shēng dōu méiyǒu. |
| 821494 | HSK 3 | `声` | `example_vi` | Sáng sớm ngoài cửa sổ vọng vào mấy tiếng chim hót trong trẻo khiến lòng khoan khoái lạ thường. | Mọi người đang chăm chú ôn bài đấy, trong phòng học chẳng có một tiếng động nào. |
| 821495 | HSK 3 | `声音` | `example_zh` | 这支麦克风收音清晰，录出来的声音特别自然。 | 姐姐唱歌的声音非常好听，大家都很喜欢听。 |
| 821495 | HSK 3 | `声音` | `example_pinyin` | Zhè zhī màikèfēng shōuyīn qīngxī, lù chūlái de shēngyīn tèbié zìrán. | Jiějie chànggē de shēngyīn fēicháng hǎotīng, dàjiā dōu hěn xǐhuan tīng. |
| 821495 | HSK 3 | `声音` | `example_vi` | Chiếc micro này thu âm rõ nét, giọng thu được nghe rất tự nhiên. | Giọng hát của chị gái cực kỳ hay, ai cũng rất thích nghe. |
| 821496 | HSK 3 | `世界` | `example_zh` | 互联网拉近了世界各地人们之间沟通的距离。 | 世界上有很多不同的语言和文化，我都很想了解。 |
| 821496 | HSK 3 | `世界` | `example_pinyin` | Hùliánwǎng lājìn le shìjiè gèdì rénmen zhījiān gōutōng de jùlí. | Shìjiè shàng yǒu hěn duō bù tóng de yǔyán hé wénhuà, wǒ dōu hěn xiǎng liǎojiě. |
| 821496 | HSK 3 | `世界` | `example_vi` | Internet đã rút ngắn khoảng cách giao tiếp giữa con người khắp nơi trên thế giới. | Trên thế giới có rất nhiều ngôn ngữ và văn hóa khác nhau, tôi đều rất muốn tìm hiểu. |
| 821497 | HSK 3 | `市` | `example_zh` | 这个周末市中心的文化广场有传统的书画展览。 | 去年妈妈带我去了北京市很多有名的地方玩。 |
| 821497 | HSK 3 | `市` | `example_pinyin` | Zhège zhōumò shìzhōngxīn de wénhuà guǎngchǎng yǒu chuántǒng de shūhuà zhǎnlǎn. | Qùnián māma dài wǒ qù le Běijīng shì hěn duō yǒumíng de dìfang wán. |
| 821497 | HSK 3 | `市` | `example_vi` | Cuối tuần này quảng trường văn hóa trung tâm thành phố có triển lãm thư họa truyền thống. | Năm ngoái mẹ dẫn tôi đi chơi nhiều nơi nổi tiếng ở thành phố Bắc Kinh. |
| 821498 | HSK 3 | `试` | `example_zh` | 这件大衣颜色挺衬您的，您可以进试衣间试一试。 | 这件大衣的颜色非常好看，我想试一试。 |
| 821498 | HSK 3 | `试` | `example_pinyin` | Zhè jiàn dàyī yánsè tǐng chèn nín de, nín kěyǐ jìn shìyījiān shì yi shì. | Zhè jiàn dàyī de yánsè fēicháng hǎokàn, wǒ xiǎng shì yi shì. |
| 821498 | HSK 3 | `试` | `example_vi` | Chiếc áo khoác này màu rất hợp với chị, chị có thể vào phòng thử đồ mặc thử xem sao. | Màu chiếc áo khoác này đẹp quá, mình muốn mặc thử một chút. |
| 821499 | HSK 3 | `室` | `example_zh` | 自习室里非常安静，大家都在埋头阅读课本和做笔记。 | 我们现在要去一楼的会议室开一个重要的会。 |
| 821499 | HSK 3 | `室` | `example_pinyin` | Zìxíshì lǐ fēicháng ānjìng, dàjiā dōu zài máitóu yuèdú kèběn hé zuò bǐjì. | Wǒmen xiànzài yào qù yī lóu de huìyìshì kāi yí gè zhòngyào de huì. |
| 821499 | HSK 3 | `室` | `example_vi` | Trong phòng tự học vô cùng yên tĩnh, ai cũng chăm chú đọc giáo trình và ghi chép. | Bây giờ chúng tôi phải tới phòng họp tầng một để họp một cuộc họp quan trọng. |
| 821500 | HSK 3 | `收` | `example_zh` | 外面似乎要下雨了，快去阳台把晾着的床单收起来。 | 今天下午外面刮大风了，快把外面的衣服收进屋子里吧。 |
| 821500 | HSK 3 | `收` | `example_pinyin` | Wàimiàn sìhū yào xià yǔ le, kuài qù yángtái bǎ liàngzhe de chuángdān shōu qǐlái. | Jīntiān xiàwǔ wàimiàn guā dàfēng le, kuài bǎ wàimiàn de yīfu shōujìn wūzi lǐ ba. |
| 821500 | HSK 3 | `收` | `example_vi` | Ngoài trời hình như sắp mưa rồi, mau ra ban công thu tấm ga giường đang phơi vào đi. | Chiều nay bên ngoài nổi gió lớn rồi, mau thu quần áo ở ngoài vào trong phòng đi. |
| 821501 | HSK 3 | `收到` | `example_zh` | 昨天寄出的明信片，你今天收到了吗？ | 你昨天发给我的邮件，我今天早上已经收到了。 |
| 821501 | HSK 3 | `收到` | `example_pinyin` | Zuótiān jìchū de míngxìnpiàn, nǐ jīntiān shōudào le ma? | Nǐ zuótiān fāgěi wǒ de yóujiàn, wǒ jīntiān zǎoshang yǐjīng shōudào le. |
| 821501 | HSK 3 | `收到` | `example_vi` | Tấm bưu thiếp gửi đi hôm qua, hôm nay bạn đã nhận được chưa? | Email hôm qua bạn gửi cho tôi, sáng nay tôi đã nhận được rồi. |
| 821502 | HSK 3 | `受` | `example_zh` | 这种口味清爽的水果茶非常受年轻消费者欢迎。 | 这位年轻老师讲课特别有意思，非常受学生欢迎。 |
| 821502 | HSK 3 | `受` | `example_pinyin` | Zhè zhǒng kǒuwèi qīngshuǎng de shuǐguǒchá fēicháng shòu niánqīng xiāofèizhě huānyíng. | Zhè wèi niánqīng lǎoshī jiǎngkè tèbié yǒu yìsi, fēicháng shòu xuéshēng huānyíng. |
| 821502 | HSK 3 | `受` | `example_vi` | Loại trà trái cây vị thanh mát này rất được giới trẻ ưa chuộng. | Thầy giáo trẻ này giảng bài cực kỳ thú vị, rất được học sinh yêu mến. |
| 821503 | HSK 3 | `受到` | `example_zh` | 他们热情周到的服务态度受到了每一位客人的好评。 | 这家饭馆热情的服务受到了很多客人的喜欢。 |
| 821503 | HSK 3 | `受到` | `example_pinyin` | Tāmen rèqíng zhōudào de fúwù tàidù shòudào le měi yí wèi kèrén de hǎopíng. | Zhè jiā fànguǎn rèqíng de fúwù shòudào le hěn duō kèrén de xǐhuan. |
| 821503 | HSK 3 | `受到` | `example_vi` | Thái độ phục vụ niềm nở chu đáo của họ nhận được lời khen từ từng vị khách. | Sự phục vụ niềm nở của quán cơm này đã nhận được sự yêu thích của nhiều thực khách. |
| 821504 | HSK 3 | `瘦` | `example_zh` | 他最近坚持跑步减肥，整个人明显瘦了一圈。 | 妹妹最近每天都坚持跑步和游泳，现在瘦了很多。 |
| 821504 | HSK 3 | `瘦` | `example_pinyin` | Tā zuìjìn jiānchí pǎobù jiǎnféi, zhěnggè rén míngxiǎn shòu le yì quān. | Mèimei zuìjìn měitiān dōu jiānchí pǎobù hé yóuyǒng, xiànzài shòu le hěn duō. |
| 821504 | HSK 3 | `瘦` | `example_vi` | Dạo này cậu ấy kiên trì chạy bộ giảm cân nên nhìn gọn đi thấy rõ. | Dạo này ngày nào em gái cũng kiên trì chạy bộ và bơi lội, giờ gầy đi nhiều rồi. |
| 821506 | HSK 3 | `树` | `example_zh` | 院子前面那棵老杨树每年夏天都给我们带来一大片树荫。 | 我们学校前面和花园里都有很多很高的大树。 |
| 821506 | HSK 3 | `树` | `example_pinyin` | Yuànzi qiánmiàn nà kē lǎo yángshù měinián xiàtiān dōu gěi wǒmen dàilái yí dà piàn shùyīn. | Wǒmen xuéxiào qiánmiàn hé huāyuán lǐ dōu yǒu hěn duō hěn gāo de dàshù. |
| 821506 | HSK 3 | `树` | `example_vi` | Cây dương già trước sân mỗi mùa hè đều che bóng râm mát rượi cho cả nhà. | Phía trước trường học và trong vườn hoa nhà trường có rất nhiều cây cổ thụ cao lớn. |
| 821507 | HSK 3 | `数学` | `example_zh` | 哥哥的数学一直很好，常常主动帮同学们讲题。 | 哥哥的数学成绩一直很好，常常帮助弟弟做数学作业。 |
| 821507 | HSK 3 | `数学` | `example_pinyin` | Gēge de shùxué yìzhí hěn hǎo, chángcháng zhǔdòng bāng tóngxuémen jiǎngtí. | Gēge de shùxué chéngjì yìzhí hěn hǎo, chángcháng bāngzhù dìdi zuò shùxué zuòyè. |
| 821507 | HSK 3 | `数学` | `example_vi` | Môn toán của anh trai luôn rất giỏi, hay chủ động giảng bài giúp các bạn. | Thành tích toán học của anh trai luôn rất tốt, anh hay giúp em trai làm bài tập toán. |
| 821508 | HSK 3 | `刷` | `example_zh` | 上地铁时只要拿出交通卡轻轻一刷就能进站。 | 早上起床以后，我先刷牙洗脸，然后再吃早饭。 |
| 821508 | HSK 3 | `刷` | `example_pinyin` | Shàng dìtiě shí zhǐyào náchū jiāotōngkǎ qīngqīng yì shuā jiù néng jìnzhàn. | Zǎoshang qǐchuáng yǐhòu, wǒ xiān shuāyá xǐliǎn, ránhòu zài chī zǎofàn. |
| 821508 | HSK 3 | `刷` | `example_vi` | Khi đi tàu điện ngầm chỉ cần lấy thẻ giao thông quẹt nhẹ là qua cổng ngay. | Buổi sáng thức dậy xong, tôi đánh răng rửa mặt trước rồi mới ăn bữa sáng. |
| 821509 | HSK 3 | `双` | `example_zh` | 我在商场挑了一双轻便透气的黑色跑鞋。 | 我上周在商场买了一双白色的鞋，穿起来特别舒服。 |
| 821509 | HSK 3 | `双` | `example_pinyin` | Wǒ zài shāngchǎng tiāo le yì shuāng qīngbiàn tòuqì de hēisè pǎoxié. | Wǒ shàng zhōu zài shāngchǎng mǎi le yì shuāng báisè de xié, chuān qǐlái tèbié shūfu. |
| 821509 | HSK 3 | `双` | `example_vi` | Mình chọn được một đôi giày chạy bộ màu đen nhẹ và thoáng khí ở trung tâm thương mại. | Tuần trước mình mua một đôi giày màu trắng ở trung tâm thương mại, đi vào rất êm chân. |
| 821510 | HSK 3 | `水平` | `example_zh` | 参加中文角活动以后，他的汉语口语水平进步很大。 | 每天坚持跟中国朋友聊天儿，他的汉语水平提高了很多。 |
| 821510 | HSK 3 | `水平` | `example_pinyin` | Cānjiā Zhōngwénjiǎo huódòng yǐhòu, tā de Hànyǔ kǒuyǔ shuǐpíng jìnbù hěn dà. | Měitiān jiānchí gēn Zhōngguó péngyou liáotiānr, tā de Hànyǔ shuǐpíng tígāo le hěn duō. |
| 821510 | HSK 3 | `水平` | `example_vi` | Sau khi tham gia câu lạc bộ tiếng Trung, trình độ nói của cậu ấy tiến bộ rất nhiều. | Kiên trì trò chuyện cùng bạn Trung Quốc mỗi ngày, trình độ tiếng Hán của cậu ấy tiến bộ rất nhiều. |
| 821511 | HSK 3 | `司机` | `example_zh` | 那位出租车司机非常热情，一路上给我们推荐了不少本地小吃。 | 那位出租车司机非常热情，一路上跟我们聊了好多。 |
| 821511 | HSK 3 | `司机` | `example_pinyin` | Nà wèi chūzūchē sījī fēicháng rèqíng, yílù shàng gěi wǒmen tuījiàn le bù shǎo běndì xiǎochī. | Nà wèi chūzūchē sījī fēicháng rèqíng, yílù shàng gēn wǒmen liáo le hǎoduō. |
| 821511 | HSK 3 | `司机` | `example_vi` | Anh tài xế taxi đó rất nhiệt tình, suốt dọc đường giới thiệu cho tụi mình bao nhiêu món ngon. | Anh tài xế taxi kia rất niềm nở, suốt dọc đường trò chuyện với chúng tôi rất nhiều. |
| 821512 | HSK 3 | `四季` | `example_zh` | 这座南方海岛四季如春，一年到头都可以来度假。 | 我想多了解这里一年四季的天气变化和节日文化。 |
| 821512 | HSK 3 | `四季` | `example_pinyin` | Zhè zuò nánfāng hǎidǎo sìjì rú chūn, yì nián dàotóu dōu kěyǐ lái dùjià. | Wǒ xiǎng duō liǎojiě zhèlǐ yì nián sìjì de tiānqì biànhuà hé jiérì wénhuà. |
| 821512 | HSK 3 | `四季` | `example_vi` | Hòn đảo miền nam này bốn mùa như xuân, quanh năm đều có thể tới nghỉ dưỡng. | Tôi muốn tìm hiểu thêm về sự thay đổi thời tiết bốn mùa và văn hóa lễ hội ở đây. |
| 821513 | HSK 3 | `太阳` | `example_zh` | 早晨太阳照进客厅，给人带来满满一天的能量。 | 今天天气晴，太阳照进房间里，真舒服！ |
| 821513 | HSK 3 | `太阳` | `example_pinyin` | Zǎochén tàiyáng zhàojìn kètīng, gěi rén dàilái mǎnmǎn yì tiān de néngliàng. | Jīntiān tiānqì qíng, tàiyáng zhàojìn fángjiān lǐ, zhēn shūfu! |
| 821513 | HSK 3 | `太阳` | `example_vi` | Buổi sáng ánh nắng mặt trời chiếu vào phòng khách mang lại tràn đầy năng lượng cho cả ngày. | Hôm nay trời nắng đẹp, ánh nắng mặt trời chiếu vào phòng thật dễ chịu! |
| 821514 | HSK 3 | `糖` | `example_zh` | 奶奶做红烧菜时习惯放一小勺糖来提鲜。 | 妈妈让我少吃一点儿糖，因为多吃对牙不好。 |
| 821514 | HSK 3 | `糖` | `example_pinyin` | Nǎinai zuò hóngshāocài shí xíguàn fàng yì xiǎo sháo táng lái tíxiān. | Māma ràng wǒ shǎo chī yìdiǎnr táng, yīnwèi duō chī duì yá bù hǎo. |
| 821514 | HSK 3 | `糖` | `example_vi` | Bà nội khi kho thịt cá hay quen cho một thìa nhỏ đường để dậy vị ngọt. | Mẹ bảo tôi ăn ít kẹo ngọt đi vì ăn nhiều không tốt cho răng. |
| 821515 | HSK 3 | `特别` | `example_zh` | 秋天傍晚吹来的晚风特别凉爽，令人心旷神怡。 | 今天下过雨以后，公园里的花看起来特别好看。 |
| 821515 | HSK 3 | `特别` | `example_pinyin` | Qiūtiān bàngwǎn chuīlái de wǎnfēng tèbié liángshuǎng, lìng rén xīnkuàng-shényí. | Jīntiān xiàguò yǔ yǐhòu, gōngyuán lǐ de huā kàn qǐlái tèbié hǎokàn. |
| 821515 | HSK 3 | `特别` | `example_vi` | Làn gió chiều mùa thu thổi qua cực kỳ mát mẻ, khiến lòng người khoan khoái. | Hôm nay sau trận mưa, hoa trong công viên trông đặc biệt đẹp mắt. |
| 821516 | HSK 3 | `提高` | `example_zh` | 通过大量听写和朗读练习，他的听力水平提高了很多。 | 只要每天认真练习听和说，外语水平一定会很快提高。 |
| 821516 | HSK 3 | `提高` | `example_pinyin` | Tōngguò dàliàng tīngxiě hé lǎngdú liànxí, tā de tīnglì shuǐpíng tígāo le hěn duō. | Zhǐyào měitiān rènzhēn liànxí tīng hé shuō, wàiyǔ shuǐpíng yídìng huì hěn kuài tígāo. |
| 821516 | HSK 3 | `提高` | `example_vi` | Nhờ luyện nghe chép và đọc to rất nhiều, khả năng nghe của cậu ấy nâng cao rõ rệt. | Chỉ cần mỗi ngày chăm chỉ luyện nghe và nói, trình độ ngoại ngữ nhất định sẽ nhanh chóng nâng cao. |
| 821517 | HSK 3 | `体育` | `example_zh` | 每周三节体育课让同学们的体质增强了不少。 | 星期二和星期五上午我们班都有体育课。 |
| 821517 | HSK 3 | `体育` | `example_pinyin` | Měi zhōu sān jié tǐyùkè ràng tóngxuémen de tǐzhì zēngqiáng le bù shǎo. | Xīngqī'èr hé xīngqīwǔ shàngwǔ wǒmen bān dōu yǒu tǐyù kè. |
| 821517 | HSK 3 | `体育` | `example_vi` | Ba tiết thể dục mỗi tuần giúp thể lực của các bạn học sinh khỏe khoắn hơn hẳn. | Sáng thứ Ba và thứ Sáu lớp chúng tôi đều có tiết thể dục. |
| 821518 | HSK 3 | `体育馆` | `example_zh` | 市体育馆里面设有室内游泳池和好几片羽毛球场地。 | 下课以后，小王和小明常常一块儿去体育馆打羽毛球。 |
| 821518 | HSK 3 | `体育馆` | `example_pinyin` | Shì tǐyùguǎn lǐmiàn shèyǒu shìnèi yóuyǒngchí hé hǎo jǐ piàn yǔmáoqiú chǎngdì. | Xiàkè yǐhòu, Xiǎo Wáng hé Xiǎomíng chángcháng yíkuàir qù tǐyùguǎn dǎ yǔmáoqiú. |
| 821518 | HSK 3 | `体育馆` | `example_vi` | Trong nhà thi đấu thành phố có bể bơi trong nhà và mấy sân cầu lông. | Sau giờ tan học, Tiểu Vương và Tiểu Minh hay rủ nhau tới nhà thi đấu đánh cầu lông. |
| 821519 | HSK 3 | `甜` | `example_zh` | 今年秋天这批阳光玫瑰葡萄甜得像蜜一样。 | 今天在超市买的大西瓜非常新鲜，又大又甜。 |
| 821519 | HSK 3 | `甜` | `example_pinyin` | Jīnnián qiūtiān zhè pī yángguāng méiguī pútao tián de xiàng mì yíyàng. | Jīntiān zài chāoshì mǎi de dà xīguā fēicháng xīnxiān, yòu dà yòu tián. |
| 821519 | HSK 3 | `甜` | `example_vi` | Mùa thu năm nay lứa nho mẫu đơn này ngọt lịm như mật vậy. | Quả dưa hấu lớn mua ở siêu thị hôm nay rất tươi ngon, vừa to vừa ngọt. |
| 821520 | HSK 3 | `跳` | `example_zh` | 小朋友们欢快地跟着节拍一边唱歌一边跳着绳。 | 听到明天要去动物园玩，小男孩儿高兴得跳了起来。 |
| 821520 | HSK 3 | `跳` | `example_pinyin` | Xiǎopéngyǒumen huānkuài de gēnzhe jiépāi yìbiān chànggē yìbiān tiàozhe shéng. | Tīngdào míngtiān yào qù dòngwùyuán wán, xiǎo nánháir gāoxìng de tiào le qǐlái. |
| 821520 | HSK 3 | `跳` | `example_vi` | Các bạn nhỏ hào hứng vừa hát vừa nhảy dây theo nhịp điệu. | Nghe tin ngày mai sắp đi chơi sở thú, cậu bé vui mừng đến nỗi nhảy cẫng lên. |
| 821521 | HSK 3 | `听说` | `example_zh` | 听说那家老字号面馆下周要在新小区对面开分店了。 | 听说这家新开的饭馆牛肉面特别好吃，咱们去尝一尝吧。 |
| 821521 | HSK 3 | `听说` | `example_pinyin` | Tīngshuō nà jiā lǎozìhào miànguǎn xià zhōu yào zài xīn xiǎoqū duìmiàn kāi fēndiàn le. | Tīngshuō zhè jiā xīn kāi de fànguǎn niúròumiàn tèbié hǎochī, zánmen qù cháng yi cháng ba. |
| 821521 | HSK 3 | `听说` | `example_vi` | Nghe nói tiệm mì gia truyền kia tuần tới sắp mở chi nhánh đối diện khu chung cư mới. | Nghe nói quán cơm mới mở này món mì bò đặc biệt ngon, tụi mình qua nếm thử nhé. |
| 821522 | HSK 3 | `挺` | `example_zh` | 这家店的位置挺好找的，出了南口过个马路就看见了。 | 这双白色的鞋穿起来挺舒服的，也不贵。 |
| 821522 | HSK 3 | `挺` | `example_pinyin` | Zhè jiā diàn de wèizhi tǐng hǎo zhǎo de, chū le nánkǒu guò gè mǎlù jiù kànjiàn le. | Zhè shuāng báisè de xié chuān qǐlái tǐng shūfu de, yě bú guì. |
| 821522 | HSK 3 | `挺` | `example_vi` | Vị trí quán này cũng dễ tìm lắm, ra cửa nam sang đường một đoạn là thấy ngay. | Đôi giày trắng này đi vào khá êm chân mà lại không đắt. |
| 821523 | HSK 3 | `同事` | `example_zh` | 新来的同事很热情，很快融入了团队。 | 新来的同事小李非常热情，大家都愿意和他一起工作。 |
| 821523 | HSK 3 | `同事` | `example_pinyin` | Xīn lái de tóngshì hěn rèqíng, hěn kuài róngrù le tuánduì. | Xīn lái de tóngshì Xiǎo Lǐ fēicháng rèqíng, dàjiā dōu yuànyì hé tā yìqǐ gōngzuò. |
| 821523 | HSK 3 | `同事` | `example_vi` | Đồng nghiệp mới rất nhiệt tình nên nhanh chóng hòa nhập với cả nhóm. | Đồng nghiệp mới Tiểu Lý rất nhiệt tình, mọi người ai cũng vui vẻ làm việc cùng anh ấy. |
| 821524 | HSK 3 | `同意` | `example_zh` | 经过仔细商量，全家人最终都同意了这个周末的出游计划。 | 关于下星期去南方旅游的打算，爸爸妈妈都同意了。 |
| 821524 | HSK 3 | `同意` | `example_pinyin` | Jīngguò zǐxì shāngliang, quánjiā rén zuìzhōng dōu tóngyì le zhège zhōumò de chūyóu jìhuà. | Guānyú xià xīngqī qù nánfāng lǚyóu de dǎsuàn, bàba māma dōu tóngyì le. |
| 821524 | HSK 3 | `同意` | `example_vi` | Sau khi bàn bạc kỹ, cả nhà cuối cùng đều tán thành kế hoạch dã ngoại cuối tuần này. | Về dự định đi du lịch miền Nam tuần sau, bố mẹ đều đã đồng ý rồi. |
| 821525 | HSK 3 | `头发` | `example_zh` | 刚洗完头发记得先擦干吹干，不要着凉。 | 姐姐那长长的黑色头发真好看。 |
| 821525 | HSK 3 | `头发` | `example_pinyin` | Gāng xǐwán tóufa jìde xiān cāgān chuīgān, búyào zháoliáng. | Jiějie nà chángcháng de hēisè tóufa zhēn hǎokàn. |
| 821525 | HSK 3 | `头发` | `example_vi` | Vừa gội đầu xong nhớ lau khô và sấy khô tóc trước, kẻo bị nhiễm lạnh. | Mái tóc đen dài thướt tha của chị gái đẹp thật đấy. |
| 821526 | HSK 3 | `突然` | `example_zh` | 下午原本晴朗的天空突然乌云密布，转眼就下起雨来。 | 上午天气还很晴，下午怎么突然刮风下雨了呢？ |
| 821526 | HSK 3 | `突然` | `example_pinyin` | Xiàwǔ yuánběn qínglǎng de tiānkōng tūrán wūyún mìbù, zhuǎnyǎn jiù xiàqǐ yǔ lái. | Shàngwǔ tiānqì hái hěn qíng, xiàwǔ zěnme tūrán guāfēng xià yǔ le ne? |
| 821526 | HSK 3 | `突然` | `example_vi` | Chiều nay bầu trời vốn quang đãng bỗng nhiên mây đen kéo tới, thoắt cái đã đổ mưa. | Buổi sáng trời còn rất nắng đẹp, sao buổi chiều tự dưng lại nổi gió đổ mưa thế nhỉ? |
| 821527 | HSK 3 | `图书馆` | `example_zh` | 周末图书馆自习室常常坐满了正在准备考试的同学。 | 周末的时候，很多同学喜欢在学校图书馆安静地看书。 |
| 821527 | HSK 3 | `图书馆` | `example_pinyin` | Zhōumò túshūguǎn zìxíshì chángcháng zuòmǎn le zhèngzài zhǔnbèi kǎoshì de tóngxué. | Zhōumò de shíhou, hěn duō tóngxué xǐhuan zài xuéxiào túshūguǎn ānjìng de kànshū. |
| 821527 | HSK 3 | `图书馆` | `example_vi` | Cuối tuần phòng tự học thư viện thường kín chỗ các bạn sinh viên đang ôn thi. | Dịp cuối tuần, nhiều bạn học thích yên tĩnh đọc sách tại thư viện trường. |
| 821528 | HSK 3 | `腿` | `example_zh` | 第一次一口气爬到山顶，下来后两条腿一直酸疼。 | 昨天爬山爬得太累了，今天上午我的两条腿还有点儿疼。 |
| 821528 | HSK 3 | `腿` | `example_pinyin` | Dì yī cì yìkǒuqì pádào shāndǐng, xiàlái hòu liǎng tiáo tuǐ yìzhí suānténg. | Zuótiān páshān pá de tài lèi le, jīntiān shàngwǔ wǒ de liǎng tiáo tuǐ hái yǒudiǎnr téng. |
| 821528 | HSK 3 | `腿` | `example_vi` | Lần đầu tiên leo một mạch lên đỉnh núi, lúc xuống hai chân cứ nhức mỏi mãi. | Hôm qua leo núi mệt quá, sáng nay hai chân mình vẫn còn hơi nhức mỏi. |
| 821529 | HSK 3 | `外地` | `example_zh` | 过年期间很多在外地工作的年轻人都会回家和父母团聚。 | 春节假期快到了，很多在外地工作的年轻人都要坐高铁回家过年。 |
| 821529 | HSK 3 | `外地` | `example_pinyin` | Guònián qījiān hěn duō zài wàidì gōngzuò de niánqīng rén dōu huì huíjiā hé fùmǔ tuánjù. | Chūnjié jiàqī kuài dào le, hěn duō zài wàidì gōngzuò de niánqīngrén dōu yào zuò gāotiě huíjiā guònián. |
| 821529 | HSK 3 | `外地` | `example_vi` | Dịp Tết nhiều bạn trẻ làm việc ở tỉnh ngoài đều về quê đoàn tụ với bố mẹ. | Kỳ nghỉ Tết sắp tới rồi, nhiều bạn trẻ làm việc ở tỉnh ngoài đều đi tàu cao tốc về quê đón Tết. |
| 821530 | HSK 3 | `外卖` | `example_zh` | 中午学校食堂排队太长，不少同学干脆叫了外卖。 | 今天下雨不方便出门吃饭，我们在手机上点外卖吧！ |
| 821530 | HSK 3 | `外卖` | `example_pinyin` | Zhōngwǔ xuéxiào shítáng páiduì tài cháng, bù shǎo tóngxué gāncuì jiào le wàimài. | Jīntiān xià yǔ bù fāngbiàn chūmén chīfàn, wǒmen zài shǒujī shàng diǎn wàimài ba! |
| 821530 | HSK 3 | `外卖` | `example_vi` | Buổi trưa căng-tin trường xếp hàng dài quá, nhiều bạn bèn đặt đồ ăn giao tới. | Hôm nay trời mưa ra ngoài ăn bất tiện quá, tụi mình đặt đồ ăn giao tới trên điện thoại nhé! |
| 821531 | HSK 3 | `外语` | `example_zh` | 多看原声电影对提高外语听力水平很有帮助。 | 在大学里努力学好外语，对以后的工作非常有帮助。 |
| 821531 | HSK 3 | `外语` | `example_pinyin` | Duō kàn yuánshēng diànyǐng duì tígāo wàiyǔ tīnglì shuǐpíng hěn yǒu bāngzhù. | Zài dàxué lǐ nǔlì xuéhǎo wàiyǔ, duì yǐhòu de gōngzuò fēicháng yǒu bāngzhù. |
| 821531 | HSK 3 | `外语` | `example_vi` | Xem nhiều phim nguyên bản rất hữu ích cho việc nâng cao kỹ năng nghe ngoại ngữ. | Ở đại học chăm chỉ học tốt ngoại ngữ sẽ giúp ích rất nhiều cho công việc sau này. |
| 821532 | HSK 3 | `完成` | `example_zh` | 他在星期五下班前准时完成了本周的工作报告。 | 每天下班以前，爸爸都会认真完成今天的工作。 |
| 821532 | HSK 3 | `完成` | `example_pinyin` | Tā zài xīngqīwǔ xiàbān qián zhǔnshí wánchéng le běn zhōu de gōngzuò bàogào. | Měitiān xiàbān yǐqián, bàba dōu huì rènzhēn wánchéng jīntiān de gōngzuò. |
| 821532 | HSK 3 | `完成` | `example_vi` | Anh ấy đã hoàn thành đúng hạn báo cáo công việc tuần này trước giờ tan làm thứ Sáu. | Hằng ngày trước giờ tan làm, bố đều hoàn thành chỉn chu công việc trong ngày. |
| 821534 | HSK 3 | `晚会` | `example_zh` | 今晚学校礼堂有一场迎接外国留学生的新春晚会。 | 今年的新年晚会上，留学生们准备了唱歌和跳舞节目。 |
| 821534 | HSK 3 | `晚会` | `example_pinyin` | Jīnwǎn xuéxiào lǐtáng yǒu yì chǎng yíngjiē wàiguó liúxuéshēng de xīnchūn wǎnhuì. | Jīnnián de xīnnián wǎnhuì shàng, liúxuéshēngmen zhǔnbèi le chànggē hé tiàowǔ jiémù. |
| 821534 | HSK 3 | `晚会` | `example_vi` | Tối nay hội trường trường có đêm dạ hội đón xuân chào mừng lưu học sinh. | Trong đêm dạ hội năm mới năm nay, các lưu học sinh đã chuẩn bị tiết mục hát và nhảy múa. |
| 821535 | HSK 3 | `碗` | `example_zh` | 妈妈盛了一碗热腾腾的鸡汤端到我面前。 | 哥哥锻炼回来特别饿，一个人吃了两大碗米饭。 |
| 821535 | HSK 3 | `碗` | `example_pinyin` | Māma chéng le yì wǎn rèténgténg de jītāng duāndào wǒ miànqián. | Gēge duànliàn huílái tèbié è, yí gè rén chī le liǎng dàwǎn mǐfàn. |
| 821535 | HSK 3 | `碗` | `example_vi` | Mẹ múc một bát canh gà nóng hổi bưng tới trước mặt tôi. | Anh trai tập luyện về đói cồn cào, một mình ăn hết hai bát cơm đầy. |
| 821536 | HSK 3 | `网球` | `example_zh` | 她从小开始练网球，发球技术既稳定又有力。 | 妈妈每个星期天上午都和同事在体育馆打网球。 |
| 821536 | HSK 3 | `网球` | `example_pinyin` | Tā cóngxiǎo kāishǐ liàn wǎngqiú, fāqiú jìshù jì wěndìng yòu yǒulì. | Māma měi gè xīngqītiān shàngwǔ dōu hé tóngshì zài tǐyùguǎn dǎ wǎngqiú. |
| 821536 | HSK 3 | `网球` | `example_vi` | Cô ấy tập quần vợt từ nhỏ, kỹ thuật giao bóng vừa ổn định vừa uy lực. | Sáng Chủ nhật hằng tuần mẹ đều đánh quần vợt ở nhà thi đấu cùng đồng nghiệp. |
| 821537 | HSK 3 | `网站` | `example_zh` | 老师推荐了几个免费学习汉语发音的权威网站。 | 王老师给我们介绍了几个对学习汉语很有用的网站。 |
| 821537 | HSK 3 | `网站` | `example_pinyin` | Lǎoshī tuījiàn le jǐ gè miǎnfèi xuéxí Hànyǔ fāyīn de quánwēi wǎngzhàn. | Wáng lǎoshī gěi wǒmen jièshào le jǐ gè duì xuéxí Hànyǔ hěn yǒuyòng de wǎngzhàn. |
| 821537 | HSK 3 | `网站` | `example_vi` | Thầy giáo giới thiệu vài trang web uy tín học phát âm tiếng Trung miễn phí. | Thầy Vương đã giới thiệu cho chúng tôi mấy trang web rất hữu ích cho việc học tiếng Hán. |
| 821538 | HSK 3 | `忘记` | `example_zh` | 走出家门前请确认一遍，可千万别忘记带身份证件和车票。 | 出门以前记得看一看桌子上面，别忘记带手机和伞。 |
| 821538 | HSK 3 | `忘记` | `example_pinyin` | Zǒuchū jiāmén qián qǐng quèrèn yí biàn, kě qiānwàn bié wàngjì dài shēnfèn zhèngjiàn hé chēpiào. | Chūmén yǐqián jìde kàn yi kàn zhuōzi shàngmiàn, bié wàngjì dài shǒujī hé sǎn. |
| 821538 | HSK 3 | `忘记` | `example_vi` | Trước khi ra khỏi nhà kiểm tra lại một lượt nhé, đừng quên giấy tờ tùy thân và vé xe. | Trước khi ra khỏi nhà nhớ liếc qua mặt bàn, đừng quên mang theo điện thoại và ô. |
| 821539 | HSK 3 | `卫生间` | `example_zh` | 刚搬进来的房子采光好，卫生间也干湿分离。 | 不好意思，请问这家商店里的卫生间在哪边？ |
| 821539 | HSK 3 | `卫生间` | `example_pinyin` | Gāng bān jìnlai de fángzi cǎiguāng hǎo, wèishēngjiān yě gānshī fēnlí. | Bù hǎoyìsi, qǐngwèn zhè jiā shāngdiàn lǐ de wèishēngjiān zài nǎbiān? |
| 821539 | HSK 3 | `卫生间` | `example_vi` | Căn nhà mới dọn vào lấy sáng rất tốt, nhà vệ sinh cũng tách khu khô ướt. | Ngại quá, xin hỏi nhà vệ sinh trong cửa hàng này ở phía nào ạ? |
| 821540 | HSK 3 | `为了` | `example_zh` | 为了能够用中文和本地人顺畅交流，她每天坚持练习听力。 | 为了考上好大学，哥哥这一年一直非常努力复习。 |
| 821540 | HSK 3 | `为了` | `example_pinyin` | Wèile nénggòu yòng Zhōngwén hé běndìrén shùnchàng jiāoliú, tā měitiān jiānchí liànxí tīnglì. | Wèile kǎoshàng hǎo dàxué, gēge zhè yì nián yìzhí fēicháng nǔlì fùxí. |
| 821540 | HSK 3 | `为了` | `example_vi` | Để có thể giao tiếp trôi chảy với người bản xứ bằng tiếng Trung, cô ấy luyện nghe mỗi ngày. | Để thi đỗ vào trường đại học tốt, suốt năm nay anh trai luôn chăm chỉ ôn tập. |
| 821541 | HSK 3 | `文化` | `example_zh` | 了解一个国家的饮食文化和习俗能帮助我们更好地交流。 | 我很喜欢跟外国朋友聊天儿，了解不同国家的文化。 |
| 821541 | HSK 3 | `文化` | `example_pinyin` | Liǎojiě yí gè guójiā de yǐnshí wénhuà hé xísú néng bāngzhù wǒmen gèng hǎo de jiāoliú. | Wǒ hěn xǐhuan gēn wàiguó péngyou liáotiānr, liǎojiě bù tóng guójiā de wénhuà. |
| 821541 | HSK 3 | `文化` | `example_vi` | Hiểu rõ văn hóa ẩm thực và phong tục của một đất nước giúp chúng ta giao tiếp tốt hơn. | Tôi rất thích trò chuyện với bạn bè nước ngoài để hiểu văn hóa các nước khác nhau. |
| 821542 | HSK 3 | `屋子` | `example_zh` | 拉开窗帘以后，整间屋子立刻变得亮堂起来。 | 这间屋子虽然不大，但是有空调，住起来非常舒服。 |
| 821542 | HSK 3 | `屋子` | `example_pinyin` | Lākāi chuānglián yǐhòu, zhěng jiān wūzi lìkè biànde liàngtang qǐlái. | Zhè jiān wūzi suīrán bú dà, dànshì yǒu kōngtiáo, zhù qǐlái fēicháng shūfu. |
| 821542 | HSK 3 | `屋子` | `example_vi` | Kéo rèm cửa sổ ra xong, cả căn phòng lập tức trở nên sáng bừng lên. | Căn phòng này tuy không rộng nhưng có điều hòa, ở rất thoải mái. |
| 821543 | HSK 3 | `西` | `example_zh` | 傍晚站在公园西门的小桥上刚好能看到日落。 | 太阳每天晚上都是从西边下去的。 |
| 821543 | HSK 3 | `西` | `example_pinyin` | Bàngwǎn zhàn zài gōngyuán xīmén de xiǎoqiáo shàng gānghǎo néng kàndào rìluò. | Tàiyáng měitiān wǎnshang dōu shì cóng xībiān xiàqù de. |
| 821543 | HSK 3 | `西` | `example_vi` | Chiều tối đứng trên cây cầu nhỏ ở cổng tây công viên vừa vặn ngắm được hoàng hôn. | Mặt trời mỗi buổi chiều tối đều lặn xuống ở phía tây. |
| 821544 | HSK 3 | `西北` | `example_zh` | 冬天常常从西北方向吹来又冷又干的风。 | 冬天的冷风经常是从西北方向刮过来的。 |
| 821544 | HSK 3 | `西北` | `example_pinyin` | Dōngtiān chángcháng cóng xīběi fāngxiàng chuīlái yòu lěng yòu gān de fēng. | Dōngtiān de lěngfēng jīngcháng shì cóng xīběi fāngxiàng guāguòlái de. |
| 821544 | HSK 3 | `西北` | `example_vi` | Mùa đông thường có luồng gió lạnh và khô thổi tới từ hướng tây bắc. | Gió lạnh mùa đông thường thổi tới từ hướng tây bắc. |
| 821545 | HSK 3 | `西方` | `example_zh` | 东方饮食文化与西方饮食习惯各有独特之处。 | 东方和西方国家的过节文化有些地方不太一样。 |
| 821545 | HSK 3 | `西方` | `example_pinyin` | Dōngfāng yǐnshí wénhuà yǔ xīfāng yǐnshí xíguàn gè yǒu dútè zhī chù. | Dōngfāng hé xīfāng guójiā de guòjié wénhuà yǒuxiē dìfang bú tài yíyàng. |
| 821545 | HSK 3 | `西方` | `example_vi` | Văn hóa ẩm thực phương Đông và thói quen ăn uống phương Tây đều có nét độc đáo riêng. | Văn hóa đón lễ của các nước phương Đông và phương Tây có một số điểm không giống nhau. |
| 821546 | HSK 3 | `西南` | `example_zh` | 新修的体育中心就在老图书馆的西南边。 | 那家很有名的医院就在学校西南边那条马路上。 |
| 821546 | HSK 3 | `西南` | `example_pinyin` | Xīn xiū de tǐyù zhōngxīn jiù zài lǎo túshūguǎn de xīnán biān. | Nà jiā hěn yǒumíng de yīyuàn jiù zài xuéxiào xīnán biān nà tiáo mǎlù shàng. |
| 821546 | HSK 3 | `西南` | `example_vi` | Trung tâm thể thao mới xây nằm ngay phía tây nam thư viện cũ. | Bệnh viện rất nổi tiếng kia nằm ngay trên con đường phía tây nam trường học. |
| 821547 | HSK 3 | `洗衣机` | `example_zh` | 现在全自动洗衣机用起来特别省心省力。 | 新买的洗衣机用起来非常简单，洗衣服也非常干净。 |
| 821547 | HSK 3 | `洗衣机` | `example_pinyin` | Xiànzài quánzìdòng xǐyījī yòng qǐlái tèbié shěngxīn shěnglì. | Xīn mǎi de xǐyījī yòng qǐlái fēicháng jiǎndān, xǐ yīfu yě fēicháng gānjìng. |
| 821547 | HSK 3 | `洗衣机` | `example_vi` | Ngày nay máy giặt tự động dùng rất nhàn và đỡ tốn sức. | Chiếc máy giặt mới mua dùng rất đơn giản mà giặt quần áo cũng rất sạch. |
| 821548 | HSK 3 | `洗澡` | `example_zh` | 踢完足球浑身是汗，回家赶紧洗个热水澡。 | 踢完足球以后，弟弟回家马上用热水洗澡。 |
| 821548 | HSK 3 | `洗澡` | `example_pinyin` | Tīwán zúqiú húnshēn shì hàn, huíjiā gǎnjǐn xǐ gè rèshuǐzǎo. | Tīwán zúqiú yǐhòu, dìdi huíjiā mǎshàng yòng rèshuǐ xǐzǎo. |
| 821548 | HSK 3 | `洗澡` | `example_vi` | Đá bóng xong người đẫm mồ hôi, về nhà tắm ngay nước ấm cho thoải mái. | Đá bóng xong, em trai về nhà tắm nước nóng ngay. |
| 821549 | HSK 3 | `喜爱` | `example_zh` | 这首歌歌词质朴动人，深受各个年龄段听众的喜爱。 | 这本关于小动物的故事书非常受小朋友们喜爱。 |
| 821549 | HSK 3 | `喜爱` | `example_pinyin` | Zhè shǒu gē gēcí zhìpǔ dòngrén, shēnshòu gègè niánlíngduàn tīngzhòng de xǐ'ài. | Zhè běn guānyú xiǎo dòngwù de gùshishū fēicháng shòu xiǎopéngyǒumen xǐ'ài. |
| 821549 | HSK 3 | `喜爱` | `example_vi` | Bài hát này ca từ mộc mạc lay động lòng người, rất được khán giả mọi lứa tuổi yêu mến. | Cuốn truyện về các con vật nhỏ này rất được các bạn nhỏ yêu thích. |
| 821550 | HSK 3 | `夏天` | `example_zh` | 夏天傍晚的晚霞常常把天空染成金色。 | 夏天天气太热的时候，我很喜欢在家里吃冰激凌和西瓜。 |
| 821550 | HSK 3 | `夏天` | `example_pinyin` | Xiàtiān bàngwǎn de wǎnxiá chángcháng bǎ tiānkōng rǎnchéng jīnsè. | Xiàtiān tiānqì tài rè de shíhou, wǒ hěn xǐhuan zài jiālǐ chī bīngjīlíng hé xīguā. |
| 821550 | HSK 3 | `夏天` | `example_vi` | Ráng chiều mùa hè thường nhuộm cả bầu trời thành sắc vàng rực. | Vào mùa hè khi trời nóng bức, tôi rất thích ở nhà ăn kem và dưa hấu. |
| 821551 | HSK 3 | `先` | `example_zh` | 咱们先看清楚全部规则，然后再开始动手填表。 | 大家先听我把这件事情说完，然后再回答问题好吗？ |
| 821551 | HSK 3 | `先` | `example_pinyin` | Zánmen xiān kàn qīngchu quánbù guīzé, ránhòu zài kāishǐ dòngshǒu tiánbiǎo. | Dàjiā xiān tīng wǒ bǎ zhè jiàn shìqing shuōwán, ránhòu zài huídá wèntí hǎo ma? |
| 821551 | HSK 3 | `先` | `example_vi` | Chúng ta đọc kỹ toàn bộ quy tắc trước đã, rồi sau đó hãy bắt tay điền mẫu đơn. | Mọi người hãy nghe tôi nói hết chuyện này đã, rồi sau đó hãy trả lời câu hỏi nhé? |
| 821552 | HSK 3 | `相信` | `example_zh` | 我相信只要踏实努力，每天坚持积累，就一定能有所收获。 | 我相信只要每天努力学习，下一次考试你一定能考好。 |
| 821552 | HSK 3 | `相信` | `example_pinyin` | Wǒ xiāngxìn zhǐyào tāshi nǔlì, měitiān jiānchí jīlěi, jiù yídìng néng yǒusuǒ shōuhuò. | Wǒ xiāngxìn zhǐyào měitiān nǔlì xuéxí, xià yí cì kǎoshì nǐ yídìng néng kǎohǎo. |
| 821552 | HSK 3 | `相信` | `example_vi` | Tôi tin rằng chỉ cần chăm chỉ vững bước, kiên trì tích lũy mỗi ngày thì nhất định có thành quả. | Tôi tin rằng chỉ cần mỗi ngày chăm chỉ học tập thì kỳ thi tới bạn nhất định sẽ làm bài tốt. |
| 821553 | HSK 3 | `香蕉` | `example_zh` | 这把熟透了的香蕉味道香甜，买两斤带给爷爷奶奶。 | 今天超市买的香蕉又甜又大，特别好吃。 |
| 821553 | HSK 3 | `香蕉` | `example_pinyin` | Zhè bǎ shútòu le de xiāngjiāo wèidào xiāngtián, mǎi liǎng jīn dàigěi yéye nǎinai. | Jīntiān chāoshì mǎi de xiāngjiāo yòu tián yòu dà, tèbié hǎochī. |
| 821553 | HSK 3 | `香蕉` | `example_vi` | Nải chuối chín thơm ngọt này mua hai cân mang biếu ông bà nội. | Chuối mua ở siêu thị hôm nay vừa ngọt vừa to, đặc biệt ngon miệng. |
| 821554 | HSK 3 | `箱子` | `example_zh` | 去外地出差一个星期，带一个二十寸的小箱子就足够了。 | 去北京旅游一个星期，我只带这一个小箱子就行。 |
| 821554 | HSK 3 | `箱子` | `example_pinyin` | Qù wàidì chūchāi yí gè xīngqī, dài yí gè èrshí cùn de xiǎo xiāngzi jiù zúgòu le. | Qù Běijīng lǚyóu yí gè xīngqī, wǒ zhǐ dài zhè yí gè xiǎo xiāngzi jiù xíng. |
| 821554 | HSK 3 | `箱子` | `example_vi` | Đi công tác một tuần, mang theo một chiếc vali cỡ 20 inch là đủ dùng rồi. | Đi du lịch Bắc Kinh một tuần, mình chỉ mang theo một chiếc vali nhỏ này là được. |
| 821555 | HSK 3 | `相机` | `han_viet` | Tương cơ | Tướng cơ |
| 821555 | HSK 3 | `相机` | `example_zh` | 去西北旅游时他特意带了一台相机拍了不少风景照。 | 明天去公园玩时，记得带好相机，我们可以多照几张照片。 |
| 821555 | HSK 3 | `相机` | `example_pinyin` | Qù xīběi lǚyóu shí tā tèyì dài le yì tái xiàngjī pāi le bù shǎo fēngjǐngzhào. | Míngtiān qù gōngyuán wán shí, jìde dài hǎo xiàngjī, wǒmen kěyǐ duō zhào jǐ zhāng zhàopiàn. |
| 821555 | HSK 3 | `相机` | `example_vi` | Khi đi du lịch Tây Bắc anh ấy mang riêng một máy ảnh chụp rất nhiều ảnh phong cảnh. | Ngày mai đi chơi công viên nhớ mang theo máy ảnh nhé, tụi mình có thể chụp thêm mấy tấm ảnh. |
| 821556 | HSK 3 | `像` | `example_zh` | 小姑娘弯弯的眉毛和大大的眼睛长得真像她妈妈。 | 那个小女孩儿大大的眼睛长得真像她的妈妈。 |
| 821556 | HSK 3 | `像` | `example_pinyin` | Xiǎo gūniang wānwān de méimao hé dàdà de yǎnjing zhǎng de zhēn xiàng tā māma. | Nàge xiǎo nǚháir dàdà de yǎnjing zhǎng de zhēn xiàng tā de māma. |
| 821556 | HSK 3 | `像` | `example_vi` | Hàng lông mày cong và đôi mắt to tròn của cô bé trông giống hệt mẹ em. | Đôi mắt to tròn của cô bé kia trông giống hệt mẹ em ấy. |
| 821557 | HSK 3 | `小区` | `example_zh` | 这个小区绿化很好，楼下还有专门的儿童游乐区。 | 我们住的这个小区非常安静，门口前面就是地铁站，特别方便。 |
| 821557 | HSK 3 | `小区` | `example_pinyin` | Zhège xiǎoqū lǜhuà hěn hǎo, lóuxià hái yǒu zhuānmén de értóng yóulèqū. | Wǒmen zhù de zhège xiǎoqū fēicháng ānjìng, ménkǒu qiánmiàn jiùshì dìtiězhàn, tèbié fāngbiàn. |
| 821557 | HSK 3 | `小区` | `example_vi` | Khu chung cư này cây xanh nhiều lắm, dưới sân còn có khu vui chơi riêng cho trẻ em. | Khu chung cư chúng tôi ở rất yên tĩnh, ngay trước cổng là ga tàu điện ngầm, cực kỳ tiện. |
| 821558 | HSK 3 | `小心` | `example_zh` | 刚拖过的走廊地面还有点儿滑，大家走路要多加小心。 | 刚才外面下过雨，马路上还有很多水，骑车一定要小心。 |
| 821558 | HSK 3 | `小心` | `example_pinyin` | Gāng tuōguò de zǒuláng dìmiàn hái yǒudiǎnr huá, dàjiā zǒulù yào duō jiā xiǎoxīn. | Gāngcái wàimiàn xiàguò yǔ, mǎlù shàng hái yǒu hěn duō shuǐ, qíchē yídìng yào xiǎoxīn. |
| 821558 | HSK 3 | `小心` | `example_vi` | Sàn hành lang vừa lau xong vẫn còn hơi trơn, mọi người đi lại chú ý cẩn thận. | Lúc nãy ngoài trời vừa mưa, mặt đường còn nhiều nước lắm, đi xe nhất định phải cẩn thận. |
| 821559 | HSK 3 | `校园` | `example_zh` | 春天的校园里到处盛开着漂亮的鲜花。 | 春天的校园里到处都有好看的花和绿色的草，特别漂亮。 |
| 821559 | HSK 3 | `校园` | `example_pinyin` | Chūntiān de xiàoyuán lǐ dàochù shèngkāizhe piàoliang de xiānhuā. | Chūntiān de xiàoyuán lǐ dàochù dōu yǒu hǎokàn de huā hé lǜsè de cǎo, tèbié piàoliang. |
| 821559 | HSK 3 | `校园` | `example_vi` | Mùa xuân trong khuôn viên trường đâu đâu cũng nở rộ hoa tươi rực rỡ. | Khuôn viên trường mùa xuân đâu đâu cũng có hoa đẹp và cỏ xanh mướt, trông rất xinh. |
| 821560 | HSK 3 | `校长` | `example_zh` | 在开学典礼上，校长鼓励新生们勇敢尝试新事物。 | 开学那一天，校长给新同学们讲了很多学校的历史。 |
| 821560 | HSK 3 | `校长` | `example_pinyin` | Zài kāixué diǎnlǐ shàng, xiàozhǎng gǔlì xīnshēngmen yǒnggǎn chángshì xīn shìwù. | Kāixué nà yì tiān, xiàozhǎng gěi xīn tóngxuémen jiǎng le hěn duō xuéxiào de lìshǐ. |
| 821560 | HSK 3 | `校长` | `example_vi` | Trong lễ khai giảng, thầy hiệu trưởng khích lệ tân sinh viên mạnh dạn thử thách cái mới. | Ngày tựu trường hôm đó, thầy hiệu trưởng đã kể cho các bạn học sinh mới nghe nhiều lịch sử nhà trường. |
| 821561 | HSK 3 | `鞋` | `example_zh` | 请把湿雨鞋放在门外面的鞋架上。 | 我昨天在商场买了一双黑色的鞋，明天穿去上班。 |
| 821561 | HSK 3 | `鞋` | `example_pinyin` | Qǐng bǎ shī yǔxié fàng zài mén wàimiàn de xiéjià shàng. | Wǒ zuótiān zài shāngchǎng mǎi le yì shuāng hēisè de xié, míngtiān chuān qù shàngbān. |
| 821561 | HSK 3 | `鞋` | `example_vi` | Xin hãy đặt đôi ủng đi mưa còn ướt lên giá giày phía ngoài cửa. | Hôm qua tôi mua một đôi giày màu đen ở trung tâm thương mại, ngày mai đi làm sẽ mang. |
| 821562 | HSK 3 | `心里` | `example_zh` | 收到多年老友寄来的信，她心里感到既惊喜又温暖。 | 收到朋友发来的信和照片，她心里特别开心。 |
| 821562 | HSK 3 | `心里` | `example_pinyin` | Shōudào duōnián lǎoyǒu jìlái de xìn, tā xīnlǐ gǎndào jì jīngxǐ yòu wēnnuǎn. | Shōudào péngyou fālái de xìn hé zhàopiàn, tā xīn lǐ tèbié kāixīn. |
| 821562 | HSK 3 | `心里` | `example_vi` | Nhận được thư người bạn lâu năm gửi tới, trong lòng cô ấy vừa bất ngờ vừa ấm áp. | Nhận được thư và ảnh bạn gửi tới, trong lòng cô ấy vô cùng vui mừng. |
| 821563 | HSK 3 | `新年` | `example_zh` | 新的一年就要到了，衷心祝愿大家新年新气象！ | 新年快要到了，我希望家人每天都健康快乐！ |
| 821563 | HSK 3 | `新年` | `example_pinyin` | Xīn de yì nián jiù yào dào le, zhōngxīn zhùyuàn dàjiā xīnnián xīn qìxiàng! | Xīnnián kuàiyào dào le, wǒ xīwàng jiārén měitiān dōu jiànkāng kuàilè! |
| 821563 | HSK 3 | `新年` | `example_vi` | Năm mới sắp tới rồi, chân thành chúc mọi người một năm mới khởi sắc tốt đẹp! | Năm mới sắp đến rồi, tôi mong người nhà ngày nào cũng mạnh khỏe vui vẻ! |
| 821564 | HSK 3 | `新闻` | `example_zh` | 早间新闻报道了本市三条新地铁线路即将开通的消息。 | 爷爷每天早饭以后都会看电视新闻和报纸。 |
| 821564 | HSK 3 | `新闻` | `example_pinyin` | Zǎojiān xīnwén bàodào le běnshì sān tiáo xīn dìtiě xiànlù jíjiāng kāitōng de xiāoxi. | Yéye měitiān zǎofàn yǐhòu dōu huì kàn diànshì xīnwén hé bàozhǐ. |
| 821564 | HSK 3 | `新闻` | `example_vi` | Bản tin sáng đưa tin thành phố sắp khai trương ba tuyến tàu điện ngầm mới. | Ông nội mỗi sáng sau bữa điểm tâm đều xem tin tức thời sự và đọc báo. |
| 821565 | HSK 3 | `新鲜` | `example_zh` | 早晨菜市场刚摆出来的蔬菜和水果最水灵、最新鲜。 | 妈妈每天早上去超市买新鲜的水果、鸡蛋和鱼。 |
| 821565 | HSK 3 | `新鲜` | `example_pinyin` | Zǎochén càishìchǎng gāng bǎichūlái de shūcài hé shuǐguǒ zuì shuǐling, zuì xīnxiān. | Māma měitiān zǎoshang qù chāoshì mǎi xīnxiān de shuǐguǒ, jīdàn hé yú. |
| 821565 | HSK 3 | `新鲜` | `example_vi` | Sáng sớm rau củ và hoa quả vừa bày ra ở chợ là mọng nước và tươi nhất. | Mỗi sáng mẹ đều ra siêu thị mua trái cây tươi, trứng gà và cá. |
| 821566 | HSK 3 | `信` | `example_zh` | 收到多年老友亲笔写来的一封长信，心里格外感动。 | 刚才我收到了一封爸爸从外地写给我的信。 |
| 821566 | HSK 3 | `信` | `example_pinyin` | Shōudào duōnián lǎoyǒu qīnbǐ xiělái de yì fēng chángxìn, xīn lǐ géwài gǎndòng. | Gāngcái wǒ shōudào le yì fēng bàba cóng wàidì xiěgěi wǒ de xìn. |
| 821566 | HSK 3 | `信` | `example_vi` | Nhận được bức thư tay dài của người bạn lâu năm, lòng cảm động vô cùng. | Lúc nãy mình vừa nhận được một bức thư bố viết gửi từ tỉnh khác. |
| 821567 | HSK 3 | `信用卡` | `example_zh` | 出国旅游带一张国际信用卡买东西确实方便不少。 | 去外国旅游的时候，带一张信用卡买东西方便多了。 |
| 821567 | HSK 3 | `信用卡` | `example_pinyin` | Chūguó lǚyóu dài yì zhāng guójì xìnyòngkǎ mǎi dōngxi quèshí fāngbiàn bù shǎo. | Qù wàiguó lǚyóu de shíhou, dài yì zhāng xìnyòngkǎ mǎi dōngxi fāngbiàn duō le. |
| 821567 | HSK 3 | `信用卡` | `example_vi` | Đi du lịch nước ngoài mang theo một thẻ tín dụng quốc tế mua sắm quả thực tiện hơn nhiều. | Khi đi du lịch nước ngoài, mang theo một tấm thẻ tín dụng mua sắm tiện hơn nhiều. |
| 821568 | HSK 3 | `行` | `example_zh` | 下午两点在南门门口见面可以吗？行，没问题！ | 明天上午九点我们在学校图书馆门口见面，行不行？ |
| 821568 | HSK 3 | `行` | `example_pinyin` | Xiàwǔ liǎng diǎn zài nánmén ménkǒu jiànmiàn kěyǐ ma? Xíng, méi wèntí! | Míngtiān shàngwǔ jiǔ diǎn wǒmen zài xuéxiào túshūguǎn ménkǒu jiànmiàn, xíng bù xíng? |
| 821568 | HSK 3 | `行` | `example_vi` | Hai giờ chiều gặp ở cổng nam được không? Được chứ, không vấn đề gì! | Chín giờ sáng mai tụi mình gặp nhau ở cổng thư viện trường, được không? |
| 821569 | HSK 3 | `休假` | `example_zh` | 爸爸辛苦工作了一年，下周终于可以申请带薪休假陪家人。 | 爸爸工作了一年非常累，下个月准备休假一个星期跟家人去旅游。 |
| 821569 | HSK 3 | `休假` | `example_pinyin` | Bàba xīnkǔ gōngzuò le yì nián, xià zhōu zhōngyú kěyǐ shēnqǐng dàixīn xiūjià péi jiārén. | Bàba gōngzuò le yì nián fēicháng lèi, xià gè yuè zhǔnbèi xiūjià yí gè xīngqī gēn jiārén qù lǚyóu. |
| 821569 | HSK 3 | `休假` | `example_vi` | Bố làm việc vất vả suốt một năm, tuần tới cuối cùng cũng xin nghỉ phép về bên gia đình. | Bố làm việc suốt một năm mệt rồi, tháng sau định nghỉ phép một tuần đi du lịch cùng gia đình. |
| 821570 | HSK 3 | `需要` | `han_viet` | Tu yếu | Nhu yếu |
| 821570 | HSK 3 | `需要` | `example_zh` | 整理一份完整的学习资料需要花费不少时间和心思。 | 学外语需要花很多时间，也需要好的学习方法。 |
| 821570 | HSK 3 | `需要` | `example_pinyin` | Zhěnglǐ yí fèn wánzhěng de xuéxí zīliào xūyào huāfèi bù shǎo shíjiān hé xīnsi. | Xué wàiyǔ xūyào huā hěn duō shíjiān, yě xūyào hǎo de xuéxí fāngfǎ. |
| 821570 | HSK 3 | `需要` | `example_vi` | Biên soạn một bộ tài liệu học tập hoàn chỉnh cần bỏ ra không ít thời gian và tâm huyết. | Học ngoại ngữ cần bỏ ra nhiều thời gian và cũng cần phương pháp học tốt. |
| 821571 | HSK 3 | `选` | `example_zh` | 过节选礼物时最重要的是符合对方的喜好。 | 给朋友选生日礼物时，最重要的还是看他喜欢什么。 |
| 821571 | HSK 3 | `选` | `example_pinyin` | Guòjié xuǎn lǐwù shí zuì zhòngyào de shì fúhé duìfāng de xǐhào. | Gěi péngyou xuǎn shēngrì lǐwù shí, zuì zhòngyào de háishi kàn tā xǐhuan shénme. |
| 821571 | HSK 3 | `选` | `example_vi` | Dịp lễ chọn quà quan trọng nhất là hợp với sở thích của người nhận. | Khi chọn quà sinh nhật cho bạn, điều quan trọng nhất vẫn là xem bạn ấy thích gì. |
| 821572 | HSK 3 | `选择` | `example_zh` | 面对多种职业选择，他最终听从了自己内心的兴趣。 | 学校附近有很多饭馆，你想选择哪一家去吃午饭？ |
| 821572 | HSK 3 | `选择` | `example_pinyin` | Miànduì duō zhǒng zhíyè xuǎnzé, tā zuìzhōng tīngcóng le zìjǐ nèixīn de xìngqù. | Xuéxiào fùjìn yǒu hěn duō fànguǎn, nǐ xiǎng xuǎnzé nǎ yì jiā qù chī wǔfàn? |
| 821572 | HSK 3 | `选择` | `example_vi` | Trước nhiều lựa chọn nghề nghiệp, cuối cùng anh ấy đã lắng nghe niềm đam mê của bản thân. | Gần trường có nhiều quán cơm lắm, bạn muốn chọn quán nào đi ăn trưa? |
| 821573 | HSK 3 | `学期` | `example_zh` | 新学期我给自己定了一个每天记二十个词的目标。 | 这学期我的汉语课比上学期多了不少，但我还是很高兴。 |
| 821573 | HSK 3 | `学期` | `example_pinyin` | Xīn xuéqī wǒ gěi zìjǐ dìng le yí gè měitiān jì èrshí gè cí de mùbiāo. | Zhè xuéqī wǒ de Hànyǔ kè bǐ shàng xuéqī duō le bù shǎo, dàn wǒ háishi hěn gāoxìng. |
| 821573 | HSK 3 | `学期` | `example_vi` | Học kỳ mới tôi tự đặt mục tiêu mỗi ngày nhớ hai mươi từ vựng. | Học kỳ này tiết tiếng Hán của tôi nhiều hơn kỳ trước hẳn, nhưng tôi vẫn rất vui. |
| 821574 | HSK 3 | `牙` | `example_zh` | 少吃甜食并且每天按时刷牙，能有效保护牙齿。 | 晚上睡觉以前不要吃太多糖，对牙不好，也记得要刷牙。 |
| 821574 | HSK 3 | `牙` | `example_pinyin` | Shǎo chī tiánshí bìngqiě měitiān ànshí shuāyá, néng yǒuxiào bǎohù yáchǐ. | Wǎnshang shuìjiào yǐqián búyào chī tài duō táng, duì yá bù hǎo, yě jìde yào shuāyá. |
| 821574 | HSK 3 | `牙` | `example_vi` | Ăn ít đồ ngọt và đánh răng đúng giờ mỗi ngày sẽ giúp bảo vệ răng hiệu quả. | Buổi tối trước khi đi ngủ đừng ăn quá nhiều kẹo, hại răng lắm, nhớ đánh răng nữa nhé. |
| 821575 | HSK 3 | `牙刷` | `example_zh` | 为了保持卫生，牙刷一般每三个月就要换一把。 | 医生说我们应该每三个月就换一把新的牙刷。 |
| 821575 | HSK 3 | `牙刷` | `example_pinyin` | Wèile bǎochí wèishēng, yáshuā yìbān měi sān gè yuè jiù yào huàn yì bǎ. | Yīshēng shuō wǒmen yīnggāi měi sān gè yuè jiù huàn yì bǎ xīn de yáshuā. |
| 821575 | HSK 3 | `牙刷` | `example_vi` | Để giữ vệ sinh, bàn chải đánh răng thường cứ ba tháng nên thay một chiếc. | Bác sĩ bảo chúng ta nên cứ ba tháng thay một chiếc bàn chải đánh răng mới. |
| 821576 | HSK 3 | `羊` | `example_zh` | 秋天草场上那一群群雪白的小羊像天上的白云。 | 公园的草地上有两只白色的小羊在吃草呢。 |
| 821576 | HSK 3 | `羊` | `example_pinyin` | Qiūtiān cǎochǎng shàng nà yì qúnqún xuěbái de xiǎoyáng xiàng tiānshàng de báiyún. | Gōngyuán de cǎodì shàng yǒu liǎng zhī báisè de xiǎoyáng zài chī cǎo ne. |
| 821576 | HSK 3 | `羊` | `example_vi` | Trên bãi cỏ mùa thu đàn cừu nhỏ trắng muốt trông như mây trắng trên trời. | Trên bãi cỏ trong công viên có hai chú cừu nhỏ màu trắng đang gặm cỏ kìa. |
| 821577 | HSK 3 | `养` | `example_zh` | 爷爷在阳台养了好多盆兰花，还养了两只小画眉。 | 奶奶在房子外面养了好多只鸡和两只可爱的小狗。 |
| 821577 | HSK 3 | `养` | `example_pinyin` | Yéye zài yángtái yǎng le hǎo duō pén lánhuā, hái yǎng le liǎng zhī xiǎo huàméi. | Nǎinai zài fángzi wàimiàn yǎng le hǎoduō zhī jī hé liǎng zhī kě'ài de xiǎo gǒu. |
| 821577 | HSK 3 | `养` | `example_vi` | Ông nội trồng rất nhiều chậu lan ngoài ban công, lại còn nuôi hai chú họa mi nhỏ. | Bà nội nuôi rất nhiều gà và hai chú cún con đáng yêu ở ngoài sân nhà. |
| 821578 | HSK 3 | `要求` | `example_zh` | 这门写作课对语法准确性要求很严格。 | 老师要求同学们每天晚上认真复习今天学过的课文。 |
| 821578 | HSK 3 | `要求` | `example_pinyin` | Zhè mén xiězuò kè duì yǔfǎ zhǔnquèxìng yāoqiú hěn yángé. | Lǎoshī yāoqiú tóngxuémen měitiān wǎnshang rènzhēn fùxí jīntiān xuéguò de kèwén. |
| 821578 | HSK 3 | `要求` | `example_vi` | Môn viết này đặt yêu cầu rất khắt khe về độ chính xác ngữ pháp. | Thầy giáo yêu cầu các bạn tối nào cũng ôn lại kỹ bài khóa đã học trong ngày. |
| 821579 | HSK 3 | `页` | `han_viet` | Diệp | Hiệt |
| 821579 | HSK 3 | `页` | `example_zh` | 今天我们的阅读任务是从二十页看到二十八页。 | 今天的汉语作业是读课本的第三十页和第三十一页。 |
| 821579 | HSK 3 | `页` | `example_pinyin` | Jīntiān wǒmen de yuèdú rènwu shì cóng èrshí yè kàndào èrshíbā yè. | Jīntiān de Hànyǔ zuòyè shì dú kèběn de dì sānshí yè hé dì sānshíyī yè. |
| 821579 | HSK 3 | `页` | `example_vi` | Nhiệm vụ đọc hôm nay của chúng ta là đọc từ trang hai mươi đến trang hai mươi tám. | Bài tập tiếng Hán hôm nay là đọc trang ba mươi và trang ba mươi mốt trong sách giáo khoa. |
| 821580 | HSK 3 | `一般` | `example_zh` | 工作日的早晨，我一般六点半起床准备早餐。 | 工作日的早上，我一般六点半起床，七点吃早饭。 |
| 821580 | HSK 3 | `一般` | `example_pinyin` | Gōngzuòrì de zǎochén, wǒ yìbān liù diǎn bàn qǐchuáng zhǔnbèi zǎocān. | Gōngzuòrì de zǎoshang, wǒ yìbān liù diǎn bàn qǐchuáng, qī diǎn chī zǎofàn. |
| 821580 | HSK 3 | `一般` | `example_vi` | Vào sáng ngày đi làm, tôi thường thức dậy lúc sáu giờ rưỡi chuẩn bị bữa sáng. | Vào sáng ngày đi làm, tôi thường thức dậy lúc sáu giờ rưỡi, bảy giờ ăn sáng. |
| 821581 | HSK 3 | `一边` | `example_zh` | 周末的下午她喜欢一边喝花茶一边安静地看小说。 | 周末的下午她喜欢一边喝绿茶一边安静地看故事书。 |
| 821581 | HSK 3 | `一边` | `example_pinyin` | Zhōumò de xiàwǔ tā xǐhuan yìbiān hē huāchá yìbiān ānjìng de kàn xiǎoshuō. | Zhōumò de xiàwǔ tā xǐhuan yìbiān hē lǜchá yìbiān ānjìng de kàn gùshishū. |
| 821581 | HSK 3 | `一边` | `example_vi` | Chiều cuối tuần cô ấy thích vừa nhâm nhi trà hoa vừa lặng lẽ đọc tiểu thuyết. | Chiều cuối tuần cô ấy thích vừa nhâm nhi trà xanh vừa lặng lẽ đọc sách truyện. |
| 821582 | HSK 3 | `一定` | `example_zh` | 每天多听多读并复习错题，下一次考试你一定会取得明显进步。 | 只要每天努力学习而且多练习说话，下一次考试你一定会考好。 |
| 821582 | HSK 3 | `一定` | `example_pinyin` | Měitiān duō tīng duō dú bìng fùxí cuòtí, xià yí cì kǎoshì nǐ yídìng huì qǔdé míngxiǎn jìnbù. | Zhǐyào měitiān nǔlì xuéxí érqiě duō liànxí shuōhuà, xià yí cì kǎoshì nǐ yídìng huì kǎohǎo. |
| 821582 | HSK 3 | `一定` | `example_vi` | Mỗi ngày nghe nhiều đọc nhiều và ôn lại câu sai, kỳ thi tới bạn nhất định sẽ tiến bộ rõ. | Chỉ cần mỗi ngày chăm chỉ học tập và luyện nói nhiều thì kỳ thi tới bạn nhất định sẽ đạt điểm cao. |
| 821583 | HSK 3 | `一共` | `example_zh` | 笔记本、词典和两支钢笔加起来一共八十元。 | 这本词典和两本新笔记本一共四十五块钱。 |
| 821583 | HSK 3 | `一共` | `example_pinyin` | Bǐjìběn, cídiǎn hé liǎng zhī gāngbǐ jiā qǐlái yígòng bāshí yuán. | Zhè běn cídiǎn hé liǎng běn xīn bǐjìběn yígòng sìshíwǔ kuài qián. |
| 821583 | HSK 3 | `一共` | `example_vi` | Sổ tay, từ điển và hai cây bút mực cộng lại tổng cộng tám mươi tệ. | Cuốn từ điển này và hai quyển sổ tay mới tổng cộng bốn mươi lăm tệ. |
| 821584 | HSK 3 | `一块儿` | `example_zh` | 下课后咱们一块儿去学校对面的面馆吃碗牛肉面吧。 | 下课以后，咱们一块儿去学校门口旁边的饭馆吃面条儿吧！ |
| 821584 | HSK 3 | `一块儿` | `example_pinyin` | Xiàkè hòu zánmen yíkuàir qù xuéxiào duìmiàn de miànguǎn chī wǎn niúròumiàn ba. | Xiàkè yǐhòu, zánmen yíkuàir qù xuéxiào ménkǒu pángbiān de fànguǎn chī miàntiáor ba! |
| 821584 | HSK 3 | `一块儿` | `example_vi` | Tan học xong tụi mình cùng nhau qua quán đối diện trường ăn bát mì bò nhé. | Tan học xong, tụi mình cùng nhau ra quán cơm cạnh cổng trường ăn mì sợi nhé! |
| 821585 | HSK 3 | `一样` | `example_zh` | 这件衬衫的样式和那件完全一样，只是颜色不同而已。 | 这件白色的衬衫跟那件一样，只是大小有点儿不同。 |
| 821585 | HSK 3 | `一样` | `example_pinyin` | Zhè jiàn chènshān de yàngshì hé nà jiàn wánquán yíyàng, zhǐshì yánsè bù tóng éryǐ. | Zhè jiàn báisè de chènshān gēn nà jiàn yíyàng, zhǐshì dàxiǎo yǒudiǎnr bù tóng. |
| 821585 | HSK 3 | `一样` | `example_vi` | Kiểu dáng chiếc sơ mi này giống hệt chiếc kia, chỉ khác mỗi màu sắc thôi. | Chiếc áo sơ mi trắng này giống hệt chiếc kia, chỉ khác kích cỡ một chút thôi. |
| 821586 | HSK 3 | `一直` | `example_zh` | 不管在什么城市工作，我一直保持着每晚读几页书的习惯。 | 他来到北京以后，一直住在姐姐的房子里。 |
| 821586 | HSK 3 | `一直` | `example_pinyin` | Bùguǎn zài shénme chéngshì gōngzuò, wǒ yìzhí bǎochízhe měiwǎn dú jǐ yè shū de xíguàn. | Tā láidào Běijīng yǐhòu, yìzhí zhù zài jiějie de fángzi lǐ. |
| 821586 | HSK 3 | `一直` | `example_vi` | Dù làm việc ở thành phố nào, tôi vẫn luôn giữ thói quen đọc vài trang sách mỗi tối. | Từ khi tới Bắc Kinh, anh ấy luôn sống trong căn nhà của chị gái. |
| 821587 | HSK 3 | `以后` | `example_zh` | 大学毕业以后，我想找一份与跨文化交流有关的工作。 | 每天下课以后，我先去图书馆看书，然后再回家做饭。 |
| 821587 | HSK 3 | `以后` | `example_pinyin` | Dàxué bìyè yǐhòu, wǒ xiǎng zhǎo yí fèn yǔ kuàwénhuà jiāoliú yǒuguān de gōngzuò. | Měitiān xiàkè yǐhòu, wǒ xiān qù túshūguǎn kànshū, ránhòu zài huíjiā zuò fàn. |
| 821587 | HSK 3 | `以后` | `example_vi` | Sau khi tốt nghiệp đại học, tôi muốn tìm một công việc liên quan đến giao lưu văn hóa. | Mỗi ngày tan học xong, mình vào thư viện đọc sách trước rồi mới về nhà nấu cơm. |
| 821588 | HSK 3 | `以前` | `example_zh` | 来中国以前，我在河内就已经跟老师学过半年基础汉语。 | 来中国以前，我在河内已经学了半年汉语了。 |
| 821588 | HSK 3 | `以前` | `example_pinyin` | Lái Zhōngguó yǐqián, wǒ zài Hénèi jiù yǐjīng gēn lǎoshī xuéguò bàn nián jīchǔ Hànyǔ. | Lái Zhōngguó yǐqián, wǒ zài Hénèi yǐjīng xué le bàn nián Hànyǔ le. |
| 821588 | HSK 3 | `以前` | `example_vi` | Trước khi sang Trung Quốc, ở Hà Nội tôi đã học tiếng Trung cơ bản được nửa năm rồi. | Trước khi sang Trung Quốc, ở Hà Nội tôi đã học tiếng Hán được nửa năm rồi. |
| 821589 | HSK 3 | `以上` | `example_zh` | 这次比赛要求参赛选手具备三年以上的工作经验。 | 这个运动会只让十八岁以上的人参加。 |
| 821589 | HSK 3 | `以上` | `example_pinyin` | Zhè cì bǐsài yāoqiú cānsài xuǎnshǒu jùbèi sān nián yǐshàng de gōngzuò jīngyàn. | Zhège yùndònghuì zhǐ ràng shíbā suì yǐshàng de rén cānjiā. |
| 821589 | HSK 3 | `以上` | `example_vi` | Cuộc thi lần này yêu cầu thí sinh tham dự phải có kinh nghiệm từ ba năm trở lên. | Hội thao này chỉ dành cho người từ mười tám tuổi trở lên tham gia. |
| 821590 | HSK 3 | `以为` | `example_zh` | 听声音我还以为外面在下暴雨，打开窗一看只是风吹树叶。 | 听到外面的风声，我还以为下雨了，出来一看只是刮大风。 |
| 821590 | HSK 3 | `以为` | `example_pinyin` | Tīng shēngyīn wǒ hái yǐwéi wàimiàn zài xià bàoyǔ, dǎkāi chuāng yí kàn zhǐshì fēng chuī shùyè. | Tīngdào wàimiàn de fēngshēng, wǒ hái yǐwéi xià yǔ le, chūlái yí kàn zhǐshì guā dàfēng. |
| 821590 | HSK 3 | `以为` | `example_vi` | Nghe tiếng tôi cứ tưởng ngoài trời đang mưa bão, mở cửa sổ nhìn thì chỉ là gió thổi lá cây. | Nghe thấy tiếng gió ngoài trời tôi cứ tưởng đang mưa, ra xem thì chỉ là gió thổi mạnh. |
| 821591 | HSK 3 | `以下` | `example_zh` | 身高一米二以下的儿童乘坐地铁可以免票。 | 十岁以下的小朋友到这个公园玩不用买门票。 |
| 821591 | HSK 3 | `以下` | `example_pinyin` | Shēngāo yì mǐ èr yǐxià de értóng chéngzuò dìtiě kěyǐ miǎnpiào. | Shí suì yǐxià de xiǎopéngyǒu dào zhège gōngyuán wán búyòng mǎi ménpiào. |
| 821591 | HSK 3 | `以下` | `example_vi` | Trẻ em có chiều cao từ 1,2 mét trở xuống được miễn vé khi đi tàu điện ngầm. | Các em nhỏ dưới mười tuổi tới công viên này chơi không cần mua vé vào cửa. |
| 821592 | HSK 3 | `音乐` | `example_zh` | 写作业的时候听些轻柔的古典音乐能让注意力更集中。 | 晚上在房间里休息的时候，妹妹喜欢听着音乐看故事书。 |
| 821592 | HSK 3 | `音乐` | `example_pinyin` | Xiě zuòyè de shíhou tīng xiē qīngróu de gǔdiǎn yīnyuè néng ràng zhùyìlì gèng jízhōng. | Wǎnshang zài fángjiān lǐ xiūxi de shíhou, mèimei xǐhuan tīngzhe yīnyuè kàn gùshishū. |
| 821592 | HSK 3 | `音乐` | `example_vi` | Khi làm bài tập nghe chút nhạc cổ điển nhẹ nhàng giúp tập trung tinh thần hơn. | Buổi tối khi nghỉ ngơi trong phòng, em gái thích vừa nghe nhạc vừa đọc sách truyện. |
| 821593 | HSK 3 | `银行` | `example_zh` | 街角那家银行周末上午也照常开门办理业务。 | 那家银行就在我们学校旁边，我上午走过去换了一点儿钱。 |
| 821593 | HSK 3 | `银行` | `example_pinyin` | Jiējiǎo nà jiā yínháng zhōumò shàngwǔ yě zhàocháng kāimén bànlǐ yèwù. | Nà jiā yínháng jiù zài wǒmen xuéxiào pángbiān, wǒ shàngwǔ zǒu guòqù huàn le yìdiǎnr qián. |
| 821593 | HSK 3 | `银行` | `example_vi` | Ngân hàng ở góc phố kia sáng cuối tuần vẫn mở cửa giao dịch bình thường. | Ngân hàng kia nằm ngay cạnh trường chúng tôi, sáng nay tôi đi bộ sang đổi ít tiền. |
| 821594 | HSK 3 | `银行卡` | `example_zh` | 办好新的银行卡以后，别忘了设置一个安全的密码。 | 办好新的银行卡以后，出门买东西就不用带那么多钱了。 |
| 821594 | HSK 3 | `银行卡` | `example_pinyin` | Bànhǎo xīn de yínhángkǎ yǐhòu, bié wàng le shèzhì yí gè ānquán de mìmǎ. | Bànhǎo xīn de yínhángkǎ yǐhòu, chūmén mǎi dōngxi jiù búyòng dài nàme duō qián le. |
| 821594 | HSK 3 | `银行卡` | `example_vi` | Làm xong thẻ ngân hàng mới rồi đừng quên cài đặt một mật khẩu an toàn nhé. | Làm xong thẻ ngân hàng mới rồi, ra ngoài mua đồ không cần mang theo nhiều tiền mặt nữa. |
| 821595 | HSK 3 | `饮料` | `example_zh` | 少喝含糖饮料，多喝白开水更利于保持身材。 | 今天天气特别热，姐姐买了一些水果和冰饮料拿回家。 |
| 821595 | HSK 3 | `饮料` | `example_pinyin` | Shǎo hē hántáng yǐnliào, duō hē báikāishuǐ gèng lìyú bǎochí shēncái. | Jīntiān tiānqì tèbié rè, jiějie mǎi le yìxiē shuǐguǒ hé bīng yǐnliào ná huíjiā. |
| 821595 | HSK 3 | `饮料` | `example_vi` | Uống ít nước giải khát có đường, uống nhiều nước lọc sẽ giúp giữ dáng hơn. | Hôm nay thời tiết nóng đặc biệt, chị gái mua ít trái cây và nước uống lạnh mang về nhà. |
| 821596 | HSK 3 | `应该` | `example_zh` | 作为学生，按时上课并认真完成作业是应该做的。 | 做完作业以后，我们应该再认真检查一遍，看看有没有错。 |
| 821596 | HSK 3 | `应该` | `example_pinyin` | Zuòwéi xuéshēng, ànshí shàngkè bìng rènzhēn wánchéng zuòyè shì yīnggāi zuò de. | Zuòwán zuòyè yǐhòu, wǒmen yīnggāi zài rènzhēn jiǎnchá yí biàn, kànkan yǒu méiyǒu cuò. |
| 821596 | HSK 3 | `应该` | `example_vi` | Là học sinh, đi học đúng giờ và làm bài đầy đủ là việc nên làm. | Làm xong bài tập rồi, chúng ta nên kiểm tra kỹ lại một lượt xem có lỗi sai nào không. |
| 821597 | HSK 3 | `用` | `example_zh` | 你可以用手机扫描二维码来查看博物馆的语音讲解。 | 你可以用手机查一下这个汉字怎么读、是什么意思。 |
| 821597 | HSK 3 | `用` | `example_pinyin` | Nǐ kěyǐ yòng shǒujī sǎomiáo èrwéimǎ lái chákàn bówùguǎn de yǔyīn jiǎngjiě. | Nǐ kěyǐ yòng shǒujī chá yíxià zhège Hànzì zěnme dú, shì shénme yìsi. |
| 821597 | HSK 3 | `用` | `example_vi` | Bạn có thể dùng điện thoại quét mã QR để nghe thuyết minh bảo tàng. | Bạn có thể dùng điện thoại tra thử xem chữ Hán này đọc thế nào và nghĩa là gì. |
| 821598 | HSK 3 | `邮件` | `example_zh` | 我今天上午十点就已经把修改后的文件通过邮件发给你了。 | 经理上午十点就已经把开会的时间和地点用邮件发给我了。 |
| 821598 | HSK 3 | `邮件` | `example_pinyin` | Wǒ jīntiān shàngwǔ shí diǎn jiù yǐjīng bǎ xiūgǎi hòu de wénjiàn tōngguò yóujiàn fāgěi nǐ le. | Jīnglǐ shàngwǔ shí diǎn jiù yǐjīng bǎ kāihuì de shíjiān hé dìdiǎn yòng yóujiàn fāgěi wǒ le. |
| 821598 | HSK 3 | `邮件` | `example_vi` | Mười giờ sáng nay tôi đã gửi tập tin chỉnh sửa qua email cho bạn rồi. | Mười giờ sáng giám đốc đã gửi thời gian và địa điểm họp qua email cho tôi rồi. |
| 821599 | HSK 3 | `邮箱` | `example_zh` | 请把你的常用电子邮箱地址发给我，我把课件传给你。 | 请把你的邮箱告诉我，我等一下把照片发给你。 |
| 821599 | HSK 3 | `邮箱` | `example_pinyin` | Qǐng bǎ nǐ de chángyòng diànzǐ yóuxiāng dìzhǐ fāgěi wǒ, wǒ bǎ kèjiàn chuángěi nǐ. | Qǐng bǎ nǐ de yóuxiāng gàosu wǒ, wǒ děng yíxià bǎ zhàopiàn fāgěi nǐ. |
| 821599 | HSK 3 | `邮箱` | `example_vi` | Nhờ bạn gửi cho mình địa chỉ email hay dùng, mình gửi tài liệu bài giảng qua nhé. | Nhờ bạn cho mình xin địa chỉ email nhé, lát nữa mình gửi ảnh sang cho bạn. |
| 821600 | HSK 3 | `游客` | `example_zh` | 假期里这座千年古镇每天都要接待上万名中外游客。 | 周末和过节的时候，北京有很多来自不同国家的游客。 |
| 821600 | HSK 3 | `游客` | `example_pinyin` | Jiàqī lǐ zhè zuò qiānnián gǔzhèn měitiān dōu yào jiēdài shàng wàn míng zhōngwài yóukè. | Zhōumò hé guòjié de shíhou, Běijīng yǒu hěn duō láizì bù tóng guójiā de yóukè. |
| 821600 | HSK 3 | `游客` | `example_vi` | Trong kỳ nghỉ lễ cổ trấn nghìn năm này mỗi ngày đón hàng vạn du khách trong và ngoài nước. | Cuối tuần và dịp lễ hội, Bắc Kinh có rất nhiều du khách đến từ các quốc gia khác nhau. |
| 821601 | HSK 3 | `游戏` | `example_zh` | 课间休息时孩子们总喜欢在操场上玩捉迷藏游戏。 | 下课以后，弟弟最喜欢和朋友们一起在草地上玩游戏。 |
| 821601 | HSK 3 | `游戏` | `example_pinyin` | Kèjiān xiūxi shí háizimen zǒng xǐhuan zài cāochǎng shàng wán zhuōmícáng yóuxì. | Xiàkè yǐhòu, dìdi zuì xǐhuan hé péngyoumen yìqǐ zài cǎodì shàng wán yóuxì. |
| 821601 | HSK 3 | `游戏` | `example_vi` | Giờ ra chơi lũ trẻ luôn thích chơi trò trốn tìm ngoài sân trường. | Tan học xong, em trai thích nhất là chơi trò chơi trên bãi cỏ cùng bạn bè. |
| 821602 | HSK 3 | `有关` | `example_zh` | 关于明天活动安排的一切问题都与刚才发的邮件有关。 | 我买了几本和中国历史、文化有关的故事书。 |
| 821602 | HSK 3 | `有关` | `example_pinyin` | Guānyú míngtiān huódòng ānpái de yíqiè wèntí dōu yǔ gāngcái fā de yóujiàn yǒuguān. | Wǒ mǎi le jǐ běn hé Zhōngguó lìshǐ, wénhuà yǒuguān de gùshishū. |
| 821602 | HSK 3 | `有关` | `example_vi` | Mọi vấn đề về lịch trình sự kiện ngày mai đều liên quan đến email vừa gửi lúc nãy. | Tôi đã mua mấy quyển sách truyện liên quan đến lịch sử và văn hóa Trung Quốc. |
| 821603 | HSK 3 | `有名` | `example_zh` | 这条老街上那家开了五十年的茶馆非常有名。 | 这条老街上那家开了几十年的饭馆非常有名。 |
| 821603 | HSK 3 | `有名` | `example_pinyin` | Zhè tiáo lǎojiē shàng nà jiā kāi le wǔshí nián de cháguǎn fēicháng yǒumíng. | Zhè tiáo lǎo jiē shàng nà jiā kāi le jǐ shí nián de fànguǎn fēicháng yǒumíng. |
| 821603 | HSK 3 | `有名` | `example_vi` | Quán trà mở năm mươi năm trên con phố cổ này rất nổi tiếng. | Quán cơm mở mấy chục năm trên con phố cổ này rất nổi tiếng. |
| 821604 | HSK 3 | `有用` | `example_zh` | 多读书能积累大量有用的生活常识和工作经验。 | 爸爸送给我的这本汉语词典非常有用，我天天都在用它。 |
| 821604 | HSK 3 | `有用` | `example_pinyin` | Duō dúshū néng jīlěi dàliàng yǒuyòng de shēnghuó chángshí hé gōngzuò jīngyàn. | Bàba sònggěi wǒ de zhè běn Hànyǔ cídiǎn fēicháng yǒuyòng, wǒ tiāntiān dōu zài yòng tā. |
| 821604 | HSK 3 | `有用` | `example_vi` | Đọc nhiều sách giúp tích lũy rất nhiều kiến thức đời sống và kinh nghiệm công việc hữu ích. | Cuốn từ điển tiếng Hán bố tặng tôi rất hữu ích, ngày nào tôi cũng dùng nó. |
| 821605 | HSK 3 | `又` | `example_zh` | 刚擦干净的玻璃门怎么一不小心又印上了手印儿？ | 昨天刚打扫干净的屋子，怎么今天又有点儿脏了？ |
| 821605 | HSK 3 | `又` | `example_pinyin` | Gāng cā gānjìng de bōlimén zěnme yì bù xiǎoxīn yòu yìnshàng le shǒuyìnr? | Zuótiān gāng dǎsǎo gānjìng de wūzi, zěnme jīntiān yòu yǒudiǎnr zāng le? |
| 821605 | HSK 3 | `又` | `example_vi` | Cửa kính vừa lau sạch sao lỡ tay một chút lại in dấu tay lên nữa rồi? | Căn phòng hôm qua vừa mới dọn sạch tinh, sao hôm nay lại hơi bẩn nữa rồi? |
| 821606 | HSK 3 | `羽毛球` | `example_zh` | 周末约同事去体育馆打两个小时羽毛球特别解压。 | 周末下午爸爸常常带我去体育馆打两个小时羽毛球。 |
| 821606 | HSK 3 | `羽毛球` | `example_pinyin` | Zhōumò yuē tóngshì qù tǐyùguǎn dǎ liǎng gè xiǎoshí yǔmáoqiú tèbié jiěyā. | Zhōumò xiàwǔ bàba chángcháng dài wǒ qù tǐyùguǎn dǎ liǎng gè xiǎoshí yǔmáoqiú. |
| 821606 | HSK 3 | `羽毛球` | `example_vi` | Cuối tuần rủ đồng nghiệp ra nhà thi đấu đánh cầu lông hai tiếng rất giải tỏa căng thẳng. | Chiều cuối tuần bố hay dẫn tôi tới nhà thi đấu đánh cầu lông hai tiếng đồng hồ. |
| 821607 | HSK 3 | `雨衣` | `example_zh` | 骑电动车的时候穿雨衣比打伞安全得多。 | 下雨的时候骑自行车穿雨衣比打伞安全得多。 |
| 821607 | HSK 3 | `雨衣` | `example_pinyin` | Qí diàndòngchē de shíhou chuān yǔyī bǐ dǎsǎn ānquán de duō. | Xià yǔ de shíhou qí zìxíngchē chuān yǔyī bǐ dǎsǎn ānquán de duō. |
| 821607 | HSK 3 | `雨衣` | `example_vi` | Đi xe máy điện mặc áo mưa an toàn hơn nhiều so với cầm ô. | Khi trời mưa đi xe đạp mặc áo mưa an toàn hơn nhiều so với cầm ô. |
| 821608 | HSK 3 | `语言` | `han_viet` | Ngôn ngữ | Ngữ ngôn |
| 821608 | HSK 3 | `语言` | `example_zh` | 掌握一门新的语言就像是打开了一扇认识世界的窗。 | 学习一种新的语言需要每天坚持听、说、读、写，不要害怕说错。 |
| 821608 | HSK 3 | `语言` | `example_pinyin` | Zhǎngwò yì mén xīn de yǔyán jiù xiàng shì dǎkāi le yí shàn rènshi shìjiè de chuāng. | Xuéxí yì zhǒng xīn de yǔyán xūyào měitiān jiānchí tīng, shuō, dú, xiě, búyào hàipà shuōcuò. |
| 821608 | HSK 3 | `语言` | `example_vi` | Làm chủ một ngôn ngữ mới tựa như mở ra một khung cửa sổ nhìn ra thế giới. | Học một ngôn ngữ mới cần kiên trì nghe, nói, đọc, viết mỗi ngày, đừng sợ nói sai. |
| 821609 | HSK 3 | `遇到` | `example_zh` | 学习过程中遇到困难别灰心，多问问老师和同学。 | 学习上遇到什么难题，都可以来问老师或者问同学。 |
| 821609 | HSK 3 | `遇到` | `example_pinyin` | Xuéxí guòchéng zhōng yùdào kùnnan bié huīxīn, duō wènwen lǎoshī hé tóngxué. | Xuéxí shàng yùdào shénme nántí, dōu kěyǐ lái wèn lǎoshī huòzhě wèn tóngxué. |
| 821609 | HSK 3 | `遇到` | `example_vi` | Trong quá trình học gặp khó khăn đừng nản lòng, hãy hỏi thêm thầy cô và bạn bè. | Trong việc học gặp khó khăn gì đều có thể tới hỏi thầy cô hoặc hỏi bạn học. |
| 821610 | HSK 3 | `遇见` | `example_zh` | 真巧！刚才在地铁站口居然遇见了以前的小学同学。 | 我昨天在地铁站门口遇见了好久不见的老同学！ |
| 821610 | HSK 3 | `遇见` | `example_pinyin` | Zhēn qiǎo! Gāngcái zài dìtiězhànkǒu jūrán yùjiàn le yǐqián de xiǎoxué tóngxué. | Wǒ zuótiān zài dìtiězhàn ménkǒu yùjiàn le hǎojiǔ bú jiàn de lǎo tóngxué! |
| 821610 | HSK 3 | `遇见` | `example_vi` | Trùng hợp thật! Lúc nãy ở cửa ga tàu điện ngầm tự dưng gặp lại bạn học tiểu học cũ. | Hôm qua ở cửa ga tàu điện ngầm mình tình cờ gặp lại người bạn học cũ lâu lắm không gặp! |
| 821611 | HSK 3 | `园` | `example_zh` | 周末去城南的植物园散心呼吸新鲜空气真不错。 | 这个周末爸爸妈妈想带妹妹去花园和动物园玩一天。 |
| 821611 | HSK 3 | `园` | `example_pinyin` | Zhōumò qù chéngnán de zhíwùyuán sànxīn hūxī xīnxiān kōngqì zhēn búcuò. | Zhège zhōumò bàba māma xiǎng dài mèimei qù huāyuán hé dòngwùyuán wán yì tiān. |
| 821611 | HSK 3 | `园` | `example_vi` | Cuối tuần tới vườn thực vật phía nam thành phố hít thở không khí trong lành thật tuyệt. | Cuối tuần này bố mẹ muốn đưa em gái đi vườn hoa và sở thú chơi một ngày. |
| 821612 | HSK 3 | `员` | `example_zh` | 超市收银员工作十分细致，结账速度很快。 | 那位超市服务员工作很认真，对客人非常热情。 |
| 821612 | HSK 3 | `员` | `example_pinyin` | Chāoshì shōuyínyuán gōngzuò shífēn xìzhì, jiézhàng sùdù hěn kuài. | Nà wèi chāoshì fúwùyuán gōngzuò hěn rènzhēn, duì kèrén fēicháng rèqíng. |
| 821612 | HSK 3 | `员` | `example_vi` | Nhân viên thu ngân siêu thị làm việc rất cẩn thận, tốc độ tính tiền cực nhanh. | Nhân viên phục vụ siêu thị kia làm việc rất tận tâm, đón tiếp khách hàng rất niềm nở. |
| 821613 | HSK 3 | `愿意` | `example_zh` | 她性格温和又乐于助人，很愿意把学习笔记分享给大家。 | 陈明同学很热情，非常愿意帮助大家练习汉语对话。 |
| 821613 | HSK 3 | `愿意` | `example_pinyin` | Tā xìnggé wēnhé yòu lèyú zhùrén, hěn yuànyì bǎ xuéxí bǐjì fēnxiǎng gěi dàjiā. | Chén Míng tóngxué hěn rèqíng, fēicháng yuànyì bāngzhù dàjiā liànxí Hànyǔ duìhuà. |
| 821613 | HSK 3 | `愿意` | `example_vi` | Cô ấy tính tình ôn hòa lại hay giúp người, rất sẵn lòng chia sẻ vở ghi cho mọi người. | Bạn Trần Minh rất nhiệt tình, rất sẵn lòng giúp mọi người luyện hội thoại tiếng Hán. |
| 821614 | HSK 3 | `月亮` | `example_zh` | 中秋之夜，又大又圆的月亮高高挂在夜空中。 | 今天晚上天很晴，我们从外面看见天上大大的月亮了。 |
| 821614 | HSK 3 | `月亮` | `example_pinyin` | Zhōngqiū zhī yè, yòu dà yòu yuán de yuèliang gāogāo guà zài yèkōng zhōng. | Jīntiān wǎnshang tiān hěn qíng, wǒmen cóng wàimiàn kànjiàn tiān shàng dàdà de yuèliang le. |
| 821614 | HSK 3 | `月亮` | `example_vi` | Đêm Trung thu, vầng trăng vừa to vừa tròn treo cao trên bầu trời đêm. | Tối nay trời quang đãng, tụi mình từ bên ngoài nhìn thấy vầng trăng to tròn trên bầu trời. |
| 821615 | HSK 3 | `越` | `example_zh` | 这个故事越往后看越有意思，让人一口气想看完。 | 这本书的故事越往后看越有意思，我每天都要看二十页。 |
| 821615 | HSK 3 | `越` | `example_pinyin` | Zhège gùshi yuè wǎng hòu kàn yuè yǒu yìsi, ràng rén yìkǒuqì xiǎng kànwán. | Zhè běn shū de gùshi yuè wǎng hòu kàn yuè yǒu yìsi, wǒ měitiān dōu yào kàn èrshí yè. |
| 821615 | HSK 3 | `越` | `example_vi` | Câu chuyện này càng đọc về sau càng cuốn hút, khiến người ta muốn đọc một lèo cho hết. | Câu chuyện của cuốn sách này càng đọc về sau càng thú vị, ngày nào mình cũng đọc hai mươi trang. |
| 821616 | HSK 3 | `运动会` | `example_zh` | 学校每年十月都会举办秋季田径运动会。 | 明天早上八点，学校要开今年的运动会了。 |
| 821616 | HSK 3 | `运动会` | `example_pinyin` | Xuéxiào měinián shí yuè dōu huì jǔbàn qiūjì tiánjìng yùndònghuì. | Míngtiān zǎoshang bā diǎn, xuéxiào yào kāi jīnnián de yùndònghuì le. |
| 821616 | HSK 3 | `运动会` | `example_vi` | Trường năm nào vào tháng Mười cũng tổ chức hội thao điền kinh mùa thu. | Tám giờ sáng mai, nhà trường sẽ khai mạc hội thao năm nay rồi. |
| 821617 | HSK 3 | `运动员` | `example_zh` | 这位年轻运动员为了参加这次国际大赛刻苦训练了好几年。 | 哥哥是学校里跑得最快的那位足球运动员。 |
| 821617 | HSK 3 | `运动员` | `example_pinyin` | Zhè wèi niánqīng yùndòngyuán wèile cānjiā zhè cì guójì dàsài kèkǔ xùnliàn le hǎo jǐ nián. | Gēge shì xuéxiào lǐ pǎo de zuì kuài de nà wèi zúqiú yùndòngyuán. |
| 821617 | HSK 3 | `运动员` | `example_vi` | Vận động viên trẻ này đã tập luyện gian khổ mấy năm trời cho giải đấu quốc tế lần này. | Anh trai là cầu thủ bóng đá chạy nhanh nhất ở trường. |
| 821618 | HSK 3 | `咱们` | `example_zh` | 时间差不多了，咱们一块儿去图书馆占座位吧！ | 外面的雨已经不下了，咱们一块儿去商店买水果吧！ |
| 821618 | HSK 3 | `咱们` | `example_pinyin` | Shíjiān chàbuduō le, zánmen yíkuàir qù túshūguǎn zhàn zuòwèi ba! | Wàimiàn de yǔ yǐjīng bú xià le, zánmen yíkuàir qù shāngdiàn mǎi shuǐguǒ ba! |
| 821618 | HSK 3 | `咱们` | `example_vi` | Cũng gần đến giờ rồi, tụi mình cùng sang thư viện giữ chỗ đi! | Bên ngoài tạnh mưa rồi, tụi mình cùng nhau ra cửa hàng mua trái cây nhé! |
| 821619 | HSK 3 | `脏` | `example_zh` | 下雨天路面有泥水，新白鞋很快就变脏了。 | 下雨天骑自行车去上班，我的白色的裤子很快就变脏了。 |
| 821619 | HSK 3 | `脏` | `example_pinyin` | Xiàyǔtiān lùmiàn yǒu níshuǐ, xīn báixié hěn kuài jiù biàn zāng le. | Xiàyǔtiān qí zìxíngchē qù shàngbān, wǒ de báisè de kùzi hěn kuài jiù biàn zāng le. |
| 821619 | HSK 3 | `脏` | `example_vi` | Trời mưa mặt đường có nước bùn, đôi giày trắng mới rất nhanh đã bị bẩn. | Trời mưa đạp xe đi làm, chiếc quần màu trắng của mình chẳng mấy chốc đã bị bẩn. |
| 821620 | HSK 3 | `怎么办` | `example_zh` | 车突然抛锚在路边，离会议开始只剩半小时了，该怎么办呢？ | 外面突然下起大雨，我们又没有带伞，这怎么办呢？ |
| 821620 | HSK 3 | `怎么办` | `example_pinyin` | Chē tūrán pāomáo zài lùbiān, lí huìyì kāishǐ zhǐ shèng bàn xiǎoshí le, gāi zěnme bàn ne? | Wàimiàn tūrán xiàqǐ dàyǔ, wǒmen yòu méiyǒu dài sǎn, zhè zěnme bàn ne? |
| 821620 | HSK 3 | `怎么办` | `example_vi` | Xe tự dưng chết máy bên đường mà chỉ còn nửa tiếng nữa là họp, làm sao đây? | Bên ngoài bất ngờ đổ mưa lớn, tụi mình lại chẳng mang ô, biết làm sao đây? |
| 821621 | HSK 3 | `怎样` | `example_zh` | 不管遇到怎样的困难，保持乐观积极的心态都很重要。 | 我想知道在这样冷的冬天，北方的人是怎样过节的。 |
| 821621 | HSK 3 | `怎样` | `example_pinyin` | Bùguǎn yùdào zěnyàng de kùnnan, bǎochí lèguān jījí de xīntài dōu hěn zhòngyào. | Wǒ xiǎng zhīdào zài zhèyàng lěng de dōngtiān, běifāng de rén shì zěnyàng guòjié de. |
| 821621 | HSK 3 | `怎样` | `example_vi` | Bất luận gặp phải khó khăn như thế nào, giữ tâm thế lạc quan tích cực vẫn rất quan trọng. | Tôi muốn biết vào mùa đông lạnh giá như thế này, người miền Bắc đón lễ tết như thế nào. |
| 821622 | HSK 3 | `站` | `example_zh` | 站在讲台上发言时请挺直身体，声音响亮。 | 请大家先站在门外边等一会儿，教室里面正在打扫呢。 |
| 821622 | HSK 3 | `站` | `example_pinyin` | Zhàn zài jiǎngtái shàng fāyán shí qǐng tǐngzhí shēntǐ, shēngyīn xiǎngliàng. | Qǐng dàjiā xiān zhàn zài mén wàibian děng yíhuìr, jiàoshì lǐmiàn zhèngzài dǎsǎo ne. |
| 821622 | HSK 3 | `站` | `example_vi` | Khi đứng phát biểu trên bục hãy giữ lưng thẳng và nói to rõ ràng. | Mời mọi người đứng đợi ở bên ngoài cửa một lát, trong phòng học đang quét dọn đấy. |
| 821624 | HSK 3 | `照` | `example_zh` | 温暖的春光静静地照在书桌和盛开的兰花上。 | 今天早上太阳照进房间里，真舒服！ |
| 821624 | HSK 3 | `照` | `example_pinyin` | Wēnnuǎn de chūnguāng jìngjìng de zhào zài shūzhuō hé shèngkāi de lánhuā shàng. | Jīntiān zǎoshang tàiyáng zhàojìn fángjiān lǐ, zhēn shūfu! |
| 821624 | HSK 3 | `照` | `example_vi` | Ánh nắng xuân ấm áp dịu dàng chiếu lên bàn học và chậu lan đang nở rộ. | Sáng nay ánh nắng mặt trời chiếu rọi vào trong phòng thật dễ chịu! |
| 821625 | HSK 3 | `照片` | `example_zh` | 这张全家福照片是去年春节大家一起在院子里拍的。 | 这张好看的照片是去年春节我们在北京公园照的。 |
| 821625 | HSK 3 | `照片` | `example_pinyin` | Zhè zhāng quánjiāfú zhàopiàn shì qùnián Chūnjié dàjiā yìqǐ zài yuànzi lǐ pāi de. | Zhè zhāng hǎokàn de zhàopiàn shì qùnián Chūnjié wǒmen zài Běijīng gōngyuán zhào de. |
| 821625 | HSK 3 | `照片` | `example_vi` | Tấm ảnh đại gia đình này được cả nhà chụp chung ngoài sân vào dịp Tết năm ngoái. | Tấm ảnh đẹp này là ảnh chúng tôi chụp ở công viên Bắc Kinh dịp Tết năm ngoái. |
| 821626 | HSK 3 | `照相` | `han_viet` | Chiếu tương | Chiếu tướng |
| 821626 | HSK 3 | `照相` | `example_zh` | 公园花开得这么热闹，咱们站在花坛前面一起照张相吧！ | 这里的花开得这么好看，咱们一块儿站在这里照相吧！ |
| 821626 | HSK 3 | `照相` | `example_pinyin` | Gōngyuán huā kāi de zhème rènao, zánmen zhàn zài huātán qiánmiàn yìqǐ zhào zhāng xiàng ba! | Zhèlǐ de huā kāi de zhème hǎokàn, zánmen yíkuàir zhàn zài zhèlǐ zhàoxiàng ba! |
| 821626 | HSK 3 | `照相` | `example_vi` | Hoa công viên nở rực rỡ thế này, tụi mình đứng trước bồn hoa chụp chung kiểu ảnh nhé! | Hoa ở đây nở đẹp thế này, tụi mình cùng đứng ở đây chụp ảnh nhé! |
| 821627 | HSK 3 | `直到` | `example_zh` | 昨天晚上雨一直下到半夜两点多，直到凌晨才渐渐停下来。 | 昨天晚上我一直在写作业，直到十一点半才去睡觉。 |
| 821627 | HSK 3 | `直到` | `example_pinyin` | Zuótiān wǎnshang yǔ yìzhí xiàdào bànyè liǎng diǎn duō, zhídào língchén cái jiànjiàn tíng xiàlái. | Zuótiān wǎnshang wǒ yìzhí zài xiě zuòyè, zhídào shíyī diǎn bàn cái qù shuìjiào. |
| 821627 | HSK 3 | `直到` | `example_vi` | Tối qua mưa rơi suốt tới hơn hai giờ khuya, mãi đến rạng sáng mới tạnh dần. | Tối qua mình vẫn luôn làm bài tập, mãi đến mười một giờ rưỡi mới đi ngủ. |
| 821628 | HSK 3 | `只` | `example_zh` | 这门选修课目前只剩最后三个报名名额了。 | 弟弟现在只学了半年汉语，但是已经认识很多汉字了。 |
| 821628 | HSK 3 | `只` | `example_pinyin` | Zhè mén xuǎnxiūkè mùqián zhǐ shèng zuìhòu sān gè bàomíng míng'é le. | Dìdi xiànzài zhǐ xué le bàn nián Hànyǔ, dànshì yǐjīng rènshi hěn duō Hànzì le. |
| 821628 | HSK 3 | `只` | `example_vi` | Môn tự chọn này hiện tại chỉ còn lại ba suất đăng ký cuối cùng thôi. | Em trai hiện mới học tiếng Hán nửa năm, nhưng đã nhận biết được nhiều chữ Hán rồi. |
| 821629 | HSK 3 | `只能` | `example_zh` | 因为忘记带伞，外面又下着大雨，大家只能在商场门口等雨停。 | 今天外面的风太大了，我们不能去公园，只能在家休息。 |
| 821629 | HSK 3 | `只能` | `example_pinyin` | Yīnwèi wàngjì dài sǎn, wàimiàn yòu xiàzhe dàyǔ, dàjiā zhǐ néng zài shāngchǎng ménkǒu děng yǔ tíng. | Jīntiān wàimiàn de fēng tài dà le, wǒmen bù néng qù gōngyuán, zhǐ néng zài jiā xiūxi. |
| 821629 | HSK 3 | `只能` | `example_vi` | Vì quên mang ô mà ngoài trời mưa to, mọi người đành phải đứng ở sảnh trung tâm đợi tạnh. | Hôm nay bên ngoài gió lớn quá, tụi mình không thể ra công viên, chỉ có thể nghỉ ở nhà. |
| 821630 | HSK 3 | `只是` | `example_zh` | 他并没有生你的气，只是这两天为了准备报告比较累而已。 | 他今天没有生气，只是工作太忙，有点儿累了。 |
| 821630 | HSK 3 | `只是` | `example_pinyin` | Tā bìng méiyǒu shēng nǐ de qì, zhǐshì zhè liǎng tiān wèile zhǔnbèi bàogào bǐjiào lèi éryǐ. | Tā jīntiān méiyǒu shēngqì, zhǐshì gōngzuò tài máng, yǒudiǎnr lèi le. |
| 821630 | HSK 3 | `只是` | `example_vi` | Cậu ấy chẳng giận bạn đâu, chỉ là mấy hôm nay chuẩn bị báo cáo nên hơi mệt thôi. | Hôm nay cậu ấy không giận đâu, chỉ là công việc bận quá nên hơi mệt thôi. |
| 821631 | HSK 3 | `只要` | `example_zh` | 只要心里真正喜欢这门语言，每天读读背背就不觉得枯燥。 | 只要每天认真多读多写，学习汉语其实一点儿也不难。 |
| 821631 | HSK 3 | `只要` | `example_pinyin` | Zhǐyào xīn lǐ zhēnzhèng xǐhuan zhè mén yǔyán, měitiān dúdu bèibei jiù bù juéde kūzào. | Zhǐyào měitiān rènzhēn duō dú duō xiě, xuéxí Hànyǔ qíshí yìdiǎnr yě bù nán. |
| 821631 | HSK 3 | `只要` | `example_vi` | Chỉ cần trong lòng thực sự yêu thích ngôn ngữ này thì mỗi ngày đọc học sẽ không thấy khô khan. | Chỉ cần mỗi ngày chăm chỉ đọc nhiều viết nhiều, học tiếng Hán thực ra chẳng khó chút nào. |
| 821632 | HSK 3 | `只有` | `example_zh` | 只有养成独立思考的习惯，才能真正把学到的知识用活。 | 只有每天坚持锻炼身体，才能越来越健康。 |
| 821632 | HSK 3 | `只有` | `example_pinyin` | Zhǐyǒu yǎngchéng dúlì sīkǎo de xíguàn, cái néng zhēnzhèng bǎ xuédào de zhīshi yònghuó. | Zhǐyǒu měitiān jiānchí duànliàn shēntǐ, cái néng yuèláiyuè jiànkāng. |
| 821632 | HSK 3 | `只有` | `example_vi` | Chỉ có rèn thói quen tự tư duy mới có thể thực sự vận dụng linh hoạt kiến thức đã học. | Chỉ có kiên trì tập luyện thân thể mỗi ngày mới có thể càng ngày càng khỏe mạnh. |
| 821633 | HSK 3 | `纸` | `example_zh` | 书写练习可以用废纸背面，既节约纸张又保护环境。 | 请给我两张干净的纸，我想写几个新汉字。 |
| 821633 | HSK 3 | `纸` | `example_pinyin` | Shūxiě liànxí kěyǐ yòng fèizhǐ bèimiàn, jì jiéyuē zhǐzhāng yòu bǎohù huánjìng. | Qǐng gěi wǒ liǎng zhāng gānjìng de zhǐ, wǒ xiǎng xiě jǐ gè xīn Hànzì. |
| 821633 | HSK 3 | `纸` | `example_vi` | Luyện viết chữ có thể tận dụng mặt sau giấy nháp, vừa tiết kiệm vừa bảo vệ môi trường. | Làm ơn cho mình xin hai tờ giấy sạch, mình muốn viết mấy chữ Hán mới. |
| 821634 | HSK 3 | `中` | `example_zh` | 阅读中文报刊的过程中，遇到生词可以先猜一猜意思。 | 在这一天的工作中，我们学到了很多有用的新方法。 |
| 821634 | HSK 3 | `中` | `example_pinyin` | Yuèdú Zhōngwén bàokān de guòchéng zhōng, yùdào shēngcí kěyǐ xiān cāi yi cāi yìsi. | Zài zhè yì tiān de gōngzuò zhōng, wǒmen xuédào le hěn duō yǒuyòng de xīn fāngfǎ. |
| 821634 | HSK 3 | `中` | `example_vi` | Trong quá trình đọc báo tiếng Trung, gặp từ mới có thể thử đoán nghĩa trước. | Trong công việc ngày hôm nay, chúng tôi đã học được nhiều phương pháp mới hữu ích. |
| 821635 | HSK 3 | `中间` | `example_zh` | 教学楼和图书馆中间是一块开阔的绿色草地。 | 学校图书馆和教室中间有一个很大的绿色草地。 |
| 821635 | HSK 3 | `中间` | `example_pinyin` | Jiàoxuélóu hé túshūguǎn zhōngjiān shì yí kuài kāikuò de lǜsè cǎodì. | Xuéxiào túshūguǎn hé jiàoshì zhōngjiān yǒu yí gè hěn dà de lǜsè cǎodì. |
| 821635 | HSK 3 | `中间` | `example_vi` | Ở giữa tòa giảng đường và thư viện là một bãi cỏ xanh rộng rãi. | Ở giữa thư viện trường và phòng học có một bãi cỏ xanh rất rộng. |
| 821636 | HSK 3 | `种` | `example_zh` | 这家奶茶店推出了几种低糖健康的新口味。 | 这家水果店里有好几种新鲜水果，我买了苹果和西瓜。 |
| 821636 | HSK 3 | `种` | `example_pinyin` | Zhè jiā nǎichádiàn tuīchū le jǐ zhǒng dītáng jiànkāng de xīn kǒuwèi. | Zhè jiā shuǐguǒdiàn lǐ yǒu hǎo jǐ zhǒng xīnxiān shuǐguǒ, wǒ mǎi le píngguǒ hé xīguā. |
| 821636 | HSK 3 | `种` | `example_vi` | Tiệm trà sữa này vừa ra mắt mấy loại vị mới ít đường tốt cho sức khỏe. | Trong tiệm trái cây này có mấy loại quả tươi, mình mua táo và dưa hấu. |
| 821637 | HSK 3 | `周末` | `example_zh` | 你这个周末有什么安排？打算在家休息还是去爬山？ | 这个周末你打算在家里看书，还是跟我去公园爬山？ |
| 821637 | HSK 3 | `周末` | `example_pinyin` | Nǐ zhège zhōumò yǒu shénme ānpái? Dǎsuàn zài jiā xiūxi háishi qù páshān? | Zhège zhōumò nǐ dǎsuàn zài jiālǐ kànshū, háishi gēn wǒ qù gōngyuán páshān? |
| 821637 | HSK 3 | `周末` | `example_vi` | Cuối tuần này bạn có dự định gì không? Định ở nhà nghỉ ngơi hay đi leo núi? | Cuối tuần này bạn định đọc sách ở nhà hay đi công viên leo núi cùng mình? |
| 821638 | HSK 3 | `主要` | `example_zh` | 她大学期间的主要精力都放在了专业研究和外语学习上。 | 这次我们来中国旅游，主要想去北京和上海看看。 |
| 821638 | HSK 3 | `主要` | `example_pinyin` | Tā dàxué qījiān de zhǔyào jīnglì dōu fàngzài le zhuānyè yánjiū hé wàiyǔ xuéxí shàng. | Zhè cì wǒmen lái Zhōngguó lǚyóu, zhǔyào xiǎng qù Běijīng hé Shànghǎi kànkan. |
| 821638 | HSK 3 | `主要` | `example_vi` | Trong thời gian đại học tâm sức chính của cô ấy đều dồn cho chuyên ngành và ngoại ngữ. | Lần này chúng tôi sang Trung Quốc du lịch, chủ yếu muốn tới Bắc Kinh và Thượng Hải tham quan. |
| 821639 | HSK 3 | `住院` | `example_zh` | 外婆不小心摔伤了脚，医生建议她在医院住院观察几天。 | 爷爷昨天晚上发烧住院了，我们今天上午去医院看他。 |
| 821639 | HSK 3 | `住院` | `example_pinyin` | Wàipó bù xiǎoxīn shuāishāng le jiǎo, yīshēng jiànyì tā zài yīyuàn zhùyuàn guānchá jǐ tiān. | Yéye zuótiān wǎnshang fāshāo zhùyuàn le, wǒmen jīntiān shàngwǔ qù yīyuàn kàn tā. |
| 821639 | HSK 3 | `住院` | `example_vi` | Bà ngoại lỡ ngã trẹo chân, bác sĩ khuyên bà nằm viện theo dõi vài ngày. | Tối qua ông nội bị sốt phải nhập viện, sáng nay chúng tôi tới bệnh viện thăm ông. |
| 821640 | HSK 3 | `注意` | `example_zh` | 写汉字时要注意字的结构和各部分的比例，不要写歪。 | 写汉字的时候要注意听老师怎么讲，不要写错了。 |
| 821640 | HSK 3 | `注意` | `example_pinyin` | Xiě Hànzì shí yào zhùyì zì de jiégòu hé gè bùfen de bǐlì, búyào xiěwāi. | Xiě Hànzì de shíhou yào zhùyì tīng lǎoshī zěnme jiǎng, búyào xiěcuò le. |
| 821640 | HSK 3 | `注意` | `example_vi` | Khi viết chữ Hán cần chú ý kết cấu chữ và tỉ lệ các bộ phận, đừng viết lệch. | Khi viết chữ Hán cần chú ý nghe thầy cô giảng giải thế nào, kẻo viết sai. |
| 821641 | HSK 3 | `子` | `example_zh` | 桌子上放着的那个蓝色本子是新学期用的生词记录本。 | 桌子上有三个大盘子和五个新杯子。 |
| 821641 | HSK 3 | `子` | `example_pinyin` | Zhuōzi shàng fàngzhe de nàge lánsè běnzi shì xīn xuéqī yòng de shēngcí jìlùběn. | Zhuōzi shàng yǒu sān gè dà pánzi hé wǔ gè xīn bēizi. |
| 821641 | HSK 3 | `子` | `example_vi` | Cuốn sổ màu xanh đặt trên bàn kia là sổ ghi từ mới dùng cho học kỳ mới. | Trên bàn có ba chiếc đĩa lớn và năm chiếc cốc mới. |
| 821642 | HSK 3 | `字典` | `example_zh` | 遇到不认识的生字时，我们可以按部首查电子字典。 | 遇到不认识的汉字时，我们可以用字典查一查怎么读。 |
| 821642 | HSK 3 | `字典` | `example_pinyin` | Yùdào bú rènshi de shēngzì shí, wǒmen kěyǐ àn bùshǒu chá diànzǐ zìdiǎn. | Yùdào bú rènshi de Hànzì shí, wǒmen kěyǐ yòng zìdiǎn chá yi chá zěnme dú. |
| 821642 | HSK 3 | `字典` | `example_vi` | Khi gặp chữ lạ chưa biết, ta có thể tra tự điển điện tử theo bộ thủ. | Khi gặp chữ Hán chưa biết, chúng ta có thể dùng tự điển tra xem đọc thế nào. |
| 821643 | HSK 3 | `总` | `example_zh` | 爸爸总是记着带好雨伞和钥匙才出门。 | 爸爸早上出门前总记得先看天气，再带好雨衣或伞。 |
| 821643 | HSK 3 | `总` | `example_pinyin` | Bàba zǒng jìzhe dài hǎo yǔsǎn hé yàoshi cái chūmén. | Bàba zǎoshang chūmén qián zǒng jìde xiān kàn tiānqì, zài dài hǎo yǔyī huò sǎn. |
| 821643 | HSK 3 | `总` | `example_vi` | Bố bao giờ cũng nhớ mang kỹ ô và chìa khóa rồi mới ra khỏi cửa. | Buổi sáng trước khi ra khỏi nhà bố luôn nhớ xem thời tiết trước rồi mang áo mưa hoặc ô. |
| 821644 | HSK 3 | `总是` | `example_zh` | 不论工作有多忙，老师总是耐心地认真回答学生的问题。 | 平时工作虽然很忙，但是王老师总是认真回答学生们的问题。 |
| 821644 | HSK 3 | `总是` | `example_pinyin` | Búlùn gōngzuò yǒu duō máng, lǎoshī zǒngshì nàixīn de rènzhēn huídá xuéshēng de wèntí. | Píngshí gōngzuò suīrán hěn máng, dànshì Wáng lǎoshī zǒngshì rènzhēn huídá xuéshēngmen de wèntí. |
| 821644 | HSK 3 | `总是` | `example_vi` | Dù công việc bận rộn đến đâu, cô giáo luôn kiên nhẫn giải đáp từng câu hỏi của học trò. | Ngày thường công việc tuy rất bận, nhưng thầy Vương luôn tận tình giải đáp câu hỏi của học sinh. |
| 821645 | HSK 3 | `嘴` | `example_zh` | 妹妹笑着张开嘴，露出一口整齐的小白牙。 | 弟弟张开嘴高兴地笑了，大家都看见了他的白色的牙。 |
| 821645 | HSK 3 | `嘴` | `example_pinyin` | Mèimei xiàozhe zhāngkāi zuǐ, lùchū yì kǒu zhěngqí de xiǎo báiyá. | Dìdi zhāngkāi zuǐ gāoxìng de xiào le, dàjiā dōu kànjiàn le tā de báisè de yá. |
| 821645 | HSK 3 | `嘴` | `example_vi` | Em gái mỉm cười hé miệng, để lộ hàm răng trắng đều tăm tắp. | Em trai há miệng cười vui vẻ, mọi người đều nhìn thấy hàm răng trắng của em ấy. |
| 821646 | HSK 3 | `最好` | `example_zh` | 周末去热门博物馆参观，最好提前三天在官网预约门票。 | 周末去那个很有名的公园玩，最好早一点儿出门。 |
| 821646 | HSK 3 | `最好` | `example_pinyin` | Zhōumò qù rèmén bówùguǎn cānguān, zuìhǎo tíqián sān tiān zài guānwǎng yùyuē ménpiào. | Zhōumò qù nàge hěn yǒumíng de gōngyuán wán, zuìhǎo zǎo yìdiǎnr chūmén. |
| 821646 | HSK 3 | `最好` | `example_vi` | Cuối tuần đi tham quan bảo tàng nổi tiếng, tốt nhất nên đặt vé trên trang web trước ba ngày. | Cuối tuần đi chơi công viên rất nổi tiếng kia, tốt nhất nên ra khỏi nhà sớm một chút. |
| 821647 | HSK 3 | `最后` | `example_zh` | 不管过程遇到多少困难，他还是咬牙坚持到了最后。 | 这个故事的最后，小男孩儿终于找回了自己的小狗。 |
| 821647 | HSK 3 | `最后` | `example_pinyin` | Bùguǎn guòchéng yùdào duōshao kùnnan, tā háishi yǎoyá jiānchí dào le zuìhòu. | Zhège gùshi de zuìhòu, xiǎo nánháir zhōngyú zhǎohuí le zìjǐ de xiǎo gǒu. |
| 821647 | HSK 3 | `最后` | `example_vi` | Dù quá trình gặp biết bao khó khăn, cậu ấy vẫn kiên cường cố gắng đến phút cuối cùng. | Cuối câu chuyện này, cậu bé cuối cùng đã tìm lại được chú cún con của mình. |
| 821648 | HSK 3 | `最近` | `example_zh` | 最近因为公司项目较忙，我经常晚上九点才下班。 | 最近这几个星期公司事情特别多，爸爸常常很晚才回家。 |
| 821648 | HSK 3 | `最近` | `example_pinyin` | Zuìjìn yīnwèi gōngsī xiàngmù jiào máng, wǒ jīngcháng wǎnshang jiǔ diǎn cái xiàbān. | Zuìjìn zhè jǐ gè xīngqī gōngsī shìqing tèbié duō, bàba chángcháng hěn wǎn cái huíjiā. |
| 821648 | HSK 3 | `最近` | `example_vi` | Dạo này vì dự án công ty khá bận nên tôi thường chín giờ tối mới tan làm. | Mấy tuần gần đây công ty nhiều việc đặc biệt, bố thường rất muộn mới về đến nhà. |
| 821649 | HSK 3 | `作业` | `example_zh` | 每次布置的听写作业她都按时保质完成。 | 妹妹每天下午放学回家以后，总是先做好作业再看电视。 |
| 821649 | HSK 3 | `作业` | `example_pinyin` | Měi cì bùzhì de tīngxiě zuòyè tā dōu ànshí bǎozhì wánchéng. | Mèimei měitiān xiàwǔ fàngxué huíjiā yǐhòu, zǒngshì xiān zuòhǎo zuòyè zài kàn diànshì. |
| 821649 | HSK 3 | `作业` | `example_vi` | Mỗi lần giao bài tập chép chính tả cô ấy đều hoàn thành đúng hạn và chất lượng. | Chiều nào em gái tan học về đến nhà cũng luôn làm xong bài tập trước rồi mới xem tivi. |
