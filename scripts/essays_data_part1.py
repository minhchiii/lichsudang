# -*- coding: utf-8 -*-
"""Essay questions E01 - E22 (Chương nhập môn & Chương 1: 1930 - 1945)."""


def page_to_pdf(printed_page: int) -> int | None:
    if printed_page == 11:
        return 1
    if 12 <= printed_page <= 439:
        return (printed_page - 8) // 2
    return None


def imgs(pages: list[int], extra: list[str] | None = None) -> list[str]:
    res = [f"/textbook_pages/p{p:03d}.webp" for p in pages]
    if extra:
        res.extend(extra)
    return res


ESSAYS_PART_1 = [
    {
        "id": "E01",
        "title": "Đối tượng, phương pháp nghiên cứu, chức năng và nhiệm vụ của môn học Lịch sử Đảng Cộng sản Việt Nam",
        "chapter": 0,
        "chapterTitle": "Chương nhập môn",
        "category": "ly-thuyet",
        "sources": [
            {
                "sourceId": "de-cuong-cu",
                "sourceName": "Đề cương tự luận (cũ)",
                "originalLabel": "Câu 1",
            }
        ],
        "outline": {
            "introduction": [
                "Môn học Lịch sử Đảng Cộng sản Việt Nam là một chuyên ngành của khoa học lịch sử, nghiên cứu có hệ thống quá trình ra đời, phát triển và hoạt động lãnh đạo của Đảng qua các thời kỳ lịch sử.",
                "Việc nắm vững đối tượng, chức năng, nhiệm vụ và phương pháp nghiên cứu giúp người học hiểu đúng bản chất khoa học, cách mạng của Đảng."
            ],
            "body": [
                {
                    "heading": "1. Đối tượng nghiên cứu của môn học",
                    "points": [
                        "Sự ra đời, phát triển và hoạt động lãnh đạo của Đảng Cộng sản Việt Nam qua các thời kỳ lịch sử.",
                        "Hệ thống các sự kiện lịch sử Đảng gắn trực tiếp với sự lãnh đạo của Đảng (phân biệt với sự kiện lịch sử dân tộc nói chung).",
                        "Cương lĩnh, đường lối, chủ trương, chính sách lớn của Đảng qua các giai đoạn (Cương lĩnh 2/1930, Luận cương 10/1930, Chính cương 2/1951, Cương lĩnh 1991, Cương lĩnh bổ sung phát triển 2011).",
                        "Quá trình chỉ đạo, tổ chức thực tiễn của Đảng, làm rõ thắng lợi, thành tựu, hạn chế và bài học kinh nghiệm.",
                        "Hệ thống tổ chức Đảng và công tác xây dựng Đảng về chính trị, tư tưởng, tổ chức và đạo đức."
                    ]
                },
                {
                    "heading": "2. Chức năng và nhiệm vụ của khoa học Lịch sử Đảng",
                    "points": [],
                    "subSections": [
                        {
                            "subHeading": "a) Chức năng",
                            "points": [
                                "Chức năng nhận thức: Nhận thức đầy đủ, có hệ thống tri thức về sự lãnh đạo, đấu tranh và cầm quyền của Đảng; nắm quy luật cách mạng giải phóng dân tộc và đi lên CNXH.",
                                "Chức năng giáo dục: Giáo dục tinh thần yêu nước, tự tôn dân tộc, lý tưởng độc lập dân tộc gắn liền với CNXH, chủ nghĩa anh hùng cách mạng và đạo đức cách mạng.",
                                "Chức năng dự báo và phê phán: Từ quá khứ nhận diện hiện tại, dự báo tương lai; thực hiện tự phê bình và phê bình, đấu tranh chống suy thoái, 'tự diễn biến', 'tự chuyển hóa'."
                            ]
                        },
                        {
                            "subHeading": "b) Nhiệm vụ",
                            "points": [
                                "Trình bày có hệ thống Cương lĩnh, đường lối của Đảng, chứng minh giá trị khoa học và hiện thực.",
                                "Tái hiện tiến trình lịch sử lãnh đạo, đấu tranh của Đảng một cách trung thực, khách quan.",
                                "Tổng kết lịch sử của Đảng, rút ra kinh nghiệm, bài học và quy luật riêng của cách mạng Việt Nam.",
                                "Làm rõ vai trò, sức chiến đấu của hệ thống tổ chức Đảng từ Trung ương đến cơ sở và các tấm gương tiêu biểu."
                            ]
                        }
                    ]
                },
                {
                    "heading": "3. Phương pháp nghiên cứu và học tập",
                    "points": [
                        "Cơ sở phương pháp luận: Chủ nghĩa duy vật biện chứng, chủ nghĩa duy vật lịch sử và tư tưởng Hồ Chí Minh; quán triệt tính khách quan, toàn diện, phát triển và lịch sử cụ thể.",
                        "Hai phương pháp cơ bản: Phương pháp lịch sử (tái hiện diễn biến cụ thể, sinh động, thời gian, không gian) và Phương pháp logic (khái quát bản chất, quy luật, khuynh hướng chung).",
                        "Các phương pháp bổ trợ: Phương pháp tổng kết thực tiễn gắn với nghiên cứu lý luận, phương pháp so sánh, làm việc nhóm, thảo luận và ứng dụng công nghệ thông tin."
                    ]
                }
            ],
            "conclusion": [
                "Học tập môn Lịch sử Đảng đòi hỏi sự thống nhất giữa tính khoa học và tính Đảng, gắn lý luận với thực tiễn.",
                "Đây là nền tảng củng cố bản lĩnh chính trị và phương pháp tư duy biện chứng cho sinh viên."
            ]
        },
        "keywords": [
            "sự ra đời và lãnh đạo của Đảng",
            "Cương lĩnh, đường lối",
            "nhận thức",
            "giáo dục",
            "dự báo và phê phán",
            "phương pháp lịch sử",
            "phương pháp logic",
            "tính khoa học và tính Đảng"
        ],
        "rubricChecklist": [
            {"id": "r1", "label": "Nêu đúng 4 nội dung thuộc đối tượng nghiên cứu (sự kiện, đường lối, tổ chức thực tiễn, xây dựng Đảng)", "weight": 25},
            {"id": "r2", "label": "Phân tích đủ 3 chức năng: nhận thức, giáo dục, dự báo và phê phán", "weight": 25},
            {"id": "r3", "label": "Trình bày đủ 4 nhiệm vụ cốt lõi của khoa học Lịch sử Đảng", "weight": 20},
            {"id": "r4", "label": "Nêu rõ phương pháp luận Mác-Lênin và hai phương pháp cơ bản (lịch sử, logic)", "weight": 20},
            {"id": "r5", "label": "Tổng kết được mối quan hệ giữa tính khoa học, tính Đảng và liên hệ sinh viên", "weight": 10}
        ],
        "studentReflection": (
            "Đối với sinh viên ngành Kỹ thuật mật mã / An toàn thông tin (KMA), phương pháp lịch sử và phương pháp logic có giá trị trực tiếp giống như tư duy điều tra số (Digital Forensics) và phân tích mối đe dọa: muốn bảo vệ hệ thống và xử lý sự cố hiện tại phải truy vết chính xác chuỗi sự kiện trong quá khứ (lịch sử), từ đó khái quát thành quy luật tấn công - phòng thủ (logic) và chủ động dự báo nguy cơ an ninh mạng."
        ),
        "citation": {
            "chapterSection": "Chương nhập môn, Mục I, II, III",
            "printedPage": "13-28",
            "pdfPage": page_to_pdf(13),
            "pageImages": imgs([13, 17, 21, 24, 26, 27]),
            "keyQuote": "Đối tượng nghiên cứu của khoa học Lịch sử Đảng là sự ra đời, phát triển và hoạt động lãnh đạo của Đảng qua các thời kỳ lịch sử.",
            "status": "verified",
        },
    },
    {
        "id": "E02",
        "title": "Phân tích những chuyển biến của tình hình chính trị, kinh tế, xã hội Việt Nam cuối thế kỷ XIX – đầu thế kỷ XX dưới ách thống trị của thực dân Pháp và ý nghĩa lịch sử",
        "chapter": 1,
        "chapterTitle": "Chương 1 (1930 - 1945)",
        "category": "ly-thuyet",
        "sources": [
            {
                "sourceId": "at20-2025",
                "sourceName": "Đề tự luận Cuối kỳ 2025 AT20",
                "originalLabel": "Đề 2",
            },
            {
                "sourceId": "tu-luan-29",
                "sourceName": "Ngân hàng 29 câu Tự luận",
                "originalLabel": "Câu 20",
            },
            {
                "sourceId": "de-cuong-cu",
                "sourceName": "Đề cương tự luận (cũ)",
                "originalLabel": "Câu 2",
            },
        ],
        "outline": {
            "introduction": [
                "Ngày 1/9/1858, thực dân Pháp nổ súng xâm lược Việt Nam tại Đà Nẵng. Sau Hiệp ước Patơnốt (6/6/1884), triều đình nhà Nguyễn đầu hàng hoàn toàn, Việt Nam trở thành thuộc địa của thực dân Pháp.",
                "Từ năm 1897 (khai thác thuộc địa lần I) và 1919–1929 (lần II), chính sách cai trị của Pháp đã làm biến đổi sâu sắc cơ cấu chính trị, kinh tế, văn hóa và xã hội Việt Nam."
            ],
            "body": [
                {
                    "heading": "1. Chuyển biến về chính trị, kinh tế, văn hóa",
                    "points": [
                        "Về chính trị: Thực hiện chính sách 'chia để trị' thâm độc — chia Việt Nam thành ba kỳ (Bắc Kỳ, Trung Kỳ, Nam Kỳ) với các chế độ chính trị khác nhau nằm trong Liên bang Đông Dương (1887); duy trì chính quyền phong kiến bản xứ làm tay sai; thiết lập chế độ độc tài chuyên chế.",
                        "Về kinh tế: Tiến hành hai cuộc khai thác thuộc địa (1897–1914 và 1919–1929) biến Việt Nam thành thị trường tiêu thụ hàng hóa, nơi vơ vét tài nguyên và bóc lột nhân công rẻ mạt. Kinh tế có bước phát triển cục bộ về hạ tầng, đồn điền, hầm mỏ nhưng phát triển què quặt, mất cân đối, lệ thuộc hoàn toàn vào chính quốc Pháp.",
                        "Về văn hóa – xã hội: Thực hiện chính sách 'ngu dân', lập nhà tù nhiều hơn trường học (nhà tù Côn Đảo 1862), đầu độc bằng rượu cồn, thuốc phiện, du nhập văn hóa nô dịch."
                    ]
                },
                {
                    "heading": "2. Chuyển biến về cơ cấu giai cấp và mâu thuẫn xã hội",
                    "points": [
                        "Tính chất xã hội biến đổi từ xã hội phong kiến độc lập sang xã hội thuộc địa nửa phong kiến.",
                        "Các giai cấp cũ bị phân hóa: Giai cấp địa chủ phân hóa (một bộ phận cấu kết làm tay sai cho Pháp, bộ phận khác có tinh thần yêu nước); Giai cấp nông dân (hơn 90% dân số) bị áp bức bóc lột nặng nề bởi cả đế quốc và phong kiến, có tinh thần đấu tranh kiên cường.",
                        "Các giai cấp, tầng lớp mới xuất hiện: Giai cấp công nhân (hình thành gắn với khai thác thuộc địa, mang đặc điểm xuất thân từ nông dân, sớm tiếp thu tư tưởng tiên tiến, có năng lực lãnh đạo cách mạng); Giai cấp tư sản (phân hóa thành tư sản mại bản và tư sản dân tộc yếu ớt); Tầng lớp tiểu tư sản (nhạy cảm chính trị nhưng bấp bênh, không thể lãnh đạo cách mạng)."
                    ]
                },
                {
                    "heading": "3. Ý nghĩa của những chuyển biến đối với cách mạng Việt Nam",
                    "points": [
                        "Làm nảy sinh hai mâu thuẫn cơ bản: mâu thuẫn giữa dân tộc Việt Nam với đế quốc Pháp xâm lược và mâu thuẫn giữa nông dân với địa chủ phong kiến — trong đó mâu thuẫn dân tộc là mâu thuẫn chủ yếu, gay gắt nhất.",
                        "Đặt ra hai nhiệm vụ chiến lược cho cách mạng Việt Nam: đánh đổ đế quốc giành độc lập dân tộc và đánh đổ phong kiến giành ruộng đất cho dân cày (trong đó giải phóng dân tộc là nhiệm vụ hàng đầu).",
                        "Sự ra đời và trưởng thành của giai cấp công nhân tạo cơ sở xã hội tất yếu để tiếp nhận chủ nghĩa Mác – Lênin, chuẩn bị cho sự ra đời chính đảng cách mạng tiên phong."
                    ]
                }
            ],
            "conclusion": [
                "Chính sách thống trị của thực dân Pháp tuy gây ra đau thương, kìm hãm đất nước, nhưng khách quan đã làm xuất hiện lực lượng xã hội mới (đặc biệt là giai cấp công nhân) và đặt ra yêu cầu bức thiết tìm con đường cứu nước mới.",
                "Đó là tiền đề khách quan dẫn tới bước ngoặt thành lập Đảng Cộng sản Việt Nam năm 1930."
            ]
        },
        "keywords": [
            "thuộc địa nửa phong kiến",
            "chia để trị",
            "khai thác thuộc địa",
            "mâu thuẫn chủ yếu",
            "giai cấp công nhân",
            "nông dân",
            "tư sản dân tộc",
            "tiểu tư sản",
            "giải phóng dân tộc"
        ],
        "rubricChecklist": [
            {"id": "r1", "label": "Trình bày chính xác chuyển biến chính trị ('chia để trị'), kinh tế (khai thác thuộc địa què quặt) và văn hóa ('ngu dân')", "weight": 25},
            {"id": "r2", "label": "Phân tích sự phân hóa 2 giai cấp cũ (địa chủ, nông dân) và sự ra đời 3 giai tầng mới (công nhân, tư sản, tiểu tư sản)", "weight": 30},
            {"id": "r3", "label": "Chỉ rõ tính chất xã hội mới (thuộc địa nửa phong kiến) và 2 mâu thuẫn cơ bản (mâu thuẫn dân tộc là chủ yếu)", "weight": 25},
            {"id": "r4", "label": "Khái quát ý nghĩa lịch sử: quy định nhiệm vụ CM và vai trò sứ mệnh lịch sử của giai cấp công nhân", "weight": 20}
        ],
        "studentReflection": (
            "Nhìn từ lịch sử biến đổi cơ cấu xã hội đầu thế kỷ XX, mỗi cuộc chuyển dịch công nghệ và kinh tế lớn đều tạo ra những lực lượng xã hội tiên phong mới. Ngày nay trong kỷ nguyên chuyển đổi số, lực lượng kỹ sư công nghệ và an toàn thông tin KMA chính là đội ngũ trí thức kỹ thuật giữ vai trò xung kích bảo vệ chủ quyền số quốc gia, không để đất nước rơi vào thế lệ thuộc công nghệ như bài học mất chủ quyền kinh tế - chính trị thời thuộc địa."
        ),
        "citation": {
            "chapterSection": "Chương 1, Mục I.1.b",
            "printedPage": "38-43",
            "pdfPage": page_to_pdf(38),
            "pageImages": imgs([38, 39, 40, 41, 42, 43]),
            "keyQuote": "Chính sách cai trị và khai thác, bóc lột của thực dân Pháp đã làm phân hóa những giai cấp vốn là của chế độ phong kiến (địa chủ, nông dân), đồng thời hình thành những giai cấp, tầng lớp mới (công nhân, tư sản dân tộc, tiểu tư sản) với thái độ chính trị khác nhau.",
            "status": "verified",
        },
    },
    {
        "id": "E03",
        "title": "Công lao to lớn của đồng chí Nguyễn Ái Quốc trong quá trình vận động và chuẩn bị các điều kiện thành lập Đảng Cộng sản Việt Nam. Liên hệ trách nhiệm bản thân",
        "chapter": 1,
        "chapterTitle": "Chương 1 (1930 - 1945)",
        "category": "ly-thuyet",
        "sources": [
            {
                "sourceId": "at20-2025",
                "sourceName": "Đề tự luận Cuối kỳ 2025 AT20",
                "originalLabel": "Đề 1",
            },
            {
                "sourceId": "tu-luan-29",
                "sourceName": "Ngân hàng 29 câu Tự luận",
                "originalLabel": "Câu 2",
            },
            {
                "sourceId": "de-cuong-cu",
                "sourceName": "Đề cương tự luận (cũ)",
                "originalLabel": "Câu 3",
            },
        ],
        "outline": {
            "introduction": [
                "Cuối thế kỷ XIX – đầu thế kỷ XX, các phong trào yêu nước theo khuynh hướng phong kiến và dân chủ tư sản đều lần lượt thất bại, đặt cách mạng Việt Nam vào cuộc khủng hoảng sâu sắc về đường lối và giai cấp lãnh đạo.",
                "Giữa đêm trường nô lệ đó, lãnh tụ Nguyễn Ái Quốc đã ra đi tìm đường cứu nước (5/6/1911) và đóng vai trò quyết định trực tiếp trong việc chuẩn bị và sáng lập Đảng Cộng sản Việt Nam."
            ],
            "body": [
                {
                    "heading": "1. Tìm ra con đường cứu nước đúng đắn cho dân tộc (1911 – 1920)",
                    "points": [
                        "Khảo nghiệm thực tiễn qua nhiều châu lục, nhận thức rõ bản chất chung của chủ nghĩa thực dân và phân biệt rạch ròi giữa nhân dân lao động với giai cấp bóc lột.",
                        "Năm 1919 gửi Bản Yêu sách của nhân dân An Nam tới Hội nghị Vécxây, hiểu rõ sự giả dối của chủ nghĩa đế quốc.",
                        "Tháng 7/1920, đọc bản 'Sơ thảo lần thứ nhất những luận cương về vấn đề dân tộc và vấn đề thuộc địa' của V.I. Lênin, tìm thấy con đường giải phóng dân tộc duy nhất đúng: con đường cách mạng vô sản.",
                        "Tháng 12/1920, tại Đại hội lần thứ XVIII Đảng Xã hội Pháp (Đại hội Tua), bỏ phiếu tán thành gia nhập Quốc tế III và tham gia sáng lập Đảng Cộng sản Pháp, trở thành người cộng sản đầu tiên của Việt Nam."
                    ]
                },
                {
                    "heading": "2. Chuẩn bị các điều kiện về tư tưởng, chính trị và tổ chức (1921 – 1929)",
                    "points": [],
                    "subSections": [
                        {
                            "subHeading": "a) Chuẩn bị về tư tưởng",
                            "points": [
                                "Tham gia sáng lập Hội Liên hiệp thuộc địa, ra báo Le Paria (Người cùng khổ), viết nhiều bài trên Nhân đạo, Đời sống công nhân... lên án chủ nghĩa thực dân và truyền bá tư tưởng Mác – Lênin.",
                                "Tác phẩm 'Đường cách mệnh' (1927) khẳng định Đảng muốn vững phải có chủ nghĩa làm cốt (chủ nghĩa Mác – Lênin)."
                            ]
                        },
                        {
                            "subHeading": "b) Chuẩn bị về chính trị",
                            "points": [
                                "Xây dựng hệ thống luận điểm về cách mạng giải phóng dân tộc ở thuộc địa: gắn giải phóng dân tộc với giải phóng giai cấp; cách mạng thuộc địa có tính chủ động, có thể thắng lợi trước chính quốc.",
                                "Xác định lực lượng cách mạng: 'công nông là gốc cách mệnh', trí thức, tiểu tư sản là bầu bạn; khẳng định vai trò tiên phong lãnh đạo của Đảng Cộng sản ('Đảng có vững cách mệnh mới thành công')."
                            ]
                        },
                        {
                            "subHeading": "c) Chuẩn bị về tổ chức",
                            "points": [
                                "Tháng 2/1925 thành lập nhóm Cộng sản đoàn; tháng 6/1925 thành lập Hội Việt Nam Cách mạng Thanh niên tại Quảng Châu, xuất bản báo Thanh niên (21/6/1925) và mở các lớp huấn luyện cán bộ cách mạng.",
                                "Chỉ đạo phong trào 'Vô sản hóa' (từ 1928) đưa cán bộ vào nhà máy, hầm mỏ, đồn điền rèn luyện và truyền bá chủ nghĩa Mác – Lênin vào phong trào công nhân."
                            ]
                        }
                    ]
                },
                {
                    "heading": "3. Chủ trì Hội nghị hợp nhất các tổ chức cộng sản và soạn thảo Cương lĩnh chính trị đầu tiên (2/1930)",
                    "points": [
                        "Trước sự phân tán của 3 tổ chức cộng sản năm 1929, Nguyễn Ái Quốc từ Xiêm chủ động sang Hồng Kông triệu tập và chủ trì Hội nghị hợp nhất (6/1 – 7/2/1930) thống nhất thành Đảng Cộng sản Việt Nam.",
                        "Trực tiếp soạn thảo Chánh cương vắn tắt, Sách lược vắn tắt (Cương lĩnh chính trị đầu tiên của Đảng), Chương trình tóm tắt và Điều lệ vắn tắt, vạch ra đường lối đúng đắn, sáng tạo cho cách mạng Việt Nam."
                    ]
                }
            ],
            "conclusion": [
                "Công lao của Nguyễn Ái Quốc là nhân tố quyết định dẫn tới sự ra đời của Đảng Cộng sản Việt Nam — sản phẩm kết hợp chủ nghĩa Mác – Lênin với phong trào công nhân và phong trào yêu nước.",
                "Liên hệ bản thân sinh viên: Không ngừng học tập nâng cao bản lĩnh chính trị, rèn luyện chuyên môn kỹ thuật, giữ vững lý tưởng độc lập dân tộc và tinh thần tự lực tự cường trong kỷ nguyên mới."
            ]
        },
        "keywords": [
            "cách mạng vô sản",
            "Luận cương của Lênin",
            "Đại hội Tua",
            "chuẩn bị tư tưởng",
            "chuẩn bị chính trị",
            "chuẩn bị tổ chức",
            "Đường cách mệnh",
            "Hội Việt Nam Cách mạng Thanh niên",
            "Hội nghị hợp nhất",
            "Cương lĩnh chính trị đầu tiên"
        ],
        "rubricChecklist": [
            {"id": "r1", "label": "Nêu được hành trình tìm ra con đường cứu nước vô sản (1911 - 7/1920 - 12/1920)", "weight": 20},
            {"id": "r2", "label": "Phân tích đầy đủ 3 mặt chuẩn bị: Tư tưởng (báo chí, Đường cách mệnh), Chính trị (luận điểm CM GPDT), Tổ chức (Hội VNCMTN, Vô sản hóa)", "weight": 35},
            {"id": "r3", "label": "Trình bày vai trò chủ trì Hội nghị hợp nhất (1-2/1930) và soạn thảo Cương lĩnh chính trị đầu tiên", "weight": 25},
            {"id": "r4", "label": "Đánh giá ý nghĩa và liên hệ trách nhiệm bản thân sinh viên sát thực tế", "weight": 20}
        ],
        "studentReflection": (
            "Học tập tinh thần tự học, tầm nhìn chiến lược và phương pháp làm việc bài bản của Nguyễn Ái Quốc (từ khảo sát thực tiễn toàn cầu, nghiên cứu lý luận cốt lõi đến đào tạo nhân lực và xây dựng tổ chức), sinh viên Học viện Kỹ thuật Mật mã (KMA) cần chủ động làm chủ công nghệ lõi, tuyệt đối không học vẹt, rèn luyện đạo đức nghề nghiệp bảo mật thông tin và sẵn sàng dùng tri thức kỹ thuật phụng sự Tổ quốc."
        ),
        "citation": {
            "chapterSection": "Chương 1, Mục I.2 & I.3.b–c",
            "printedPage": "50-65",
            "pdfPage": page_to_pdf(50),
            "pageImages": imgs([50, 51, 52, 53, 55, 58, 61, 62, 64]),
            "keyQuote": "Hội nghị thành lập Đảng Cộng sản Việt Nam dưới sự chủ trì của lãnh tụ Nguyễn Ái Quốc có giá trị như một Đại hội Đảng.",
            "status": "verified",
        },
    },
    {
        "id": "E04",
        "title": "Nêu ý nghĩa sự thành lập Hội Việt Nam Cách mạng Thanh niên (6/1925) và vai trò của Nguyễn Ái Quốc",
        "chapter": 1,
        "chapterTitle": "Chương 1 (1930 - 1945)",
        "category": "ly-thuyet",
        "sources": [
            {
                "sourceId": "at20-2025",
                "sourceName": "Đề tự luận Cuối kỳ 2025 AT20",
                "originalLabel": "Đề 3",
            }
        ],
        "outline": {
            "introduction": [
                "Sau khi xác định con đường cách mạng vô sản, tháng 11/1924 Nguyễn Ái Quốc từ Liên Xô đến Quảng Châu (Trung Quốc) để trực tiếp chuẩn bị về tổ chức cho sự ra đời của chính đảng vô sản ở Việt Nam.",
                "Tháng 6/1925, Người sáng lập Hội Việt Nam Cách mạng Thanh niên trên cơ sở nòng cốt là nhóm Cộng sản đoàn (2/1925)."
            ],
            "body": [
                {
                    "heading": "1. Vai trò của Nguyễn Ái Quốc đối với Hội Việt Nam Cách mạng Thanh niên",
                    "points": [
                        "Sáng lập tổ chức, xây dựng chương trình, điều lệ với mục đích làm cách mạng dân tộc rồi tiến tới cách mạng thế giới; tổ chức hệ thống 5 cấp từ Trung ương bộ đến chi bộ.",
                        "Sáng lập và trực tiếp chỉ đạo báo Thanh niên (số đầu ngày 21/6/1925) — đánh dấu sự ra đời của báo chí cách mạng Việt Nam, tuyên truyền chủ nghĩa Mác – Lênin vào trong nước.",
                        "Trực tiếp mở hơn 10 lớp huấn luyện chính trị (giữa 1925 – 4/1927) tại Quảng Châu để đào tạo cán bộ cốt cán, gửi học viên đi học tại Đại học Phương Đông (Liên Xô) và Trường Quân sự Hoàng Phố (Trung Quốc).",
                        "Các bài giảng của Người được tập hợp xuất bản thành tác phẩm 'Đường cách mệnh' (1927) — cuốn sách chính trị đầu tiên của cách mạng Việt Nam."
                    ]
                },
                {
                    "heading": "2. Ý nghĩa lịch sử của sự thành lập Hội Việt Nam Cách mạng Thanh niên",
                    "points": [
                        "Tuy chưa phải là chính đảng cộng sản, nhưng chương trình hành động của Hội đã thể hiện lập trường của giai cấp công nhân, là tổ chức tiền thân trực tiếp của Đảng Cộng sản Việt Nam.",
                        "Là tổ chức trực tiếp truyền bá chủ nghĩa Mác – Lênin và đường lối cách mạng giải phóng dân tộc vào Việt Nam, thông qua báo Thanh niên, Đường cách mệnh và phong trào 'Vô sản hóa' (từ 28/9/1928).",
                        "Thúc đẩy mạnh mẽ sự chuyển biến của phong trào công nhân (số cuộc đấu tranh 1928–1929 tăng gấp 2,5 lần so với 1926–1927) từ tự phát lên tự giác, đồng thời tác động tới Tân Việt Cách mạng Đảng.",
                        "Chuẩn bị trực tiếp đội ngũ cán bộ và hệ thống tổ chức ở cả trong nước (3 kỳ bộ từ 1927) và Việt kiều ở Xiêm, tạo tiền đề dẫn tới sự ra đời ba tổ chức cộng sản năm 1929."
                    ]
                }
            ],
            "conclusion": [
                "Hội Việt Nam Cách mạng Thanh niên là cầu nối lịch sử không thể thiếu giữa lý luận Mác – Lênin với phong trào công nhân và phong trào yêu nước Việt Nam.",
                "Thành công của Hội khẳng định tư duy tổ chức sáng tạo, phù hợp trình độ thực tiễn Việt Nam của lãnh tụ Nguyễn Ái Quốc."
            ]
        },
        "keywords": [
            "Hội Việt Nam Cách mạng Thanh niên",
            "Quảng Châu",
            "Cộng sản đoàn",
            "báo Thanh niên",
            "Đường cách mệnh",
            "Vô sản hóa",
            "tổ chức tiền thân",
            "truyền bá chủ nghĩa Mác - Lênin"
        ],
        "rubricChecklist": [
            {"id": "r1", "label": "Nêu đúng bối cảnh, thời gian (6/1925), địa điểm (Quảng Châu) và nòng cốt (Cộng sản đoàn)", "weight": 20},
            {"id": "r2", "label": "Phân tích đủ 4 vai trò của Nguyễn Ái Quốc (sáng lập điều lệ, báo Thanh niên, mở lớp huấn luyện, Đường cách mệnh)", "weight": 35},
            {"id": "r3", "label": "Làm rõ ý nghĩa: tổ chức tiền thân của Đảng, trực tiếp truyền bá Mác-Lênin, thúc đẩy phong trào công nhân & Vô sản hóa", "weight": 35},
            {"id": "r4", "label": "Liên hệ thực tiễn rõ ràng, mạch lạc", "weight": 10}
        ],
        "studentReflection": (
            "Mô hình đào tạo cán bộ hạt nhân của Hội Việt Nam Cách mạng Thanh niên (huấn luyện lý thuyết gắn với thực hành 'Vô sản hóa') gợi mở bài học cho sinh viên KMA: tri thức an toàn thông tin chỉ thực sự có sức mạnh khi được kiểm chứng qua thực chiến (CTF, phòng thí nghiệm, vận hành hệ thống thật) và gắn kết cộng đồng kỹ thuật cùng phát triển."
        ),
        "citation": {
            "chapterSection": "Chương 1, Mục I.2 (Chuẩn bị về tổ chức)",
            "printedPage": "55-58",
            "pdfPage": page_to_pdf(55),
            "pageImages": imgs([55, 56, 57, 58]),
            "keyQuote": "Hội là tổ chức trực tiếp truyền bá chủ nghĩa Mác - Lênin vào Việt Nam và cũng là sự chuẩn bị quan trọng về tổ chức để tiến tới thành lập chính đảng của giai cấp công nhân ở Việt Nam.",
            "status": "verified",
        },
    },
    {
        "id": "E05",
        "title": "Phân tích sự ra đời của ba tổ chức cộng sản ở Việt Nam vào năm 1929 và yêu cầu hợp nhất thành một chính đảng duy nhất",
        "chapter": 1,
        "chapterTitle": "Chương 1 (1930 - 1945)",
        "category": "ly-thuyet",
        "sources": [
            {
                "sourceId": "at20-2025",
                "sourceName": "Đề tự luận Cuối kỳ 2025 AT20",
                "originalLabel": "Đề 4",
            },
            {
                "sourceId": "de-cuong-cu",
                "sourceName": "Đề cương tự luận (cũ)",
                "originalLabel": "Câu 4",
            },
        ],
        "outline": {
            "introduction": [
                "Đến năm 1929, phong trào công nhân và phong trào yêu nước Việt Nam phát triển mạnh mẽ theo khuynh hướng cách mạng vô sản (số cuộc đấu tranh năm 1928–1929 tăng gấp 2,5 lần so với 1926–1927).",
                "Tổ chức Hội Việt Nam Cách mạng Thanh niên không còn đủ sức và thích hợp để lãnh đạo phong trào, đòi hỏi phải thành lập ngay một chính đảng cộng sản."
            ],
            "body": [
                {
                    "heading": "1. Quá trình ra đời ba tổ chức cộng sản năm 1929",
                    "points": [
                        "Đông Dương Cộng sản Đảng (17/6/1929 tại Bắc Kỳ): Tháng 3/1929, những người lãnh đạo Kỳ bộ Bắc Kỳ (Trần Văn Cung, Ngô Gia Tự, Nguyễn Đức Cảnh, Trịnh Đình Cửu...) lập chi bộ cộng sản đầu tiên tại số 5D Hàm Long, Hà Nội. Ngày 17/6/1929, đại biểu các tổ chức cộng sản Bắc Kỳ họp tại 312 Khâm Thiên (Hà Nội) thành lập Đông Dương Cộng sản Đảng, lấy cờ đỏ búa liềm làm Đảng kỳ, ra báo Búa liềm.",
                        "An Nam Cộng sản Đảng (11/1929 tại Nam Kỳ): Trước ảnh hưởng của Đông Dương Cộng sản Đảng, những hội viên tiên tiến của Hội Việt Nam Cách mạng Thanh niên ở Nam Kỳ lập các chi bộ cộng sản, đến tháng 11/1929 thành lập An Nam Cộng sản Đảng tại Khánh Hội (Sài Gòn), ra Tạp chí Bônsơvích.",
                        "Đông Dương Cộng sản Liên đoàn (9/1929 tại Trung Kỳ): Bộ phận tiên tiến trong Tân Việt Cách mạng Đảng (chịu ảnh hưởng của Hội Việt Nam Cách mạng Thanh niên, có Trần Phú, Nguyễn Thị Minh Khai...) đã ra Tuyên đạt chính thức thành lập Đông Dương Cộng sản Liên đoàn vào tháng 9/1929."
                    ]
                },
                {
                    "heading": "2. Đánh giá hai mặt của sự kiện ra đời ba tổ chức cộng sản",
                    "points": [
                        "Mặt tích cực: Khẳng định bước phát triển nhảy vọt về chất của phong trào yêu nước Việt Nam theo khuynh hướng cách mạng vô sản; chứng tỏ điều kiện thành lập Đảng Cộng sản đã chín muồi trong thực tiễn cả 3 miền.",
                        "Mặt hạn chế (nguy cơ): Cả ba tổ chức đều tuyên bố ủng hộ Quốc tế Cộng sản và tự nhận là đảng cách mạng chân chính duy nhất, hoạt động riêng rẽ, công kích lẫn nhau, gây phân tán lực lượng và thiếu thống nhất về tổ chức trên phạm vi cả nước."
                    ]
                },
                {
                    "heading": "3. Yêu cầu lịch sử bức thiết",
                    "points": [
                        "Cách mạng Việt Nam đòi hỏi cấp bách phải khắc phục tình trạng chia rẽ, hợp nhất ba tổ chức cộng sản thành một chính đảng duy nhất để tập hợp toàn dân tộc và đảm nhiệm vai trò lãnh đạo cách mạng.",
                        "Yêu cầu này đã được Nguyễn Ái Quốc kịp thời giải quyết tại Hội nghị hợp nhất (6/1 – 7/2/1930) và hoàn tất vào ngày 24/2/1930 khi Đông Dương Cộng sản Liên đoàn gia nhập Đảng Cộng sản Việt Nam."
                    ]
                }
            ],
            "conclusion": [
                "Sự ra đời của ba tổ chức cộng sản năm 1929 là bước chuyển mình tất yếu trước ngưỡng cửa thành lập Đảng Cộng sản Việt Nam.",
                "Lưu ý chính xác địa bàn theo Giáo trình 2021: Đông Dương Cộng sản Đảng (6/1929, Bắc Kỳ), Đông Dương Cộng sản Liên đoàn (9/1929, Trung Kỳ), An Nam Cộng sản Đảng (11/1929, Nam Kỳ)."
            ]
        },
        "keywords": [
            "Đông Dương Cộng sản Đảng",
            "An Nam Cộng sản Đảng",
            "Đông Dương Cộng sản Liên đoàn",
            "5D Hàm Long",
            "312 Khâm Thiên",
            "Tân Việt Cách mạng Đảng",
            "phân tán lực lượng",
            "hợp nhất"
        ],
        "rubricChecklist": [
            {"id": "r1", "label": "Nêu đúng bối cảnh chín muồi năm 1929 khiến Hội VNCMTN không còn đủ sức lãnh đạo", "weight": 15},
            {"id": "r2", "label": "Trình bày chính xác thời gian, địa điểm, nguồn gốc của 3 tổ chức cộng sản (Bắc, Trung, Nam Kỳ)", "weight": 45},
            {"id": "r3", "label": "Phân tích đúng mặt tích cực (bước phát triển về chất) và hạn chế (chia rẽ, phân tán lực lượng)", "weight": 25},
            {"id": "r4", "label": "Nêu rõ yêu cầu tất yếu dẫn đến Hội nghị hợp nhất 2/1930", "weight": 15}
        ],
        "studentReflection": (
            "Bài học từ năm 1929 cho thấy: dù các nhóm kỹ thuật có cùng mục tiêu đúng đắn nhưng nếu phân mảnh, thiếu chuẩn giao thức chung và thiếu sự điều phối thống nhất thì sức mạnh sẽ bị triệt tiêu. Trong làm việc nhóm kỹ thuật phần mềm hay vận hành SOC (Security Operations Center) tại KMA, sự thống nhất quy trình và đặt lợi ích chung lên trên cái tôi cá nhân là yếu tố sống còn."
        ),
        "citation": {
            "chapterSection": "Chương 1, Mục I.3.a",
            "printedPage": "58-63",
            "pdfPage": page_to_pdf(58),
            "pageImages": imgs([58, 59, 60, 61, 63]),
            "keyQuote": "Sự ra đời ba tổ chức cộng sản trên cả nước diễn ra nửa cuối năm 1929 đã khẳng định bước phát triển về chất của phong trào yêu nước Việt Nam theo khuynh hướng cách mạng vô sản... không tránh khỏi phân tán về lực lượng và thiếu thống nhất về tổ chức trên cả nước.",
            "status": "verified",
        },
    },
    {
        "id": "E06",
        "title": "Vì sao trên con đường ra đi tìm đường cứu nước, Nguyễn Ái Quốc lại chọn con đường cách mạng vô sản? Bằng thực tiễn hãy chứng minh lựa chọn của Người là đúng",
        "chapter": 1,
        "chapterTitle": "Chương 1 (1930 - 1945)",
        "category": "ly-thuyet",
        "sources": [
            {
                "sourceId": "tu-luan-29",
                "sourceName": "Ngân hàng 29 câu Tự luận",
                "originalLabel": "Câu 1",
            }
        ],
        "outline": {
            "introduction": [
                "Trước tình trạng khủng hoảng bế tắc về đường lối cứu nước đầu thế kỷ XX, ngày 5/6/1911 Nguyễn Tất Thành ra đi tìm đường cứu nước mới cho dân tộc.",
                "Sau gần 10 năm khảo nghiệm thực tiễn, năm 1920 Người đã quyết định lựa chọn con đường cách mạng vô sản — một sự lựa chọn mang tính bước ngoặt lịch sử."
            ],
            "body": [
                {
                    "heading": "1. Vì sao Nguyễn Ái Quốc lựa chọn con đường cách mạng vô sản?",
                    "points": [
                        "Thứ nhất, các con đường cứu nước trước đó đều thất bại và bế tắc: Khuynh hướng phong kiến (Cần Vương thất bại 1896, khởi nghĩa Yên Thế thất bại) và khuynh hướng dân chủ tư sản (Phan Bội Châu bạo động dựa vào Nhật, Phan Châu Trinh cải lương dựa vào Pháp) đều không phù hợp thời đại và không giải quyết triệt để mâu thuẫn dân tộc.",
                        "Thứ hai, khảo nghiệm thực tế tại các nước tư bản đế quốc cho thấy cách mạng tư sản Mỹ (1776), Pháp (1789) tuy nói tự do, bình đẳng nhưng là 'cách mạng không đến nơi', bên trong vẫn áp bức công nông, bên ngoài vẫn đi cướp thuộc địa; bản Yêu sách 8 điểm gửi Hội nghị Vécxây (1919) cũng bị phớt lờ.",
                        "Thứ ba, thắng lợi của Cách mạng Tháng Mười Nga năm 1917 ('cuộc cách mạng đến nơi') và Luận cương của V.I. Lênin về vấn đề dân tộc và thuộc địa (7/1920) đã chỉ rõ con đường giải phóng triệt để dân tộc bị áp bức gắn liền với giải phóng giai cấp và nhân dân lao động."
                    ]
                },
                {
                    "heading": "2. Chứng minh bằng thực tiễn lịch sử Việt Nam lựa chọn của Người là hoàn toàn đúng đắn",
                    "points": [
                        "Năm 1930: Đảng Cộng sản Việt Nam ra đời chấm dứt khủng hoảng đường lối cứu nước, tập hợp khối đại đoàn kết toàn dân tộc dưới ngọn cờ độc lập dân tộc gắn liền với CNXH.",
                        "Năm 1945: Chỉ 15 năm sau khi thành lập Đảng, Cách mạng Tháng Tám thành công, khai sinh nước Việt Nam Dân chủ Cộng hòa (2/9/1945) — nhà nước công nông đầu tiên ở Đông Nam Á.",
                        "Giai đoạn 1945–1975: Lãnh đạo nhân dân đánh bại hai đế quốc to là thực dân Pháp (Điện Biên Phủ 1954) và đế quốc Mỹ (Đại thắng mùa Xuân 1975), hoàn thành giải phóng dân tộc, thống nhất đất nước.",
                        "Từ 1986 đến nay: Thực hiện công cuộc Đổi mới đưa đất nước thoát khỏi khủng hoảng (1996), ra khỏi nước nghèo kém phát triển (2008), giữ vững độc lập chủ quyền và không ngừng nâng cao vị thế quốc tế."
                    ]
                }
            ],
            "conclusion": [
                "Thực tiễn hơn 90 năm qua khẳng định: đối với Việt Nam, không còn con đường nào khác để có độc lập dân tộc thực sự và tự do, hạnh phúc cho nhân dân ngoài con đường cách mạng vô sản.",
                "Đó là sự lựa chọn tất yếu của lịch sử mà Nguyễn Ái Quốc đã xác lập cho dân tộc."
            ]
        },
        "keywords": [
            "khủng hoảng đường lối",
            "Cách mạng Tháng Mười Nga",
            "Luận cương của Lênin",
            "cách mạng không đến nơi",
            "cách mạng vô sản",
            "Cách mạng Tháng Tám 1945",
            "Điện Biên Phủ 1954",
            "Đại thắng mùa Xuân 1975",
            "Đổi mới 1986"
        ],
        "rubricChecklist": [
            {"id": "r1", "label": "Phân tích sự thất bại của khuynh hướng phong kiến và dân chủ tư sản đầu TK XX", "weight": 20},
            {"id": "r2", "label": "Làm rõ lý do bác bỏ mô hình cách mạng tư sản và tiếp thu Cách mạng Tháng Mười Nga + Luận cương Lênin (7/1920)", "weight": 30},
            {"id": "r3", "label": "Chứng minh qua 4 mốc thực tiễn lớn (1930, CMT8/1945, kháng chiến 1945-1975, Đổi mới 1986-nay)", "weight": 40},
            {"id": "r4", "label": "Kết luận khái quát tính đúng đắn lịch sử", "weight": 10}
        ],
        "studentReflection": (
            "Quá trình tìm đường cứu nước của Nguyễn Ái Quốc là bài học về phương pháp tiếp cận chân lý: không tin vào hào nhoáng bề ngoài, luôn kiểm chứng lý thuyết qua thực tiễn và chọn giải pháp triệt để từ gốc rễ vấn đề. Sinh viên KMA khi lựa chọn công nghệ hay phương án bảo mật hệ thống cũng cần dựa trên bằng chứng thực nghiệm và tính bền vững lâu dài thay vì chạy theo trào lưu nhất thời."
        ),
        "citation": {
            "chapterSection": "Chương 1, Mục I.1.b, I.2 & I.4",
            "printedPage": "44-52, 69-70",
            "pdfPage": page_to_pdf(50),
            "pageImages": imgs([44, 50, 51, 70]),
            "keyQuote": "Đối với nước ta, không còn con đường nào khác để có độc lập dân tộc thực sự và tự do, hạnh phúc cho nhân dân. Cần nhấn mạnh rằng đây là sự lựa chọn của chính lịch sử, sự lựa chọn đã dứt khoát từ năm 1930 với sự ra đời của Đảng ta.",
            "status": "verified",
        },
    },
    {
        "id": "E07",
        "title": "Vì sao Đảng Cộng sản Việt Nam ra đời (2/1930) là bước ngoặt vĩ đại trong lịch sử cách mạng Việt Nam? Vai trò của Đảng trong sự nghiệp xây dựng và bảo vệ Tổ quốc",
        "chapter": 1,
        "chapterTitle": "Chương 1 (1930 - 1945)",
        "category": "ly-thuyet",
        "sources": [
            {
                "sourceId": "tu-luan-29",
                "sourceName": "Ngân hàng 29 câu Tự luận",
                "originalLabel": "Câu 3",
            }
        ],
        "outline": {
            "introduction": [
                "Đầu năm 1930, Hội nghị hợp nhất các tổ chức cộng sản tại Hương Cảng (6/1 – 7/2/1930) dưới sự chủ trì của Nguyễn Ái Quốc đã thành lập Đảng Cộng sản Việt Nam.",
                "Sự kiện này được khẳng định là bước ngoặt vô cùng trọng đại trong lịch sử dân tộc Việt Nam thế kỷ XX."
            ],
            "body": [
                {
                    "heading": "1. Vì sao sự ra đời của Đảng (2/1930) là bước ngoặt vĩ đại?",
                    "points": [
                        "Chấm dứt thời kỳ khủng hoảng, bế tắc về đường lối cứu nước và giai cấp lãnh đạo kéo dài từ cuối thế kỷ XIX đến đầu năm 1930.",
                        "Khẳng định quyền lãnh đạo duy nhất của giai cấp công nhân thông qua đội tiên phong là Đảng Cộng sản Việt Nam (kết hợp chủ nghĩa Mác – Lênin với phong trào công nhân và phong trào yêu nước).",
                        "Thông qua Cương lĩnh chính trị đầu tiên phản ánh đúng quy luật khách quan, đáp ứng nhu cầu cấp bách của xã hội Việt Nam và khẳng định con đường duy nhất đúng là cách mạng vô sản.",
                        "Xây dựng được khối liên minh công – nông vững chắc làm nòng cốt cho đại đoàn kết dân tộc và xác định phương pháp bạo lực cách mạng của quần chúng.",
                        "Đưa cách mạng Việt Nam trở thành một bộ phận khăng khít của cách mạng vô sản thế giới, tranh thủ được sự ủng hộ quốc tế to lớn."
                    ]
                },
                {
                    "heading": "2. Vai trò của Đảng trong sự nghiệp xây dựng và bảo vệ Tổ quốc",
                    "points": [
                        "Trong đấu tranh giải phóng dân tộc (1930–1945): Lãnh đạo nhân dân đi qua 3 cao trào cách mạng tiến tới Cách mạng Tháng Tám 1945, giành độc lập và trở thành Đảng cầm quyền.",
                        "Trong hai cuộc kháng chiến bảo vệ Tổ quốc (1945–1975): Hoạch định đường lối kháng chiến toàn dân, toàn diện, lâu dài, tự lực cánh sinh (chống Pháp) và tiến hành đồng thời hai chiến lược cách mạng (chống Mỹ), thu non sông về một mối.",
                        "Trong xây dựng CNXH và Đổi mới (1975–nay): Khởi xướng đường lối Đổi mới (ĐH VI, 1986), lãnh đạo đất nước vượt khủng hoảng, đẩy mạnh CNH, HĐH, hội nhập quốc tế sâu rộng và kiên quyết bảo vệ độc lập, chủ quyền, toàn vẹn lãnh thổ; sự lãnh đạo đúng đắn của Đảng là nhân tố hàng đầu quyết định mọi thắng lợi của cách mạng Việt Nam."
                    ]
                }
            ],
            "conclusion": [
                "Từ 1930 đến nay, thực tiễn lịch sử chứng minh sự lãnh đạo của Đảng là nhân tố hàng đầu quyết định mọi thắng lợi của cách mạng Việt Nam.",
                "Trong giai đoạn mới, Đảng không ngừng tự đổi mới, chỉnh đốn để xứng đáng với sứ mệnh lịch sử trước dân tộc."
            ]
        },
        "keywords": [
            "bước ngoặt vĩ đại",
            "chấm dứt khủng hoảng đường lối",
            "Cương lĩnh chính trị đầu tiên",
            "chủ nghĩa Mác - Lênin",
            "phong trào công nhân",
            "phong trào yêu nước",
            "bộ phận khăng khít",
            "nhân tố hàng đầu quyết định"
        ],
        "rubricChecklist": [
            {"id": "r1", "label": "Nêu quy luật ra đời của Đảng (Mác-Lênin + công nhân + yêu nước) và việc chấm dứt khủng hoảng đường lối", "weight": 25},
            {"id": "r2", "label": "Phân tích 4 khía cạnh bước ngoặt: Cương lĩnh đúng đắn, giai cấp lãnh đạo, phương pháp CM, gắn với CMTG", "weight": 35},
            {"id": "r3", "label": "Làm rõ vai trò lãnh đạo của Đảng qua 3 thời kỳ: 1930-1945, 1945-1975, và Đổi mới 1986-nay", "weight": 30},
            {"id": "r4", "label": "Khẳng định kết luận và trích dẫn chuẩn Giáo trình 2021", "weight": 10}
        ],
        "studentReflection": (
            "Sự ra đời của Đảng chứng minh chân lý: muốn chuyển hóa sức mạnh rời rạc thành thắng lợi chiến lược phải có một tổ chức tiên phong nắm vững lý luận khoa học. Với sinh viên KMA, việc giữ vững bản lĩnh chính trị, tin tưởng vào đường lối đúng đắn của Đảng và cảnh giác trước các luận điệu xuyên tạc lịch sử trên không gian mạng là trách nhiệm trực tiếp góp phần bảo vệ Tổ quốc trong thời bình."
        ),
        "citation": {
            "chapterSection": "Chương 1, Mục I.4 & Kết luận",
            "printedPage": "68-71, 411-434",
            "pdfPage": page_to_pdf(68),
            "pageImages": imgs([68, 69, 70, 71, 434]),
            "keyQuote": "Đảng Cộng sản Việt Nam ra đời đã chấm dứt sự khủng hoảng về đường lối cứu nước, đưa cách mạng Việt Nam sang một bước ngoặt lịch sử vĩ đại: cách mạng Việt Nam trở thành một bộ phận khăng khít của cách mạng vô sản thế giới.",
            "status": "verified",
        },
    },
    {
        "id": "E08",
        "title": "Phân tích nội dung cơ bản của Cương lĩnh chính trị đầu tiên của Đảng (2/1930). Nhiệm vụ cách mạng nêu trong Cương lĩnh đã được vận dụng như thế nào trong giai đoạn 1930–1945?",
        "chapter": 1,
        "chapterTitle": "Chương 1 (1930 - 1945)",
        "category": "ly-thuyet",
        "sources": [
            {
                "sourceId": "tu-luan-29",
                "sourceName": "Ngân hàng 29 câu Tự luận",
                "originalLabel": "Câu 4",
            }
        ],
        "outline": {
            "introduction": [
                "Tại Hội nghị thành lập Đảng (2/1930), hai văn kiện do Nguyễn Ái Quốc soạn thảo là Chánh cương vắn tắt và Sách lược vắn tắt hợp thành Cương lĩnh chính trị đầu tiên của Đảng Cộng sản Việt Nam.",
                "Cương lĩnh đã xác lập hệ thống quan điểm chiến lược và sách lược đúng đắn, định hướng cho toàn bộ tiến trình đấu tranh giai đoạn 1930–1945."
            ],
            "body": [
                {
                    "heading": "1. Nội dung cơ bản của Cương lĩnh chính trị đầu tiên (2/1930)",
                    "points": [
                        "Mục tiêu chiến lược: 'Chủ trương làm tư sản dân quyền cách mạng và thổ địa cách mạng để đi tới xã hội cộng sản'.",
                        "Nhiệm vụ chủ yếu trước mắt: Đánh đổ đế quốc chủ nghĩa Pháp và bọn phong kiến, làm cho nước Nam được hoàn toàn độc lập (đặt chống đế quốc, giải phóng dân tộc lên hàng đầu). Về kinh tế: thủ tiêu quốc trái, thu sản nghiệp lớn của đế quốc Pháp, chia ruộng đất của đế quốc cho dân cày nghèo, bỏ sưu thuế, thi hành luật ngày làm 8 giờ. Về xã hội: tự do tổ chức, nam nữ bình quyền, phổ thông giáo dục theo công nông hóa.",
                        "Lực lượng cách mạng: Công nhân, nông dân là lực lượng cơ bản (công nhân lãnh đạo); liên lạc với tiểu tư sản, trí thức, trung nông; lợi dụng hoặc trung lập phú nông, trung tiểu địa chủ và tư sản An Nam chưa rõ mặt phản cách mạng.",
                        "Phương pháp cách mạng: Con đường bạo lực cách mạng của quần chúng, không thỏa hiệp.",
                        "Đoàn kết quốc tế và vai trò lãnh đạo của Đảng: Cách mạng Việt Nam là bộ phận của cách mạng vô sản thế giới; Đảng Cộng sản là đội tiên phong của giai cấp vô sản, làm cho giai cấp mình lãnh đạo được dân chúng."
                    ]
                },
                {
                    "heading": "2. Vận dụng nhiệm vụ cách mạng trong giai đoạn 1930–1945",
                    "points": [
                        "Giai đoạn 1930–1935: Cao trào 1930–1931 và Xô viết Nghệ Tĩnh bước đầu thực hiện kết hợp chống đế quốc và chống phong kiến. Dù Luận cương 10/1930 và Đại hội I (3/1935) có lúc nhấn mạnh một chiều đấu tranh giai cấp, song tinh thần giải phóng dân tộc vẫn thôi thúc qua Chỉ thị lập Hội Phản đế đồng minh (18/11/1930).",
                        "Giai đoạn 1936–1939: Chuyển hướng chỉ đạo sách lược linh hoạt trước nguy cơ phát xít, tập trung chống bọn phản động thuộc địa và tay sai, đòi tự do, dân chủ, cơm áo, hòa bình qua Mặt trận Dân chủ Đông Dương.",
                        "Giai đoạn 1939–1945 (Hoàn chỉnh sự trở về với tư tưởng Cương lĩnh 2/1930): Hội nghị TW 6 (11/1939), TW 7 (11/1940) và đặc biệt Hội nghị TW 8 (5/1941) do Nguyễn Ái Quốc chủ trì khẳng định đặt nhiệm vụ giải phóng dân tộc lên hàng đầu, tạm gác khẩu hiệu cách mạng ruộng đất, thành lập Mặt trận Việt Minh đại đoàn kết toàn dân tộc → dẫn tới thắng lợi trọn vẹn của Tổng khởi nghĩa Tháng Tám 1945."
                    ]
                }
            ],
            "conclusion": [
                "Cương lĩnh chính trị đầu tiên thể hiện bản lĩnh độc lập, tự chủ, sáng tạo của Nguyễn Ái Quốc.",
                "Thực tiễn 1930–1945 chứng minh: hễ nắm vững và vận dụng đúng tư tưởng đặt giải phóng dân tộc lên hàng đầu và đại đoàn kết toàn dân tộc trong Cương lĩnh 2/1930 thì cách mạng thắng lợi."
            ]
        },
        "keywords": [
            "Chánh cương vắn tắt",
            "Sách lược vắn tắt",
            "tư sản dân quyền",
            "thổ địa cách mạng",
            "chống đế quốc hàng đầu",
            "đại đoàn kết toàn dân",
            "Hội nghị Trung ương 8",
            "Mặt trận Việt Minh"
        ],
        "rubricChecklist": [
            {"id": "r1", "label": "Nêu đủ 6 nội dung cơ bản của Cương lĩnh 2/1930 (chiến lược, nhiệm vụ chính trị-KT-XH, lực lượng, phương pháp, quốc tế, lãnh đạo)", "weight": 45},
            {"id": "r2", "label": "Phân tích sự vận dụng giai đoạn 1930-1935 (cao trào 30-31, bước lùi tả khuynh và phục hồi)", "weight": 15},
            {"id": "r3", "label": "Phân tích sự vận dụng giai đoạn 1936-1939 (chống phản động thuộc địa, đòi dân sinh dân chủ)", "weight": 15},
            {"id": "r4", "label": "Phân tích bước hoàn chỉnh 1939-1945 (Hội nghị TW 6, 7, 8 đặt GPDT lên hàng đầu, lập Việt Minh -> CMT8/1945)", "weight": 25}
        ],
        "studentReflection": (
            "Sự vận dụng Cương lĩnh qua 15 năm (1930–1945) cho thấy nguyên tắc quản trị chiến lược xuất sắc: giữ vững mục tiêu cốt lõi nhưng linh hoạt điều chỉnh chiến thuật (tạm gác nhiệm vụ thứ yếu để dồn lực cho nhiệm vụ sinh tử số 1). Sinh viên KMA khi triển khai các dự án công nghệ hoặc ứng phó sự cố bảo mật cũng cần biết xác định lỗ hổng/mối nguy nghiêm trọng nhất (Critical Priority) để xử lý dứt điểm trước."
        ),
        "citation": {
            "chapterSection": "Chương 1, Mục I.3.c & Mục II.1–3",
            "printedPage": "64-68, 94-96, 123",
            "pdfPage": page_to_pdf(64),
            "pageImages": imgs([64, 65, 66, 67, 68, 95, 96, 123]),
            "keyQuote": "Trong lúc này quyền lợi của bộ phận, của giai cấp phải đặt dưới sự sinh tử, tồn vong của quốc gia, của dân tộc.",
            "status": "verified",
        },
    },
    {
        "id": "E09",
        "title": "Vì sao cao trào chống Pháp 1930–1931 lại nổ ra mạnh mẽ và hình thành Xô viết ở Nghệ - Tĩnh?",
        "chapter": 1,
        "chapterTitle": "Chương 1 (1930 - 1945)",
        "category": "ly-thuyet",
        "sources": [
            {
                "sourceId": "tu-luan-29",
                "sourceName": "Ngân hàng 29 câu Tự luận",
                "originalLabel": "Câu 5",
            }
        ],
        "outline": {
            "introduction": [
                "Ngay sau khi Đảng ra đời (2/1930), phong trào đấu tranh cách mạng bùng lên mạnh mẽ trong cả nước, đặc biệt phát triển lên đỉnh cao tại hai tỉnh Nghệ An và Hà Tĩnh với sự ra đời của chính quyền Xô viết Nghệ - Tĩnh (9/1930)."
            ],
            "body": [
                {
                    "heading": "1. Nguyên nhân khách quan (Kinh tế - Xã hội & Ách áp bức)",
                    "points": [
                        "Tác động của khủng hoảng kinh tế thế giới (1929–1933) và chính sách tăng cường bóc lột, sưu thuế, khủng bố trắng của thực dân Pháp sau khởi nghĩa Yên Bái (2/1930) đẩy đời sống nhân dân vào cảnh cùng cực.",
                        "Nghệ An, Hà Tĩnh là vùng đất nghèo, khí hậu khắc nghiệt, người dân chịu áp bức bóc lột nặng nề nên mâu thuẫn xã hội tích tụ vô cùng gay gắt.",
                        "Về danh nghĩa hành chính thuộc Trung Kỳ (có bộ máy cai trị triều đình nhà Nguyễn kết hợp Pháp), lực lượng trấn áp trực tiếp của Pháp ở nông thôn mỏng hơn một số vùng đồng bằng Nam/Bắc Kỳ nên bộ máy chính quyền tay sai cấp cơ sở dễ bị làm tê liệt khi quần chúng nổi dậy."
                    ]
                },
                {
                    "heading": "2. Nguyên nhân chủ quan (Truyền thống & Lực lượng cách mạng)",
                    "points": [
                        "Truyền thống yêu nước, đấu tranh bất khuất, quật khởi của nhân dân xứ Nghệ (từng là cái nôi của phong trào Cần Vương, khởi nghĩa Phan Đình Phùng...).",
                        "Phong trào công nhân khu công nghiệp Vinh - Bến Thủy phát triển mạnh (Tổng bãi công 8/1930) kết hợp chặt chẽ với nông dân Nghệ - Tĩnh tạo thành khối liên minh công - nông vững chắc.",
                        "Phong trào 'Vô sản hóa' và hệ thống tổ chức cơ sở Đảng, Nông hội đỏ ở Nghệ - Tĩnh được xây dựng sớm, đông đảo và bám rễ sâu trong quần chúng."
                    ]
                }
            ],
            "conclusion": [
                "Xô viết Nghệ - Tĩnh là đỉnh cao của cao trào cách mạng 1930–1931, chứng minh trong thực tế quyền và năng lực lãnh đạo của giai cấp công nhân, khẳng định sức mạnh của liên minh công - nông.",
                "Dù bị đàn áp khốc liệt, Xô viết Nghệ - Tĩnh là cuộc tổng diễn tập đầu tiên chuẩn bị cho Cách mạng Tháng Tám 1945."
            ]
        },
        "keywords": [
            "Xô viết Nghệ - Tĩnh",
            "Vinh - Bến Thủy",
            "khủng hoảng kinh tế 1929 - 1933",
            "khủng bố trắng",
            "liên minh công - nông",
            "Nông hội đỏ",
            "chính quyền tự quản"
        ],
        "rubricChecklist": [
            {"id": "r1", "label": "Phân tích nguyên nhân kinh tế - xã hội (khủng hoảng 1929-1933, sưu thuế, đời sống cơ cực)", "weight": 25},
            {"id": "r2", "label": "Chỉ rõ đặc điểm địa bàn Trung Kỳ (bộ máy tay sai dễ tan rã ở cơ sở)", "weight": 20},
            {"id": "r3", "label": "Nêu truyền thống yêu nước quật khởi và sự kết hợp công nhân Vinh - Bến Thủy với nông dân Nghệ - Tĩnh", "weight": 30},
            {"id": "r4", "label": "Làm rõ vai trò tổ chức cơ sở Đảng, Nông hội đỏ và ý nghĩa lịch sử của Xô viết Nghệ - Tĩnh", "weight": 25}
        ],
        "studentReflection": (
            "Cao trào Xô viết Nghệ - Tĩnh cho thấy sức mạnh cộng hưởng khi lý tưởng đúng đắn gặp được sự đồng lòng của cơ sở quần chúng. Với sinh viên KMA, tinh thần kiên cường vượt khó của người dân xứ Nghệ là động lực để bám trụ nghiên cứu những bài toán an ninh mạng khó, không nản lòng trước thất bại ban đầu."
        ),
        "citation": {
            "chapterSection": "Chương 1, Mục II.1.a",
            "printedPage": "71-75",
            "pdfPage": page_to_pdf(71),
            "pageImages": imgs([71, 72, 73, 74, 75]),
            "keyQuote": "Chính quyền Xôviết ra đời và là đỉnh cao của phong trào cách mạng... khẳng định trong thực tế quyền lãnh đạo và năng lực lãnh đạo cách mạng của giai cấp vô sản mà đại biểu là Đảng ta.",
            "status": "verified",
        },
    },
    {
        "id": "E10",
        "title": "Vì sao chỉ trong 8 tháng từ 2/1930 đến 10/1930, Đảng lại ban hành thêm bản Luận cương chính trị mới?",
        "chapter": 1,
        "chapterTitle": "Chương 1 (1930 - 1945)",
        "category": "ly-thuyet",
        "sources": [
            {
                "sourceId": "tu-luan-29",
                "sourceName": "Ngân hàng 29 câu Tự luận",
                "originalLabel": "Câu 6",
            }
        ],
        "outline": {
            "introduction": [
                "Tháng 2/1930, Hội nghị thành lập Đảng thông qua Cương lĩnh chính trị đầu tiên. Tuy nhiên đến tháng 10/1930, Hội nghị lần thứ nhất Ban Chấp hành Trung ương lại thông qua Luận cương chính trị của Đảng Cộng sản Đông Dương."
            ],
            "body": [
                {
                    "heading": "1. Yêu cầu thực tiễn từ cao trào cách mạng 1930–1931 và tính chất 'vắn tắt' của văn kiện 2/1930",
                    "points": [
                        "Các văn kiện tháng 2/1930 mới ở mức 'vắn tắt' (Chánh cương vắn tắt, Sách lược vắn tắt) để kịp thời thống nhất 3 tổ chức cộng sản; khi cao trào cách mạng 1930–1931 bùng nổ dữ dội, Đảng cần một văn kiện cương lĩnh đầy đủ, chi tiết hơn về mặt lý luận và phương pháp võ trang bạo động.",
                        "Ngày 24/2/1930 Đông Dương Cộng sản Liên đoàn mới chính thức gia nhập, cần một Hội nghị Ban Chấp hành Trung ương chính thức (thay cho Trung ương lâm thời) để bầu Tổng Bí thư chính thức (Trần Phú)."
                    ]
                },
                {
                    "heading": "2. Chỉ đạo của Quốc tế Cộng sản về phạm vi Đông Dương và ảnh hưởng khuynh hướng tả",
                    "points": [
                        "Theo chỉ thị của Quốc tế Cộng sản (yêu cầu hợp nhất lực lượng cách mạng trên phạm vi toàn Đông Dương gồm Việt Nam, Lào, Campuchia để chống kẻ thù chung là thực dân Pháp), Hội nghị tháng 10/1930 quyết định đổi tên Đảng Cộng sản Việt Nam thành Đảng Cộng sản Đông Dương.",
                        "Đồng chí Trần Phú sau khi học tại Đại học Phương Đông (Liên Xô) về nước đã tiếp thu trực tiếp đường lối của Đại hội VI Quốc tế Cộng sản (1928) vốn đang mang khuynh hướng 'tả khuynh' nhấn mạnh đấu tranh giai cấp, chưa đánh giá đúng vai trò các tầng lớp trung gian và đặt nặng nhiệm vụ thổ địa ngang hàng/cao hơn giải phóng dân tộc — dẫn tới sự khác biệt so với Cương lĩnh tháng 2/1930."
                    ]
                }
            ],
            "conclusion": [
                "Luận cương tháng 10/1930 ra đời nhằm hoàn thiện hệ thống văn kiện chính thức và đáp ứng chỉ đạo thống nhất toàn Đông Dương của Quốc tế Cộng sản.",
                "Tuy nhiên, do chịu ảnh hưởng tả khuynh của Quốc tế Cộng sản thời điểm đó, Luận cương đã không khắc phục được hạn chế trong việc đặt nhiệm vụ giải phóng dân tộc và mở rộng khối đại đoàn kết dân tộc như Cương lĩnh tháng 2/1930."
            ]
        },
        "keywords": [
            "Luận cương chính trị 10/1930",
            "Trần Phú",
            "Quốc tế Cộng sản",
            "Đảng Cộng sản Đông Dương",
            "vắn tắt",
            "tả khuynh",
            "đấu tranh giai cấp"
        ],
        "rubricChecklist": [
            {"id": "r1", "label": "Giải thích nhu cầu hoàn thiện từ văn kiện 'vắn tắt' (2/1930) thành Luận cương chính thức khi cao trào 1930-1931 dâng cao", "weight": 25},
            {"id": "r2", "label": "Nêu đúng chỉ đạo của Quốc tế Cộng sản về phạm vi toàn Đông Dương (đổi tên thành Đảng Cộng sản Đông Dương)", "weight": 30},
            {"id": "r3", "label": "Phân tích yếu tố nhân sự (Trần Phú được bầu Tổng Bí thư) và ảnh hưởng khuynh hướng tả từ Quốc tế Cộng sản", "weight": 30},
            {"id": "r4", "label": "Đánh giá khách quan hai mặt (thống nhất chiến lược nhưng bộc lộ hạn chế tả khuynh)", "weight": 15}
        ],
        "studentReflection": (
            "Việc ra đời Luận cương 10/1930 là bài học sâu sắc về tính độc lập, tự chủ trong tư duy lý luận: áp dụng rập khuôn khuôn mẫu bên ngoài (tư tưởng tả khuynh của Quốc tế Cộng sản lúc bấy giờ) mà tách rời đặc thù thực tiễn trong nước sẽ dẫn đến sai lầm. Trong kỹ thuật an toàn thông tin tại KMA, việc áp dụng các chuẩn quốc tế (ISO, NIST) cũng phải được nội địa hóa phù hợp với hạ tầng và bài toán thực tế của Việt Nam."
        ),
        "citation": {
            "chapterSection": "Chương 1, Mục II.1.b",
            "printedPage": "75-78",
            "pdfPage": page_to_pdf(75),
            "pageImages": imgs([75, 76, 77, 78]),
            "keyQuote": "Nguyên nhân của những hạn chế đó là do nhận thức chưa đầy đủ về thực tiễn cách mạng thuộc địa và chịu ảnh hưởng của tư tưởng tả khuynh, nhấn mạnh một chiều đấu tranh giai cấp đang tồn tại trong Quốc tế Cộng sản.",
            "status": "verified",
        },
    },
    {
        "id": "E11",
        "title": "So sánh Cương lĩnh chính trị đầu tiên (2/1930) và Luận cương chính trị (10/1930). Phân tích hạn chế của Luận cương và quá trình khắc phục",
        "chapter": 1,
        "chapterTitle": "Chương 1 (1930 - 1945)",
        "category": "so-sanh",
        "sources": [
            {
                "sourceId": "tu-luan-29",
                "sourceName": "Ngân hàng 29 câu Tự luận",
                "originalLabel": "Câu 7",
            },
            {
                "sourceId": "de-cuong-cu",
                "sourceName": "Đề cương tự luận (cũ)",
                "originalLabel": "Câu 5",
            },
        ],
        "outline": {
            "introduction": [
                "Cương lĩnh chính trị đầu tiên (2/1930, Nguyễn Ái Quốc soạn thảo) và Luận cương chính trị (10/1930, Trần Phú soạn thảo) là hai văn kiện cương lĩnh đầu tiên của Đảng trong năm 1930.",
                "Hai văn kiện thống nhất về những vấn đề chiến lược cốt lõi nhưng có điểm khác biệt quan trọng về xác định mâu thuẫn, nhiệm vụ hàng đầu và tập hợp lực lượng."
            ],
            "body": [
                {
                    "heading": "1. Điểm giống nhau cơ bản",
                    "points": [
                        "Phương hướng chiến lược: Đều xác định tiến hành cách mạng tư sản dân quyền (mang tính chất chống đế quốc và chống phong kiến) rồi tiến thẳng lên chủ nghĩa xã hội, bỏ qua giai đoạn phát triển tư bản chủ nghĩa.",
                        "Nhiệm vụ cơ bản: Đều hướng tới đánh đổ đế quốc Pháp và giai cấp địa chủ phong kiến.",
                        "Vai trò lãnh đạo: Đều khẳng định Đảng Cộng sản — đội tiên phong của giai cấp vô sản — giữ vai trò lãnh đạo duy nhất.",
                        "Phương pháp cách mạng: Đều khẳng định phải dùng bạo lực cách mạng của quần chúng (không thỏa hiệp).",
                        "Quan hệ quốc tế: Đều coi cách mạng Việt Nam/Đông Dương là một bộ phận khăng khít của cách mạng vô sản thế giới."
                    ]
                },
                {
                    "heading": "2. Điểm khác nhau và hạn chế của Luận cương tháng 10/1930",
                    "points": [
                        "Phạm vi: Cương lĩnh áp dụng cho Việt Nam (ĐCSVN); Luận cương mở rộng ra toàn Đông Dương (ĐCS Đông Dương).",
                        "Xác định mâu thuẫn chủ yếu & Nhiệm vụ hàng đầu: Cương lĩnh xác định mâu thuẫn dân tộc là chủ yếu, đặt giải phóng dân tộc lên hàng đầu. Ngược lại, Luận cương không nêu rõ mâu thuẫn chủ yếu của xã hội thuộc địa, nặng về đấu tranh giai cấp và cách mạng ruộng đất ('vấn đề thổ địa là cái cốt').",
                        "Lực lượng cách mạng: Cương lĩnh xây dựng mặt trận đại đoàn kết rộng rãi (công nhân, nông dân là gốc; lôi kéo tiểu tư sản, trí thức, trung nông; lợi dụng hoặc trung lập phú nông, trung tiểu địa chủ, tư sản dân tộc). Ngược lại, Luận cương thu hẹp lực lượng chỉ gồm vô sản và nông dân, phủ nhận khả năng yêu nước của tiểu tư sản, tư sản dân tộc và một bộ phận địa chủ vừa/nhỏ."
                    ]
                },
                {
                    "heading": "3. Quá trình khắc phục hạn chế của Đảng",
                    "points": [
                        "Bước đầu qua Chỉ thị thành lập Hội Phản đế đồng minh (18/11/1930) và chuyển hướng dân chủ (1936–1939).",
                        "Khắc phục triệt để tại Hội nghị TW 6 (11/1939), TW 7 (11/1940) và hoàn chỉnh tại Hội nghị TW 8 (5/1941): đưa nhiệm vụ giải phóng dân tộc lên hàng đầu, thành lập Mặt trận Việt Minh đại đoàn kết toàn dân tộc."
                    ]
                }
            ],
            "conclusion": [
                "Cương lĩnh 2/1930 sáng tạo và sát thực tiễn Việt Nam hơn; Luận cương 10/1930 mắc hạn chế tả khuynh do chịu ảnh hưởng Quốc tế Cộng sản.",
                "Việc Đảng kịp thời tự điều chỉnh trong giai đoạn 1939–1941 đã khẳng định bản lĩnh trưởng thành và đưa Cách mạng Tháng Tám đến thắng lợi."
            ]
        },
        "keywords": [
            "giống nhau",
            "khác nhau",
            "tư sản dân quyền",
            "vấn đề thổ địa là cái cốt",
            "giải phóng dân tộc hàng đầu",
            "lợi dụng trung lập",
            "hạn chế tả khuynh",
            "Hội nghị Trung ương 8"
        ],
        "rubricChecklist": [
            {"id": "r1", "label": "Nêu đủ 5 điểm giống nhau (chiến lược, 2 nhiệm vụ, Đảng lãnh đạo, bạo lực CM, đoàn kết quốc tế)", "weight": 25},
            {"id": "r2", "label": "Đối chiếu chính xác điểm khác nhau về Nhiệm vụ hàng đầu và Lực lượng cách mạng", "weight": 35},
            {"id": "r3", "label": "Chỉ rõ 2 hạn chế cốt lõi của Luận cương 10/1930 và nguyên nhân tả khuynh", "weight": 25},
            {"id": "r4", "label": "Nêu được quá trình khắc phục từ 1936-1939 đến Hội nghị TW 6, 7, 8 (1939-1941)", "weight": 15}
        ],
        "studentReflection": (
            "So sánh hai văn kiện năm 1930 giúp nhận ra sự khác biệt giữa tư duy sáng tạo bám sát thực tế (Nguyễn Ái Quốc) với tư duy giáo điều máy móc. Trong học tập và thiết kế hệ thống tại KMA, người kỹ sư cần liên tục đối chiếu lý thuyết với bài toán thực tế, biết nhận diện sai sót và tự sửa lỗi (self-correction) như cách Đảng đã điều chỉnh từ Hội nghị TW 6 đến TW 8."
        ),
        "citation": {
            "chapterSection": "Chương 1, Mục I.3.c & II.1.b",
            "printedPage": "64-68, 75-78",
            "pdfPage": page_to_pdf(77),
            "pageImages": imgs([64, 66, 75, 76, 77, 78]),
            "keyQuote": "Luận cương đã không nêu rõ mâu thuẫn chủ yếu của xã hội Việt Nam thuộc địa, không nhấn mạnh nhiệm vụ giải phóng dân tộc, mà nặng về đấu tranh giai cấp và cách mạng ruộng đất; không đề ra được một chiến lược liên minh dân tộc và giai cấp rộng rãi.",
            "status": "verified",
        },
    },
    {
        "id": "E12",
        "title": "Phân tích nội dung khai thác thuộc địa lần thứ hai của thực dân Pháp ở Đông Dương (1919–1929) và tác động đến sự phân hóa giai cấp",
        "chapter": 1,
        "chapterTitle": "Chương 1 (1930 - 1945)",
        "category": "ly-thuyet",
        "sources": [
            {
                "sourceId": "tu-luan-29",
                "sourceName": "Ngân hàng 29 câu Tự luận",
                "originalLabel": "Câu 18",
            }
        ],
        "outline": {
            "introduction": [
                "Sau Chiến tranh thế giới thứ nhất (1914–1918), thực dân Pháp tiến hành cuộc khai thác thuộc địa lần thứ hai ở Đông Dương (1919–1929) với quy mô và tốc độ lớn gấp nhiều lần lần thứ nhất nhằm bù đắp thiệt hại chiến tranh tại chính quốc."
            ],
            "body": [
                {
                    "heading": "1. Nội dung chủ yếu của cuộc khai thác thuộc địa lần thứ hai (1919–1929)",
                    "points": [
                        "Đầu tư ồ ạt vào nông nghiệp (lập đồn điền cao su rộng lớn) và khai thác mỏ (than đá ở Quảng Ninh, thiếc, kẽm...).",
                        "Phát triển một số cơ sở công nghiệp chế biến phục vụ tiêu dùng và xuất khẩu (dệt, xi măng, rượu, điện nước) nhưng hạn chế công nghiệp nặng để giữ sự lệ thuộc vào Pháp.",
                        "Mở rộng thương nghiệp, độc quyền xuất nhập khẩu, tăng cường hệ thống giao thông vận tải phục vụ vơ vét tài nguyên.",
                        "Tài chính – ngân hàng: Ngân hàng Đông Dương nắm quyền chi phối toàn bộ nền kinh tế; tăng cường đánh thuế khóa nặng nề."
                    ]
                },
                {
                    "heading": "2. Ảnh hưởng sâu sắc đến sự phân hóa giai cấp (1919–1929)",
                    "points": [
                        "Giai cấp công nhân phát triển nhanh về số lượng (từ 10 vạn năm 1913 lên hơn 22 vạn người cuối năm 1929, chiếm trên 1,2% dân số), tập trung ở hầm mỏ, đồn điền, nhà máy và ngày càng giác ngộ giai cấp.",
                        "Giai cấp nông dân (hơn 90% dân số) bị bần cùng hóa dữ dội do cướp đoạt ruộng đất lập đồn điền và sưu cao thuế nặng, sẵn sàng đi theo cách mạng.",
                        "Giai cấp địa chủ tiếp tục phân hóa: đại địa chủ câu kết với Pháp; trung, tiểu địa chủ bị chèn ép ít nhiều có tinh thần dân tộc.",
                        "Giai cấp tư sản phân hóa thành tư sản mại bản (quyền lợi gắn liền tư bản Pháp) và tư sản dân tộc (yếu ớt, bị chèn ép, có tinh thần dân tộc nhưng không thể lãnh đạo cách mạng).",
                        "Tầng lớp tiểu tư sản (trí thức, sinh viên, tiểu thương, viên chức) tăng nhanh ở đô thị, nhạy cảm với thời cuộc nhưng địa vị kinh tế bấp bênh."
                    ]
                }
            ],
            "conclusion": [
                "Cuộc khai thác thuộc địa lần thứ hai làm sâu sắc thêm mâu thuẫn giữa toàn thể dân tộc Việt Nam với thực dân Pháp và tay sai.",
                "Đồng thời tạo ra giai cấp công nhân trưởng thành đủ sức tiếp nhận chủ nghĩa Mác – Lênin và vươn lên giữ vai trò lãnh đạo cách mạng."
            ]
        },
        "keywords": [
            "khai thác thuộc địa lần thứ hai",
            "1919 - 1929",
            "đồn điền cao su",
            "khai thác mỏ",
            "22 vạn công nhân",
            "tư sản mại bản",
            "tư sản dân tộc",
            "tiểu tư sản"
        ],
        "rubricChecklist": [
            {"id": "r1", "label": "Nêu đúng bối cảnh sau Thế chiến I và mục tiêu bù đắp thiệt hại của Pháp", "weight": 15},
            {"id": "r2", "label": "Trình bày nội dung khai thác trên 4 lĩnh vực (nông nghiệp đồn điền, công nghiệp-mỏ, thương mại-GTVT, tài chính-thuế)", "weight": 35},
            {"id": "r3", "label": "Phân tích chi tiết tác động phân hóa 5 giai cấp/tầng lớp giai đoạn 1919-1929 (đặc biệt số liệu công nhân >22 vạn)", "weight": 40},
            {"id": "r4", "label": "Rút ra kết luận về mâu thuẫn dân tộc và cơ sở xã hội ra đời Đảng", "weight": 10}
        ],
        "studentReflection": (
            "Cuộc khai thác thuộc địa lần hai cho thấy: tăng trưởng hạ tầng mà thiếu chủ quyền kinh tế chỉ biến đất nước thành nguồn cung tài nguyên và nhân công giá rẻ. Sinh viên KMA ý thức sâu sắc rằng làm chủ công nghệ bảo mật và dữ liệu quốc gia là điều kiện tiên quyết để xây dựng nền kinh tế số độc lập, tự chủ."
        ),
        "citation": {
            "chapterSection": "Chương 1, Mục I.1.b",
            "printedPage": "39-43",
            "pdfPage": page_to_pdf(39),
            "pageImages": imgs([39, 40, 41, 42, 43]),
            "keyQuote": "Số lượng công nhân ở Việt Nam đến trước Chiến tranh thế giới thứ nhất (năm 1913) có khoảng 10 vạn người; đến cuối năm 1929, công nhân Việt Nam có hơn 22 vạn người, chiếm trên 1,2% dân số.",
            "status": "verified",
        },
    },
    {
        "id": "E13",
        "title": "Tóm tắt cuộc khai thác thuộc địa lần thứ hai của thực dân Pháp sau Thế chiến thứ nhất và tác động của nó đối với nền kinh tế Việt Nam thời kỳ đó",
        "chapter": 1,
        "chapterTitle": "Chương 1 (1930 - 1945)",
        "category": "ly-thuyet",
        "sources": [
            {
                "sourceId": "tu-luan-29",
                "sourceName": "Ngân hàng 29 câu Tự luận",
                "originalLabel": "Câu 19",
            }
        ],
        "outline": {
            "introduction": [
                "Sau Thế chiến I (1919–1929), thực dân Pháp tiến hành khai thác thuộc địa lần thứ hai tại Đông Dương nhằm biến Việt Nam thành thị trường tiêu thụ hàng hóa của chính quốc và nơi vơ vét tài nguyên, sức lao động rẻ mạt."
            ],
            "body": [
                {
                    "heading": "1. Tóm tắt chính sách khai thác kinh tế (1919–1929)",
                    "points": [
                        "Tập trung vốn đầu tư mạnh nhất vào nông nghiệp (đồn điền cao su, lúa gạo xuất khẩu) và khai khoáng (than, kim loại màu).",
                        "Mở thêm một số ngành công nghiệp nhẹ, chế biến, mở mang giao thông vận tải phục vụ vận chuyển tài nguyên ra cảng.",
                        "Độc quyền ngoại thương, chi phối tài chính qua Ngân hàng Đông Dương và áp đặt hàng loạt thứ thuế khóa nặng nề."
                    ]
                },
                {
                    "heading": "2. Tác động hai mặt đối với nền kinh tế Việt Nam thời kỳ đó",
                    "points": [
                        "Tác động tiêu cực (chủ yếu): Tài nguyên thiên nhiên bị vơ vét kiệt quệ, nông nghiệp lạc hậu và phương thức bóc lột phong kiến vẫn bị duy trì kết hợp với bóc lột tư bản.",
                        "Nền kinh tế Việt Nam phát triển mất cân đối, què quặt (thiếu công nghiệp nặng cơ bản), lệ thuộc hoàn toàn vào nền kinh tế chính quốc Pháp.",
                        "Tác động khách quan: Nhân tố kinh tế tư bản chủ nghĩa du nhập mạnh hơn làm rạn nứt nền kinh tế tự cung tự cấp phong kiến, hình thành các đô thị, trung tâm công nghiệp và đội ngũ công nhân hiện đại."
                    ]
                }
            ],
            "conclusion": [
                "Khai thác thuộc địa lần hai càng cột chặt nền kinh tế Việt Nam vào quỹ đạo tư bản Pháp, biến nước ta thành thị trường phụ thuộc và đói nghèo.",
                "Chính sự bóc lột kinh tế tàn bạo này là nguồn gốc sâu xa thúc đẩy phong trào đấu tranh giải phóng dân tộc bùng nổ."
            ]
        },
        "keywords": [
            "khai thác thuộc địa lần hai",
            "thị trường tiêu thụ",
            "vơ vét tài nguyên",
            "kinh tế què quặt",
            "lệ thuộc chính quốc",
            "Ngân hàng Đông Dương",
            "công nghiệp nhẹ"
        ],
        "rubricChecklist": [
            {"id": "r1", "label": "Tóm tắt chính xác mục tiêu và các mũi nhọn đầu tư của Pháp (1919-1929)", "weight": 30},
            {"id": "r2", "label": "Phân tích rõ mặt tiêu cực: kinh tế què quặt, mất cân đối, lệ thuộc Pháp, duy trì bóc lột phong kiến", "weight": 40},
            {"id": "r3", "label": "Nêu được biến đổi khách quan: xuất hiện yếu tố kinh tế TBCN và các trung tâm công nghiệp - đô thị", "weight": 20},
            {"id": "r4", "label": "Kết luận đánh giá tổng quan chính xác", "weight": 10}
        ],
        "studentReflection": (
            "Nhìn vào sự lệ thuộc kinh tế thời Pháp thuộc giúp sinh viên KMA hiểu vì sao Đảng ta hiện nay luôn nhấn mạnh 'xây dựng nền kinh tế độc lập, tự chủ' gắn với hội nhập quốc tế. Tự chủ công nghệ và bảo mật hạ tầng số là tấm lá chắn cho nền kinh tế hiện đại."
        ),
        "citation": {
            "chapterSection": "Chương 1, Mục I.1.b",
            "printedPage": "39-40",
            "pdfPage": page_to_pdf(39),
            "pageImages": imgs([39, 40]),
            "keyQuote": "Mưu đồ của thực dân Pháp nhằm biến Việt Nam nói riêng và Đông Dương nói chung thành thị trường tiêu thụ hàng hóa của 'chính quốc', đồng thời ra sức vơ vét tài nguyên, bóc lột sức lao động rẻ mạt của người bản xứ, cùng nhiều hình thức thuế khóa nặng nề.",
            "status": "verified",
        },
    },
    {
        "id": "E14",
        "title": "Phân tích thái độ chính trị và khả năng cách mạng của các giai cấp, tầng lớp ở Việt Nam sau Thế chiến I. Vấn đề này được giải quyết trong Cương lĩnh chính trị đầu tiên (2/1930) như thế nào?",
        "chapter": 1,
        "chapterTitle": "Chương 1 (1930 - 1945)",
        "category": "ly-thuyet",
        "sources": [
            {
                "sourceId": "tu-luan-29",
                "sourceName": "Ngân hàng 29 câu Tự luận",
                "originalLabel": "Câu 21",
            }
        ],
        "outline": {
            "introduction": [
                "Sau Chiến tranh thế giới thứ nhất, sự biến đổi kinh tế – xã hội đã tạo ra các giai cấp, tầng lớp với địa vị kinh tế khác nhau, dẫn tới thái độ chính trị và khả năng cách mạng khác nhau đối với sự nghiệp giải phóng dân tộc."
            ],
            "body": [
                {
                    "heading": "1. Thái độ chính trị và khả năng cách mạng của từng giai cấp, tầng lớp",
                    "points": [
                        "Giai cấp địa chủ: Phân hóa rõ rệt — đại địa chủ làm tay sai cho Pháp (đối tượng cách mạng); một bộ phận trung, tiểu địa chủ có tinh thần yêu nước, bất bình trước ách thống trị ngoại bang.",
                        "Giai cấp nông dân (>90% dân số): Bị hai tầng áp bức đế quốc – phong kiến, mang tinh thần cách mạng kiên cường, là lực lượng hùng hậu nhất nhưng cần lực lượng tiên phong lãnh đạo.",
                        "Giai cấp công nhân: Chịu ba tầng áp bức, sớm tiếp thu chủ nghĩa Mác – Lênin, có tính tổ chức kỷ luật cao và gắn bó tự nhiên với nông dân — giữ vai trò giai cấp lãnh đạo cách mạng.",
                        "Giai cấp tư sản: Tư sản mại bản câu kết quyền lợi với Pháp (phản cách mạng); tư sản dân tộc có tinh thần dân tộc nhưng yếu ớt về kinh tế, dễ thỏa hiệp, không đủ khả năng tập hợp dân tộc.",
                        "Tầng lớp tiểu tư sản (trí thức, học sinh, tiểu thương): Có lòng yêu nước, nhạy cảm chính trị nhưng địa vị kinh tế bấp bênh, hay dao động."
                    ]
                },
                {
                    "heading": "2. Sự vận dụng tài tình trong Cương lĩnh chính trị đầu tiên (2/1930)",
                    "points": [
                        "Xác định công nhân và nông dân là lực lượng cơ bản ('công nông là gốc cách mệnh'), trong đó giai cấp công nhân lãnh đạo thông qua Đảng.",
                        "Chủ trương 'hết sức liên lạc với tiểu tư sản, trí thức, trung nông... để kéo họ đi vào phe vô sản giai cấp'.",
                        "Đối với phú nông, trung, tiểu địa chủ và tư bản An Nam chưa rõ mặt phản cách mạng thì 'phải lợi dụng, ít lâu mới làm cho họ đứng trung lập'; chỉ kiên quyết đánh đổ bộ phận nào đã ra mặt phản cách mạng (như Đảng Lập hiến).",
                        "Đặt nền móng cho chiến lược đại đoàn kết toàn dân tộc của Đảng."
                    ]
                }
            ],
            "conclusion": [
                "Nhờ phân tích đúng thái độ chính trị của từng giai tầng, Cương lĩnh 2/1930 đã giải quyết mẫu mực bài toán tập hợp lực lượng: phân hóa kẻ thù, tranh thủ tối đa đồng minh, tạo sức mạnh tổng hợp cho cách mạng Việt Nam."
            ]
        },
        "keywords": [
            "thái độ chính trị",
            "địa chủ",
            "nông dân",
            "công nhân",
            "tư sản dân tộc",
            "tiểu tư sản",
            "lợi dụng trung lập",
            "đại đoàn kết"
        ],
        "rubricChecklist": [
            {"id": "r1", "label": "Phân tích đúng thái độ chính trị của 5 giai cấp/tầng lớp (địa chủ, nông dân, công nhân, tư sản, tiểu tư sản)", "weight": 50},
            {"id": "r2", "label": "Nêu chính xác cách Cương lĩnh 2/1930 xử lý từng lực lượng (công nông là gốc, lôi kéo tiểu tư sản-trí thức, lợi dụng-trung lập địa chủ/tư sản chưa phản CM)", "weight": 40},
            {"id": "r3", "label": "Khẳng định giá trị hình thành chiến lược đại đoàn kết toàn dân tộc", "weight": 10}
        ],
        "studentReflection": (
            "Cách phân loại lực lượng trong Cương lĩnh 2/1930 (thêm bạn bớt thù, phân hóa đối tượng) là nghệ thuật lãnh đạo xuất sắc. Trong thực tế làm việc tại các tổ chức công nghệ và an ninh mạng, khả năng đánh giá đúng các bên liên quan (stakeholders), kết nối đội ngũ trí thức trẻ và xây dựng đồng thuận tập thể quyết định sự thành bại của dự án."
        ),
        "citation": {
            "chapterSection": "Chương 1, Mục I.1.b & I.3.c",
            "printedPage": "40-43, 66-67",
            "pdfPage": page_to_pdf(66),
            "pageImages": imgs([40, 41, 42, 43, 66, 67]),
            "keyQuote": "Còn đối với bọn phú nông, trung, tiểu địa chủ và tư bản An Nam mà chưa rõ mặt phản c.m thì phải lợi dụng, ít lâu mới làm cho họ đứng trung lập.",
            "status": "verified",
        },
    },
    {
        "id": "E15",
        "title": "Tại sao chính quyền cách mạng ở Nghệ - Tĩnh (1930–1931) được gọi là chính quyền Xô viết?",
        "chapter": 1,
        "chapterTitle": "Chương 1 (1930 - 1945)",
        "category": "ly-thuyet",
        "sources": [
            {
                "sourceId": "tu-luan-29",
                "sourceName": "Ngân hàng 29 câu Tự luận",
                "originalLabel": "Câu 22",
            }
        ],
        "outline": {
            "introduction": [
                "Trong cao trào cách mạng 1930–1931, đỉnh cao là phong trào đấu tranh ở Nghệ An và Hà Tĩnh (9/1930), bộ máy chính quyền thực dân phong kiến ở nhiều thôn xã tan rã, nhường chỗ cho chính quyền mới mang tên Xô viết Nghệ - Tĩnh."
            ],
            "body": [
                {
                    "heading": "1. Hình thức tổ chức theo mô hình ủy ban tự quản kiểu Xô viết",
                    "points": [
                        "Các tổ chức Đảng lãnh đạo Ban chấp hành Nông hội đỏ ở thôn, xã đứng ra trực tiếp quản lý mọi mặt đời sống chính trị, kinh tế, văn hóa, xã hội ở nông thôn thay cho chính quyền cũ.",
                        "Hình thức ủy ban tự quản của nhân dân lao động này mang nét tương đồng với mô hình Xô viết (hội đồng đại biểu công nông binh) trong Cách mạng Tháng Mười Nga năm 1917."
                    ]
                },
                {
                    "heading": "2. Bản chất giai cấp và các chính sách cách mạng",
                    "points": [
                        "Thực hiện 'chuyên chính với kẻ thù, dân chủ với quần chúng nhân dân': giải tán bộ máy hương lý phong kiến, trừng trị bọn cường hào phản động, lập đội tự vệ đỏ giữ trật tự trị an.",
                        "Về kinh tế - xã hội: chia lại ruộng công cho nông dân nghèo, bãi bỏ thuế vô lý, xóa nợ cho người nghèo, mở lớp dạy chữ quốc ngữ, bài trừ hủ tục mê tín dị đoan — thực sự là chính quyền đầu tiên của dân, do dân và vì dân ở Việt Nam."
                    ]
                }
            ],
            "conclusion": [
                "Dù chỉ tồn tại trong thời gian ngắn (khoảng 4–5 tháng), chính quyền Xô viết Nghệ - Tĩnh là biểu tượng rực rỡ của chính quyền công - nông đầu tiên ở nước ta, khẳng định bản chất ưu việt của chính quyền cách mạng."
            ]
        },
        "keywords": [
            "chính quyền Xô viết",
            "Nông hội đỏ",
            "ủy ban tự quản",
            "chuyên chính với kẻ thù",
            "dân chủ với quần chúng",
            "đội tự vệ đỏ",
            "Cách mạng Tháng Mười Nga"
        ],
        "rubricChecklist": [
            {"id": "r1", "label": "Giải thích được nguồn gốc tên gọi từ hình thức ủy ban tự quản của Nông hội theo kiểu Xô viết Nga", "weight": 35},
            {"id": "r2", "label": "Làm rõ bản chất: chuyên chính với kẻ thù, dân chủ với nhân dân lao động", "weight": 35},
            {"id": "r3", "label": "Nêu các chính sách tiến bộ về chính trị, kinh tế, văn hóa, an ninh của Xô viết Nghệ - Tĩnh", "weight": 30}
        ],
        "studentReflection": (
            "Bản chất của chính quyền Xô viết Nghệ - Tĩnh là 'của dân, do dân, vì dân', đặt lợi ích nhân dân lên trên hết. Đây cũng là giá trị cốt lõi trong xây dựng Nhà nước pháp quyền XHCN hiện nay mà mỗi công dân và kỹ sư công nghệ phục vụ hành chính công cần thấu hiểu."
        ),
        "citation": {
            "chapterSection": "Chương 1, Mục II.1.a",
            "printedPage": "73-74",
            "pdfPage": page_to_pdf(73),
            "pageImages": imgs([73, 74]),
            "keyQuote": "Các tổ chức đảng lãnh đạo ban chấp hành nông hội ở thôn, xã đứng ra quản lý mọi mặt đời sống xã hội ở nông thôn, thực hiện chuyên chính với kẻ thù, dân chủ với quần chúng nhân dân, làm chức năng, nhiệm vụ một chính quyền cách mạng dưới hình thức các ủy ban tự quản theo kiểu Xôviết.",
            "status": "verified",
        },
    },
    {
        "id": "E16",
        "title": "Các cao trào cách mạng Việt Nam thời kỳ 1930–1945 (ý nghĩa từng giai đoạn và bài học tiến tới Tổng khởi nghĩa)",
        "chapter": 1,
        "chapterTitle": "Chương 1 (1930 - 1945)",
        "category": "ly-thuyet",
        "sources": [
            {
                "sourceId": "de-cuong-cu",
                "sourceName": "Đề cương tự luận (cũ)",
                "originalLabel": "Câu 6",
            }
        ],
        "outline": {
            "introduction": [
                "Từ khi thành lập (2/1930) đến tháng 8/1945, Đảng Cộng sản Việt Nam/Đông Dương đã lãnh đạo nhân dân trải qua ba cao trào cách mạng lớn, tạo nên bước tiến liên tục để giành chính quyền trên toàn quốc."
            ],
            "body": [
                {
                    "heading": "1. Cao trào cách mạng 1930–1931 và đỉnh cao Xô viết Nghệ - Tĩnh",
                    "points": [
                        "Diễn biến: Bùng nổ từ 5/1930 với tổng bãi công Vinh - Bến Thủy (8/1930) và nông dân Nghệ - Tĩnh biểu tình thiết lập chính quyền Xô viết (9/1930).",
                        "Ý nghĩa: Cuộc tổng diễn tập đầu tiên khẳng định quyền lãnh đạo của Đảng và sức mạnh liên minh công - nông."
                    ]
                },
                {
                    "heading": "2. Cao trào dân chủ 1936–1939",
                    "points": [
                        "Chủ trương: Hội nghị TW 7/1936 chuyển hướng đòi tự do, dân sinh, dân chủ, cơm áo, hòa bình; thành lập Mặt trận Dân chủ Đông Dương; kết hợp đấu tranh công khai, hợp pháp (báo chí, nghị trường, Đông Dương Đại hội, mít tinh 1/5/1938) với bí mật.",
                        "Ý nghĩa: Cuộc tổng diễn tập thứ hai rèn luyện phương pháp tổ chức tập hợp đội quân chính trị quần chúng đông đảo hàng triệu người."
                    ]
                },
                {
                    "heading": "3. Cao trào giải phóng dân tộc 1939–1945 và Tổng khởi nghĩa Tháng Tám 1945",
                    "points": [
                        "Chuyển hướng chiến lược: Hội nghị TW 6 (11/1939), TW 7 (11/1940) và TW 8 (5/1941) đặt giải phóng dân tộc lên hàng đầu, lập Mặt trận Việt Minh, xây dựng lực lượng chính trị và lực lượng vũ trang (Cứu quốc quân, Đội VNTTGPQ 22/12/1944).",
                        "Cao trào kháng Nhật cứu nước: Chỉ thị 'Nhật - Pháp bắn nhau và hành động của chúng ta' (12/3/1945) phát động khởi nghĩa từng phần, phá kho thóc giải quyết nạn đói.",
                        "Tổng khởi nghĩa Tháng Tám 1945: Chớp thời cơ Nhật đầu hàng Đồng minh, giành chính quyền nhanh chóng tại Hà Nội (19/8), Huế (23/8), Sài Gòn (25/8); ngày 2/9/1945 Chủ tịch Hồ Chí Minh đọc Tuyên ngôn Độc lập khai sinh nước Việt Nam Dân chủ Cộng hòa."
                    ]
                }
            ],
            "conclusion": [
                "Ba cao trào 1930–1931, 1936–1939 và 1939–1945 là quá trình chuẩn bị liên hoàn, kế thừa và nâng cao cả về đường lối, lực lượng và phương pháp cách mạng.",
                "Đỉnh cao là thắng lợi của Cách mạng Tháng Tám 1945 — cuộc cách mạng giải phóng dân tộc điển hình mở ra kỷ nguyên độc lập, tự do."
            ]
        },
        "keywords": [
            "cao trào 1930 - 1931",
            "vận động dân chủ 1936 - 1939",
            "giải phóng dân tộc 1939 - 1945",
            "Mặt trận Việt Minh",
            "Nhật - Pháp bắn nhau",
            "Tổng khởi nghĩa Tháng Tám",
            "Tuyên ngôn Độc lập"
        ],
        "rubricChecklist": [
            {"id": "r1", "label": "Trình bày cao trào 1930-1931 (Xô viết Nghệ - Tĩnh) và ý nghĩa tổng diễn tập 1", "weight": 25},
            {"id": "r2", "label": "Trình bày phong trào dân chủ 1936-1939 (chủ trương mới, đấu tranh công khai hợp pháp) và ý nghĩa tổng diễn tập 2", "weight": 25},
            {"id": "r3", "label": "Phân tích cao trào 1939-1945 (Hội nghị TW 6-7-8, Việt Minh, LLVT, Chỉ thị 12/3/1945)", "weight": 30},
            {"id": "r4", "label": "Trình bày diễn biến thắng lợi Tổng khởi nghĩa Tháng 8/1945 và mốc 2/9/1945", "weight": 20}
        ],
        "studentReflection": (
            "Chuỗi 3 cao trào 1930–1945 cho thấy thắng lợi lớn không bao giờ đến ngẫu nhiên mà là kết quả tích lũy năng lực qua từng giai đoạn. Sinh viên KMA muốn đạt thành tựu trong sự nghiệp bảo mật và kỹ thuật cũng phải tích lũy liên tục từ kiến thức nền, thực hành dự án nhỏ đến sẵn sàng nắm bắt cơ hội lớn."
        ),
        "citation": {
            "chapterSection": "Chương 1, Mục II.1–4",
            "printedPage": "72-123",
            "pdfPage": page_to_pdf(118),
            "pageImages": imgs([73, 85, 95, 106, 114, 117, 122]),
            "keyQuote": "Cách mạng Tháng Tám... là kết quả và đỉnh cao của 15 năm đấu tranh của toàn dân tộc Việt Nam dưới sự lãnh đạo của Đảng, mà trực tiếp là cao trào vận động giải phóng dân tộc 1939 - 1945.",
            "status": "verified",
        },
    },
    {
        "id": "E17",
        "title": "Tại sao tháng 8/1945 là thời điểm thích hợp nhất ('thời cơ ngàn năm có một') để toàn dân đứng lên Tổng khởi nghĩa giành chính quyền?",
        "chapter": 1,
        "chapterTitle": "Chương 1 (1930 - 1945)",
        "category": "ly-thuyet",
        "sources": [
            {
                "sourceId": "tu-luan-29",
                "sourceName": "Ngân hàng 29 câu Tự luận",
                "originalLabel": "Câu 23",
            }
        ],
        "outline": {
            "introduction": [
                "Giữa tháng 8/1945, Trung ương Đảng và Chủ tịch Hồ Chí Minh đã phát động toàn dân Tổng khởi nghĩa giành chính quyền và chỉ trong vòng 15 ngày (14–28/8/1945) đã giành thắng lợi trên phạm vi cả nước."
            ],
            "body": [
                {
                    "heading": "1. Điều kiện khách quan thuận lợi hiếm có",
                    "points": [
                        "Kẻ thù trực tiếp là phát xít Nhật đã tuyên bố đầu hàng Đồng minh không điều kiện (giữa tháng 8/1945) sau đòn đánh của Liên Xô và phe Đồng minh.",
                        "Quân đội Nhật ở Đông Dương mất hết tinh thần chiến đấu, hoang mang cực độ; chính quyền tay sai Trần Trọng Kim rệu rã, tê liệt.",
                        "Quân đội Đồng minh (Tưởng ở phía Bắc, Anh ở phía Nam) chưa kịp kéo vào Đông Dương để giải giáp quân Nhật — tạo ra khoảng trống quyền lực cực ngắn từ khi Nhật đầu hàng đến trước khi quân Đồng minh vào."
                    ]
                },
                {
                    "heading": "2. Điều kiện chủ quan đã chín muồi hoàn toàn",
                    "points": [
                        "Đảng Cộng sản Đông Dương đã có 15 năm tôi luyện qua các cao trào 1930–1931, 1936–1939 và trực tiếp là cao trào kháng Nhật cứu nước (từ 3/1945), sẵn sàng đường lối đúng đắn.",
                        "Lực lượng chính trị (Mặt trận Việt Minh, các đoàn thể cứu quốc) và lực lượng vũ trang (Việt Nam Giải phóng quân, Khu giải phóng Việt Bắc) đã phát triển rộng khắp cả thành thị lẫn nông thôn.",
                        "Quần chúng nhân dân sục sôi khí thế cách mạng, sẵn sàng vùng dậy ('dù phải đốt cháy cả dãy Trường Sơn cũng phải kiên quyết giành cho được độc lập')."
                    ]
                },
                {
                    "heading": "3. Tính cấp bách của cuộc chạy đua với thời gian",
                    "points": [
                        "Nếu khởi nghĩa sớm hơn (khi Nhật chưa đầu hàng) sẽ bị đàn áp đẫm máu; nếu chậm trễ (để quân Anh, Tưởng và thực dân Pháp theo chân Đồng minh tràn vào) thì việc giành chính quyền sẽ vô cùng khó khăn hoặc không thể thực hiện trọn vẹn.",
                        "Vì vậy Hội nghị toàn quốc của Đảng (14–15/8/1945) và Đại hội quốc dân Tân Trào (16/8/1945) đã hạ quyết tâm tổng khởi nghĩa kịp thời."
                    ]
                }
            ],
            "conclusion": [
                "Tháng 8/1945 là điểm hội tụ hoàn hảo giữa thời cơ khách quan bên ngoài và thực lực chủ quan bên trong.",
                "Nghệ thuật nhận định và chớp thời cơ của Đảng trong tháng 8/1945 giúp cách mạng thành công nhanh gọn, ít đổ máu."
            ]
        },
        "keywords": [
            "thời cơ ngàn năm có một",
            "Nhật đầu hàng Đồng minh",
            "trước khi quân Đồng minh vào",
            "cao trào kháng Nhật cứu nước",
            "Hội nghị toàn quốc Tân Trào",
            "Quân lệnh số 1",
            "chớp thời cơ"
        ],
        "rubricChecklist": [
            {"id": "r1", "label": "Phân tích bối cảnh khách quan: Nhật đầu hàng Đồng minh, chính quyền tay sai rệu rã", "weight": 30},
            {"id": "r2", "label": "Làm rõ khung thời gian vàng 'trước khi quân Đồng minh vào Đông Dương' (nửa cuối 8/1945)", "weight": 25},
            {"id": "r3", "label": "Phân tích điều kiện chủ quan: 15 năm chuẩn bị, Mặt trận Việt Minh, LLVT, cao trào kháng Nhật", "weight": 30},
            {"id": "r4", "label": "Khẳng định vai trò quyết định kịp thời của Đảng (Quân lệnh số 1, Tân Trào)", "weight": 15}
        ],
        "studentReflection": (
            "Bài học chớp thời cơ tháng 8/1945 cho thấy: cơ hội không tự tạo nên thắng lợi nếu ta không có sự chuẩn bị thực lực từ trước ('15 năm chuẩn bị cho 15 ngày Tổng khởi nghĩa'). Với sinh viên KMA, việc rèn luyện ngoại ngữ, thuật toán, kỹ năng an toàn thông tin ngay từ trên ghế nhà trường chính là chuẩn bị thực lực để nắm bắt đúng thời cơ nghề nghiệp trong làn sóng chuyển đổi số."
        ),
        "citation": {
            "chapterSection": "Chương 1, Mục II.3.c",
            "printedPage": "110-118",
            "pdfPage": page_to_pdf(111),
            "pageImages": imgs([111, 112, 118]),
            "keyQuote": "Thời cơ giành chính quyền chỉ tồn tại trong thời gian từ khi Nhật tuyên bố đầu hàng Đồng minh đến trước khi quân Đồng minh vào Đông Dương, vào khoảng nửa cuối tháng 8/1945.",
            "status": "verified",
        },
    },
    {
        "id": "E18",
        "title": "Tại sao Pháp ký Hiệp ước Patơnốt năm 1884 nhưng mãi đến năm 1897 mới tiến hành cuộc khai thác thuộc địa lần thứ nhất?",
        "chapter": 1,
        "chapterTitle": "Chương 1 (1930 - 1945)",
        "category": "ly-thuyet",
        "sources": [
            {
                "sourceId": "tu-luan-29",
                "sourceName": "Ngân hàng 29 câu Tự luận",
                "originalLabel": "Câu 29",
            }
        ],
        "outline": {
            "introduction": [
                "Ngày 6/6/1884, triều đình nhà Nguyễn ký Hiệp ước Patơnốt đầu hàng hoàn toàn thực dân Pháp. Tuy nhiên phải 13 năm sau (1897), Pháp mới chính thức bắt tay vào cuộc khai thác thuộc địa lần thứ nhất (1897–1914)."
            ],
            "body": [
                {
                    "heading": "1. Nguyên nhân trực tiếp từ sự kháng cự kiên cường của nhân dân Việt Nam",
                    "points": [
                        "Tuy triều đình nhà Nguyễn đầu hàng, nhân dân Việt Nam và các sĩ phu yêu nước không chịu khuất phục. Phong trào Cần Vương (1885–1896) bùng nổ rộng khắp với các cuộc khởi nghĩa Ba Đình, Bãi Sậy, Hương Khê (Phan Đình Phùng).",
                        "Cùng với đó là phong trào nông dân Yên Thế do Hoàng Hoa Thám lãnh đạo kéo dài hàng chục năm gây cho Pháp nhiều tổn thất.",
                        "Thực dân Pháp phải mất hơn một thập kỷ tập trung quân sự để 'bình định', đàn áp các cuộc nổi dậy trước khi có môi trường an toàn cho đầu tư khai thác kinh tế."
                    ]
                },
                {
                    "heading": "2. Yêu cầu thiết lập bộ máy cai trị và hạ tầng thuộc địa",
                    "points": [
                        "Pháp cần thời gian thiết lập bộ máy chính quyền thuộc địa theo chính sách 'chia để trị' (lập Liên bang Đông Dương ngày 17/10/1887), ổn định hệ thống hành chính từ trung ương đến địa phương.",
                        "Phải khảo sát tài nguyên, chuẩn bị hệ thống đường sá, cảng biển, đường sắt và huy động nguồn vốn tư bản từ chính quốc Pháp (chỉ hoàn tất khi Paul Doumer sang làm Toàn quyền Đông Dương năm 1897)."
                    ]
                }
            ],
            "conclusion": [
                "Khoảng thời gian 1884–1897 chứng minh tinh thần yêu nước bất khuất của dân tộc ta đã làm chậm đáng kể kế hoạch bóc lột của chủ nghĩa thực dân Pháp, dù cuối cùng các phong trào theo ngọn cờ phong kiến đã thất bại do hạn chế lịch sử."
            ]
        },
        "keywords": [
            "Hiệp ước Patơnốt 1884",
            "khai thác thuộc địa lần thứ nhất 1897",
            "phong trào Cần Vương",
            "Phan Đình Phùng",
            "khởi nghĩa Yên Thế",
            "bình định",
            "Liên bang Đông Dương"
        ],
        "rubricChecklist": [
            {"id": "r1", "label": "Nêu được thực tế dù triều đình đầu hàng nhưng nhân dân vẫn kháng chiến liên tục (Cần Vương 1885-1896, Yên Thế)", "weight": 45},
            {"id": "r2", "label": "Phân tích nhu cầu Pháp phải dùng vũ lực bình định an ninh trước khi đầu tư kinh tế", "weight": 25},
            {"id": "r3", "label": "Nêu quá trình Pháp thiết lập bộ máy cai trị (Liên bang Đông Dương 1887) và chuẩn bị hạ tầng, nguồn vốn", "weight": 30}
        ],
        "studentReflection": (
            "Sự phản kháng bền bỉ của nhân dân giai đoạn 1884–1896 cho thấy: một quốc gia chỉ thực sự bị khai thác dễ dàng khi ý chí bảo vệ chủ quyền bị bẻ gãy. Trong bảo vệ an ninh mạng ngày nay, sức đề kháng chủ động (active defense) của đội ngũ kỹ sư an toàn thông tin khiến kẻ tấn công tốn kém chi phí và không thể dễ dàng xâm nhập, chiếm đoạt tài nguyên dữ liệu quốc gia."
        ),
        "citation": {
            "chapterSection": "Chương 1, Mục I.1.b",
            "printedPage": "38-39, 44",
            "pdfPage": page_to_pdf(38),
            "pageImages": imgs([38, 39, 44]),
            "keyQuote": "Tuy triều đình nhà Nguyễn đã đầu hàng thực dân Pháp, nhưng nhân dân Việt Nam không chịu khuất phục, phong trào đấu tranh nổ ra liên tục, khắp các địa phương. Thực dân Pháp phải dùng vũ lực để bình định, đàn áp sự nổi dậy của nhân dân.",
            "status": "verified",
        },
    },
    {
        "id": "E19",
        "title": "Chúng ta đã đề ra những chủ trương, chính sách gì để đương đầu với khó khăn thử thách giai đoạn 1945–1954?",
        "chapter": 2,
        "chapterTitle": "Chương 2 (1945 - 1975)",
        "category": "ly-thuyet",
        "congressTags": ["DH-II"],
        "sources": [
            {
                "sourceId": "tu-luan-29",
                "sourceName": "Ngân hàng 29 câu Tự luận",
                "originalLabel": "Câu 27",
            }
        ],
        "outline": {
            "introduction": [
                "Sau Cách mạng Tháng Tám 1945, chính quyền cách mạng non trẻ rơi vào tình thế 'ngàn cân treo sợi tóc' trước nạn đói, nạn dốt, ngân khố kiệt quệ và thù trong giặc ngoài, tiếp đó là 9 năm trường kỳ kháng chiến chống thực dân Pháp (1946–1954)."
            ],
            "body": [
                {
                    "heading": "1. Giai đoạn 1945–1946: Xây dựng chế độ mới và bảo vệ chính quyền cách mạng",
                    "points": [
                        "Ban hành Chỉ thị 'Kháng chiến kiến quốc' (25/11/1945): xác định kẻ thù chính là thực dân Pháp xâm lược; khẩu hiệu 'Dân tộc trên hết, Tổ quốc trên hết'; 4 nhiệm vụ cấp bách (củng cố chính quyền, chống Pháp, bài trừ nội phản, cải thiện đời sống nhân dân).",
                        "Giải quyết giặc đói, giặc dốt và tài chính: Tăng gia sản xuất, lập Hũ gạo cứu đói, 'Tuần lễ vàng'; phát động phong trào 'Bình dân học vụ' (cuối 1946 có hơn 2,5 triệu người biết đọc viết).",
                        "Củng cố hệ thống chính trị & pháp lý: Tổ chức Tổng tuyển cử bầu Quốc hội khóa I (6/1/1946), thông qua Hiến pháp 1946 (9/11/1946), xây dựng lực lượng vũ trang và công an nhân dân.",
                        "Sách lược ngoại giao mềm dẻo ('Dĩ bất biến, ứng vạn biến'): Hòa với Tưởng để đánh Pháp ở miền Nam (9/1945 – 2/1946); sau Hiệp ước Hoa – Pháp (28/2/1946) chuyển sang hòa với Pháp (Hiệp định Sơ bộ 6/3/1946, Tạm ước 14/9/1946) để đuổi 20 vạn quân Tưởng về nước và tranh thủ thời gian chuẩn bị kháng chiến."
                    ]
                },
                {
                    "heading": "2. Giai đoạn 1946–1954: Kháng chiến toàn dân, toàn diện, lâu dài và kiến quốc",
                    "points": [
                        "Phát động Toàn quốc kháng chiến (19/12/1946) với đường lối 'Toàn dân, toàn diện, lâu dài, dựa vào sức mình là chính' (thể hiện qua Chỉ thị Toàn dân kháng chiến, Lời kêu gọi của Chủ tịch Hồ Chí Minh và tác phẩm 'Kháng chiến nhất định thắng lợi').",
                        "Xây dựng hậu phương vững chắc: Thi đua ái quốc (1948), tự cấp tự túc kinh tế, phát triển văn hóa 'dân tộc, khoa học, đại chúng', mở rộng ngoại giao với phe XHCN (1950), giảm tô giảm tức và cải cách ruộng đất phục vụ tiền tuyến.",
                        "Hoàn chỉnh đường lối tại Đại hội II (2/1951): Đảng ra hoạt động công khai với tên Đảng Lao động Việt Nam, thông qua Chính cương, đẩy mạnh các chiến dịch tiến công quân sự từ Biên giới (1950) đến Đông Xuân 1953–1954 và đỉnh cao Điện Biên Phủ (7/5/1954), kết thúc thắng lợi bằng Hiệp định Giơnevơ (21/7/1954)."
                    ]
                }
            ],
            "conclusion": [
                "Chính nhờ đường lối 'vừa kháng chiến vừa kiến quốc' sáng suốt, kết hợp sức mạnh toàn dân tộc và sách lược linh hoạt, Đảng đã đưa con thuyền cách mạng vượt qua thử thách hiểm nghèo, làm nên thắng lợi vang dội Điện Biên Phủ."
            ]
        },
        "keywords": [
            "ngàn cân treo sợi tóc",
            "Kháng chiến kiến quốc",
            "giặc đói, giặc dốt",
            "Tuần lễ vàng",
            "Bình dân học vụ",
            "Dĩ bất biến ứng vạn biến",
            "toàn dân toàn diện lâu dài",
            "Đại hội II",
            "Điện Biên Phủ"
        ],
        "rubricChecklist": [
            {"id": "r1", "label": "Nêu bối cảnh 'ngàn cân treo sợi tóc' và Chỉ thị Kháng chiến kiến quốc (25/11/1945)", "weight": 20},
            {"id": "r2", "label": "Trình bày các chính sách đối nội 1945-1946 (chống đói, chống dốt, tài chính, Quốc hội & Hiến pháp 1946)", "weight": 25},
            {"id": "r3", "label": "Phân tích sách lược ngoại giao khôn khéo với Tưởng và Pháp năm 1946", "weight": 25},
            {"id": "r4", "label": "Khái quát đường lối kháng chiến 1946-1954, Đại hội II (1951) và thắng lợi Điện Biên Phủ – Giơnevơ", "weight": 30}
        ],
        "studentReflection": (
            "Giai đoạn 1945–1954 là bài học kinh điển về quản trị khủng hoảng đa mục tiêu: vừa vá lỗi nội tại (đói, dốt, ngân khố), vừa chống đỡ các mối đe dọa bên ngoài bằng cả giải pháp kỹ thuật/ngoại giao lẫn sức mạnh toàn dân. Khi một hệ thống CNTT chịu tấn công đồng thời từ nhiều hướng, người quản trị an ninh mạng KMA cũng cần bình tĩnh phân loại ưu tiên: giữ vững lõi hệ thống, vá lỗ hổng cấp bách và vô hiệu hóa từng mũi tấn công."
        ),
        "citation": {
            "chapterSection": "Chương 2, Mục I.1–4",
            "printedPage": "130-175",
            "pdfPage": page_to_pdf(131),
            "pageImages": imgs([131, 132, 133, 134, 140, 149, 160, 172]),
            "keyQuote": "Tình hình đó đã đặt nền độc lập và chính quyền cách mạng non trẻ của Việt Nam trước tình thế 'ngàn cân treo sợi tóc' cùng một lúc phải đối phó với nạn đói, nạn dốt và thù trong, giặc ngoài.",
            "status": "verified",
        },
    },
    {
        "id": "E20",
        "title": "Trước ngày 6/3/1946, vì sao chúng ta chủ trương hòa hoãn với quân Tưởng và hòa như thế nào?",
        "chapter": 2,
        "chapterTitle": "Chương 2 (1945 - 1975)",
        "category": "ly-thuyet",
        "sources": [
            {
                "sourceId": "tu-luan-29",
                "sourceName": "Ngân hàng 29 câu Tự luận",
                "originalLabel": "Câu 24",
            }
        ],
        "outline": {
            "introduction": [
                "Từ cuối tháng 8/1945 đến trước 6/3/1946, 20 vạn quân Tưởng Giới Thạch tràn vào miền Bắc Việt Nam kéo theo tay sai Việt Quốc, Việt Cách với âm mưu 'diệt cộng, cầm Hồ', phá Việt Minh; cùng lúc ở miền Nam, thực dân Pháp nổ súng tái xâm lược (23/9/1945)."
            ],
            "body": [
                {
                    "heading": "1. Vì sao ta phải hòa hoãn với quân Tưởng trước 6/3/1946?",
                    "points": [
                        "Lực lượng cách mạng còn non trẻ, vừa giành chính quyền, kinh tế – tài chính kiệt quệ, không thể cùng lúc dàn quân đối đầu cả Pháp ở miền Nam lẫn 20 vạn quân Tưởng ở miền Bắc.",
                        "Chỉ thị 'Kháng chiến kiến quốc' (25/11/1945) xác định kẻ thù nguy hiểm nhất lúc này là thực dân Pháp xâm lược; đối với quân Tưởng (danh nghĩa quân Đồng minh giải giáp Nhật, sớm muộn cũng rút về nước) cần thực hiện sách lược 'triệt để lợi dụng mâu thuẫn kẻ thù, hòa hoãn, nhân nhượng có nguyên tắc'."
                    ]
                },
                {
                    "heading": "2. Chủ trương hòa hoãn và nhân nhượng cụ thể với quân Tưởng",
                    "points": [
                        "Về chính trị – Đảng: Ra 'Thông cáo Đảng Cộng sản Đông Dương tự ý tự giải tán' (11/11/1945), thực chất rút vào hoạt động bí mật, chỉ giữ danh nghĩa 'Hội Nghiên cứu chủ nghĩa Mác ở Đông Dương' để tránh mũi nhọn công kích của Tưởng và tay sai.",
                        "Về Quốc hội và Chính phủ: Chấp nhận bổ sung 70 ghế Quốc hội không qua bầu cử cho Việt Quốc, Việt Cách và nhường một số ghế bộ trưởng trong Chính phủ liên hiệp kháng chiến.",
                        "Về kinh tế – hậu cần: Cung cấp lương thực, thực phẩm cần thiết cho 20 vạn quân Tưởng và chấp nhận tiêu hành đồng tiền Quan kim, Quốc tệ song song với đồng bạc Đông Dương.",
                        "Giới hạn nguyên tắc: Tuyệt đối giữ vững chính quyền cách mạng, sự lãnh đạo thực chất của Đảng và kiên quyết chi viện cho đồng bào Nam Bộ kháng chiến chống Pháp."
                    ]
                }
            ],
            "conclusion": [
                "Sách lược 'Hòa với Tưởng để đánh Pháp' đã làm thất bại âm mưu 'diệt cộng, cầm Hồ' của quân Tưởng, giữ vững chính quyền cách mạng ở miền Bắc và tạo điều kiện tổ chức thành công Tổng tuyển cử 6/1/1946."
            ]
        },
        "keywords": [
            "20 vạn quân Tưởng",
            "diệt cộng cầm Hồ",
            "Việt Quốc Việt Cách",
            "hòa hoãn nhân nhượng có nguyên tắc",
            "tự ý tự giải tán",
            "70 ghế Quốc hội",
            "Quan kim Quốc tệ"
        ],
        "rubricChecklist": [
            {"id": "r1", "label": "Phân tích tương quan lực lượng và việc xác định Pháp là kẻ thù chính (không thể đánh 2 kẻ thù cùng lúc)", "weight": 30},
            {"id": "r2", "label": "Nêu đủ 3 nhóm biện pháp hòa Tưởng (Đảng rút vào bí mật 11/11/1945, nhường 70 ghế QH/Chính phủ, cung cấp lương thực & tiền tệ)", "weight": 50},
            {"id": "r3", "label": "Làm rõ nguyên tắc bất di bất dịch (giữ vững chính quyền, Đảng lãnh đạo) và kết quả đạt được", "weight": 20}
        ],
        "studentReflection": (
            "Sách lược 'hòa hoãn có nguyên tắc' cho thấy trí tuệ ứng xử chiến lược: biết lùi một bước ở mặt phụ để giữ vững phần cốt lõi (chính quyền và vai trò lãnh đạo). Trong an ninh mạng hay đàm phán kỹ thuật tại KMA, biết cô lập rủi ro thứ yếu để dồn tài nguyên bảo vệ tài sản lõi (crown jewels) là nguyên tắc tối quan trọng."
        ),
        "citation": {
            "chapterSection": "Chương 2, Mục I.1.c",
            "printedPage": "138-139",
            "pdfPage": page_to_pdf(138),
            "pageImages": imgs([138, 139]),
            "keyQuote": "Đảng, Chính phủ Hồ Chí Minh chủ trương thực hiện sách lược 'triệt để lợi dụng mâu thuẫn kẻ thù, hòa hoãn, nhân nhượng có nguyên tắc' với quân Tưởng.",
            "status": "verified",
        },
    },
    {
        "id": "E21",
        "title": "Sau ngày 6/3/1946, vì sao chúng ta chuyển sang hòa hoãn với Pháp và đã hòa như thế nào?",
        "chapter": 2,
        "chapterTitle": "Chương 2 (1945 - 1975)",
        "category": "ly-thuyet",
        "sources": [
            {
                "sourceId": "tu-luan-29",
                "sourceName": "Ngân hàng 29 câu Tự luận",
                "originalLabel": "Câu 25",
            }
        ],
        "outline": {
            "introduction": [
                "Ngày 28/2/1946, Chính phủ Pháp và Trung Hoa Dân Quốc ký Hiệp ước Hoa – Pháp (Trùng Khánh), thỏa thuận để Pháp đưa quân ra Bắc vĩ tuyến 16 thay thế 20 vạn quân Tưởng rút về nước.",
                "Tình thế đổi thay đột ngột buộc Đảng và Chính phủ ta phải chuyển hướng sách lược sang 'Hòa để tiến' với Pháp."
            ],
            "body": [
                {
                    "heading": "1. Vì sao ta chuyển sang hòa hoãn với Pháp từ 6/3/1946?",
                    "points": [
                        "Hiệp ước Hoa – Pháp đặt Việt Nam trước nguy cơ phải trực tiếp đối đầu cùng lúc cả quân Pháp lẫn quân Tưởng (nếu không cho Pháp ra Bắc, Pháp đánh ra Bắc và Tưởng chưa chịu rút).",
                        "Chỉ thị 'Tình hình và chủ trương' (3/3/1946) phân tích: 'Vấn đề lúc này không phải là muốn hay không muốn đánh. Vấn đề là biết mình biết người'.",
                        "Chủ trương tạm thời 'dàn hòa với Pháp' để: (1) Đẩy nhanh 20 vạn quân Tưởng cùng tay sai về nước, bớt đi một kẻ thù nguy hiểm; (2) Diệt bọn phản động bên trong (như vụ án phố Ôn Như Hầu 12/7/1946); (3) Kéo dài thời gian hòa bình quý báu để xây dựng thực lực chuẩn bị cho cuộc kháng chiến lâu dài chắc chắn sẽ xảy ra."
                    ]
                },
                {
                    "heading": "2. Quá trình thực hiện hòa hoãn với Pháp",
                    "points": [
                        "Ký Hiệp định Sơ bộ (6/3/1946) tại Hà Nội giữa Chủ tịch Hồ Chí Minh và J. Xanhtơny: Pháp công nhận Việt Nam là quốc gia tự do trong Liên bang Đông Dương thuộc khối Liên hiệp Pháp; Việt Nam đồng ý cho 15.000 quân Pháp ra Bắc thay thế quân Tưởng và rút dần trong 5 năm; hai bên ngừng bắn tiến tới đàm phán chính thức.",
                        "Ra Chỉ thị 'Hòa để tiến' (9/3/1946): nhắc nhở toàn dân không ngừng cảnh giác, ráo riết chuẩn bị kháng chiến.",
                        "Tiếp tục đấu tranh ngoại giao tại Hội nghị trù bị Đà Lạt (4–5/1946), chuyến thăm Pháp của Chủ tịch Hồ Chí Minh và Hội nghị Phôngtennơblô (7–9/1946).",
                        "Ký Tạm ước 14/9/1946 tại Mácxây: nhân nhượng thêm cho Pháp một số quyền lợi kinh tế – văn hóa để kéo dài thêm thời gian chuẩn bị lực lượng."
                    ]
                }
            ],
            "conclusion": [
                "Chủ trương hòa với Pháp (3/1946 – 12/1946) là đỉnh cao của nghệ thuật ngoại giao 'Dĩ bất biến, ứng vạn biến', giúp ta đẩy sạch 20 vạn quân Tưởng, tiêu diệt nội phản và có thêm hơn 9 tháng quý giá chuẩn bị cho Toàn quốc kháng chiến."
            ]
        },
        "keywords": [
            "Hiệp ước Hoa - Pháp 28/2/1946",
            "Tình hình và chủ trương",
            "dàn hòa với Pháp",
            "Hiệp định Sơ bộ 6/3/1946",
            "Hòa để tiến",
            "Tạm ước 14/9/1946",
            "đuổi 20 vạn quân Tưởng"
        ],
        "rubricChecklist": [
            {"id": "r1", "label": "Phân tích đúng biến cố Hiệp ước Hoa - Pháp (28/2/1946) và Chỉ thị Tình hình và chủ trương (3/3/1946)", "weight": 30},
            {"id": "r2", "label": "Nêu rõ 3 mục tiêu chiến lược khi hòa Pháp (đuổi quân Tưởng, diệt nội phản, tranh thủ thời gian chuẩn bị thực lực)", "weight": 30},
            {"id": "r3", "label": "Trình bày đúng quá trình hòa hoãn: Hiệp định Sơ bộ 6/3, Chỉ thị Hòa để tiến 9/3, Đàm phán Đà Lạt-Phôngtennơblô, Tạm ước 14/9", "weight": 40}
        ],
        "studentReflection": (
            "Sự chuyển hướng chớp nhoáng từ 'hòa Tưởng đánh Pháp' sang 'hòa Pháp đuổi Tưởng' chỉ trong vài ngày đầu tháng 3/1946 chứng minh tư duy phản ứng linh hoạt dựa trên tình báo chiến lược chính xác ('biết mình biết người'). Sinh viên KMA trong ứng cứu sự cố an ninh mạng cũng cần cập nhật tình báo mối đe dọa (Threat Intelligence) liên tục để đổi phương án phòng thủ kịp thời."
        ),
        "citation": {
            "chapterSection": "Chương 2, Mục I.1.c",
            "printedPage": "139-145",
            "pdfPage": page_to_pdf(140),
            "pageImages": imgs([139, 140, 141, 142, 145]),
            "keyQuote": "Chỉ thị nêu rõ: 'Vấn đề lúc này, không phải là muốn hay không muốn đánh. Vấn đề là biết mình biết người, nhận một cách khách quan những điều kiện lời lãi trong nước và ngoài nước mà chủ trương cho đúng' và chủ trương tạm thời 'dàn hòa với Pháp'.",
            "status": "verified",
        },
    },
    {
        "id": "E22",
        "title": "Trình bày nội dung và ý nghĩa lịch sử của Hiệp định Sơ bộ (6/3/1946)",
        "chapter": 2,
        "chapterTitle": "Chương 2 (1945 - 1975)",
        "category": "ly-thuyet",
        "sources": [
            {
                "sourceId": "tu-luan-29",
                "sourceName": "Ngân hàng 29 câu Tự luận",
                "originalLabel": "Câu 26",
            }
        ],
        "outline": {
            "introduction": [
                "Trước sức ép của Hiệp ước Hoa – Pháp (28/2/1946), ngày 6/3/1946 tại Hà Nội, Chủ tịch Hồ Chí Minh thay mặt Chính phủ Việt Nam Dân chủ Cộng hòa ký với đại diện Chính phủ Pháp J. Xanhtơny bản Hiệp định Sơ bộ."
            ],
            "body": [
                {
                    "heading": "1. Nội dung chủ yếu của Hiệp định Sơ bộ (6/3/1946)",
                    "points": [
                        "Chính phủ Pháp công nhận nước Việt Nam là một quốc gia tự do, có chính phủ riêng, nghị viện riêng, tài chính riêng và quân đội riêng nằm trong Liên bang Đông Dương thuộc khối Liên hiệp Pháp.",
                        "Chính phủ Việt Nam đồng ý để 15.000 quân đội Pháp ra miền Bắc làm nhiệm vụ thay thế 20 vạn quân Tưởng rút về nước; số quân Pháp này sẽ rút dần hết trong thời hạn 5 năm (mỗi năm rút 1/5).",
                        "Hai bên thực hiện ngừng bắn ngay tại Nam Bộ để tạo không khí thuận lợi cho việc tiến hành đàm phán chính thức giải quyết quan hệ Việt – Pháp."
                    ]
                },
                {
                    "heading": "2. Ý nghĩa lịch sử",
                    "points": [
                        "Là văn bản pháp lý quốc tế đầu tiên mà thực dân Pháp buộc phải ký kết thừa nhận các quyền tự do, chính phủ, nghị viện, tài chính và quân đội của nước Việt Nam mới.",
                        "Phá tan âm mưu câu kết giữa Pháp và Tưởng nhằm tiêu diệt chính quyền cách mạng non trẻ; đẩy nhanh 20 vạn quân Tưởng cùng tay sai ra khỏi miền Bắc, bớt đi một kẻ thù lớn.",
                        "Chứng tỏ bản lĩnh chính trị sáng suốt, nghệ thuật ngoại giao nhân nhượng có nguyên tắc ('Dĩ bất biến, ứng vạn biến'), giúp ta giành được thời gian hòa bình quý báu để củng cố và phát triển lực lượng chuẩn bị cho cuộc kháng chiến lâu dài."
                    ]
                }
            ],
            "conclusion": [
                "Hiệp định Sơ bộ 6/3/1946 là bước đi chiến lược mẫu mực, chuyển thế bị bao vây tứ phía thành thế chủ động tập trung đối phó với một kẻ thù chính."
            ]
        },
        "keywords": [
            "Hiệp định Sơ bộ 6/3/1946",
            "J. Xanhtơny",
            "quốc gia tự do",
            "15.000 quân Pháp",
            "rút trong 5 năm",
            "ngừng bắn",
            "bảo toàn lực lượng"
        ],
        "rubricChecklist": [
            {"id": "r1", "label": "Nêu đúng thời gian, địa điểm, người ký (Hồ Chí Minh - J. Xanhtơny) và 3 nội dung chính của Hiệp định", "weight": 45},
            {"id": "r2", "label": "Phân tích ý nghĩa pháp lý: Pháp bước đầu công nhận Việt Nam là quốc gia tự do có chính phủ, quân đội, tài chính riêng", "weight": 25},
            {"id": "r3", "label": "Phân tích ý nghĩa chiến lược: phá thế gọng kìm Pháp - Tưởng, đẩy 20 vạn quân Tưởng về nước, tranh thủ thời gian chuẩn bị kháng chiến", "weight": 30}
        ],
        "studentReflection": (
            "Hiệp định Sơ bộ 6/3/1946 minh họa rõ nguyên tắc đánh đổi chiến lược có tính toán: chấp nhận rủi ro kiểm soát được (15.000 quân Pháp có thời hạn rút) để loại bỏ mối nguy mất kiểm soát (20 vạn quân Tưởng đóng dài hạn). Đây là tư duy quản trị rủi ro chuẩn mực cho các kỹ sư an toàn thông tin KMA."
        ),
        "citation": {
            "chapterSection": "Chương 2, Mục I.1.c",
            "printedPage": "140-141, 144-145",
            "pdfPage": page_to_pdf(141),
            "pageImages": imgs([140, 141, 145]),
            "keyQuote": "Hiệp định sơ bộ nêu rõ: Chính phủ Pháp công nhận Việt Nam là một quốc gia tự do, có chính phủ, nghị viện, tài chính và quân đội riêng nằm trong Liên bang Đông Dương thuộc khối Liên hiệp Pháp.",
            "status": "verified",
        },
    },
]
