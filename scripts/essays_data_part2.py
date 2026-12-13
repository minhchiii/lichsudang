# -*- coding: utf-8 -*-
"""Essay questions E23 - E43 (Chương 2, Chương 3 & 6 câu PDF trang 216)."""

from essays_data_part1 import imgs, page_to_pdf

ESSAYS_PART_2 = [
    {
        "id": "E23",
        "title": "Tại sao tháng 12/1946 Đảng lại quyết định phát động cuộc kháng chiến toàn quốc? Nêu ý nghĩa của quyết định này",
        "chapter": 2,
        "chapterTitle": "Chương 2 (1945 - 1975)",
        "category": "ly-thuyet",
        "sources": [
            {
                "sourceId": "tu-luan-29",
                "sourceName": "Ngân hàng 29 câu Tự luận",
                "originalLabel": "Câu 8",
            }
        ],
        "outline": {
            "introduction": [
                "Sau khi ký Hiệp định Sơ bộ (6/3/1946) và Tạm ước (14/9/1946), Đảng và Chính phủ Việt Nam kiên trì bày tỏ thiện chí hòa bình, nhân nhượng để cứu vãn quan hệ Việt – Pháp.",
                "Tuy nhiên, thực dân Pháp ngày càng bội ước, leo thang xâm lược, buộc Đảng và Chủ tịch Hồ Chí Minh phải phát động Toàn quốc kháng chiến đêm 19/12/1946."
            ],
            "body": [
                {
                    "heading": "1. Nguyên nhân Đảng quyết định phát động Toàn quốc kháng chiến (12/1946)",
                    "points": [
                        "Thực dân Pháp cố tình dùng biện pháp quân sự để cướp nước ta lần nữa: đánh chiếm Hải Phòng, Lạng Sơn (cuối 11/1946), chiếm đóng trái phép Đà Nẵng, Hải Dương; tại Hà Nội đánh chiếm Bộ Tài chính, Bộ Giao thông công chính và gây thảm sát phố Yên Ninh – Hàng Bún (16–17/12/1946).",
                        "Ngày 18/12/1946, đại diện Pháp đơn phương cắt đứt liên hệ ngoại giao và gửi liên tiếp tối hậu thư đòi giải giáp lực lượng tự vệ, giao quyền kiểm soát an ninh trật tự Hà Nội cho quân Pháp.",
                        "Giới hạn nhân nhượng đã cạn ('Chúng ta muốn hòa bình, chúng ta phải nhân nhượng. Nhưng chúng ta càng nhân nhượng, thực dân Pháp càng lấn tới'); nếu tiếp tục nhượng bộ sẽ mất nước. Trong khi đó, ta đã có hơn 9 tháng quý báu chuẩn bị thế trận chiến tranh nhân dân.",
                        "Ngày 12/12/1946 Trung ương Đảng ra Chỉ thị Toàn dân kháng chiến; ngày 18–19/12/1946 Hội nghị Ban Thường vụ TW (tại làng Vạn Phúc, Hà Đông) quyết định phát động kháng chiến toàn quốc và Chủ tịch Hồ Chí Minh ra Lời kêu gọi toàn quốc kháng chiến."
                    ]
                },
                {
                    "heading": "2. Ý nghĩa của quyết định phát động kháng chiến toàn quốc",
                    "points": [
                        "Thể hiện ý chí sắt đá bảo vệ nền độc lập vừa giành được ('thà hy sinh tất cả chứ nhất định không chịu mất nước, nhất định không chịu làm nô lệ').",
                        "Chuyển toàn bộ đất nước từ thế hòa hoãn sang thế chủ động tiến công kìm chân địch ngay từ đầu (tiêu biểu là 60 ngày đêm chiến đấu anh dũng tại Hà Nội với tinh thần 'Quyết tử cho Tổ quốc quyết sinh'), bảo toàn cơ quan đầu não và lực lượng rút lên chiến khu Việt Bắc.",
                        "Bước đầu làm thất bại kế hoạch 'đánh nhanh, thắng nhanh' của thực dân Pháp, mở đầu cuộc kháng chiến trường kỳ toàn thắng."
                    ]
                }
            ],
            "conclusion": [
                "Quyết định phát động Toàn quốc kháng chiến tháng 12/1946 là sự lựa chọn tất yếu, đúng thời điểm khi mọi con đường hòa bình đã bị Pháp cự tuyệt, khẳng định tính chính nghĩa tuyệt đối của cuộc chiến tranh bảo vệ Tổ quốc."
            ]
        },
        "keywords": [
            "Toàn quốc kháng chiến",
            "19/12/1946",
            "tối hậu thư",
            "làng Vạn Phúc",
            "Quyết tử cho Tổ quốc quyết sinh",
            "60 ngày đêm Hà Nội",
            "đánh nhanh thắng nhanh"
        ],
        "rubricChecklist": [
            {"id": "r1", "label": "Nêu rõ hành động bội ước leo thang quân sự và tối hậu thư ngày 18/12/1946 của thực dân Pháp", "weight": 35},
            {"id": "r2", "label": "Phân tích bối cảnh không thể nhân nhượng thêm và sự chủ động chuẩn bị của ta (Vạn Phúc, Lời kêu gọi 19/12)", "weight": 35},
            {"id": "r3", "label": "Làm rõ ý nghĩa (khẳng định ý chí độc lập, giam chân địch 60 ngày đêm, phá âm mưu đánh nhanh thắng nhanh)", "weight": 30}
        ],
        "studentReflection": (
            "Quyết định ngày 19/12/1946 dạy bài học về bản lĩnh bảo vệ giới hạn đỏ (red line): thiện chí hòa bình luôn đi đôi với sự sẵn sàng chiến đấu tự vệ. Trong an ninh mạng KMA, luôn phải có kế hoạch dự phòng (Incident Response Plan) để khi hàng rào phòng thủ mềm bị xâm phạm, hệ thống lập tức chuyển trạng thái bảo vệ lõi dữ liệu."
        ),
        "citation": {
            "chapterSection": "Chương 2, Mục I.2.a",
            "printedPage": "145-149",
            "pdfPage": page_to_pdf(147),
            "pageImages": imgs([146, 147, 148, 149]),
            "keyQuote": "Chúng ta muốn hòa bình, chúng ta phải nhân nhượng. Nhưng chúng ta càng nhân nhượng, thực dân Pháp càng lấn tới, vì chúng quyết tâm cướp nước ta lần nữa!",
            "status": "verified",
        },
    },
    {
        "id": "E24",
        "title": "Phân tích nội dung đường lối kháng chiến chống thực dân Pháp của Đảng (1946–1954) và ý nghĩa giá trị của đường lối đó",
        "chapter": 2,
        "chapterTitle": "Chương 2 (1945 - 1975)",
        "category": "ly-thuyet",
        "sources": [
            {
                "sourceId": "tu-luan-29",
                "sourceName": "Ngân hàng 29 câu Tự luận",
                "originalLabel": "Câu 9",
            },
            {
                "sourceId": "de-cuong-cu",
                "sourceName": "Đề cương tự luận (cũ)",
                "originalLabel": "Câu 7",
            },
        ],
        "outline": {
            "introduction": [
                "Đường lối kháng chiến chống thực dân Pháp (1945–1947) được kết tinh tập trung trong 3 văn kiện lịch sử: Chỉ thị Toàn dân kháng chiến (12/12/1946), Lời kêu gọi toàn quốc kháng chiến (19/12/1946) của Chủ tịch Hồ Chí Minh và tác phẩm 'Kháng chiến nhất định thắng lợi' (8/1947) của Tổng Bí thư Trường Chinh."
            ],
            "body": [
                {
                    "heading": "1. Mục tiêu và tính chất cuộc kháng chiến",
                    "points": [
                        "Mục tiêu: Đánh đổ thực dân Pháp xâm lược, giành nền độc lập, tự do, thống nhất hoàn toàn; vì nền tự do dân chủ và góp phần bảo vệ hòa bình thế giới.",
                        "Tính chất: Là cuộc chiến tranh chính nghĩa của nhân dân, có tính chất giải phóng dân tộc và dân chủ mới."
                    ]
                },
                {
                    "heading": "2. Phương châm cốt lõi: Kháng chiến toàn dân, toàn diện, lâu dài và dựa vào sức mình là chính",
                    "points": [
                        "Kháng chiến toàn dân: Đem toàn bộ sức dân, tài dân, lực dân tham gia đánh giặc ('mỗi người dân là một chiến sĩ, mỗi làng xã là một pháo đài, mỗi đường phố là một mặt trận'), Quân đội nhân dân làm nòng cốt.",
                        "Kháng chiến toàn diện: Đánh địch trên mọi mặt trận (quân sự, chính trị, kinh tế, văn hóa, tư tưởng, ngoại giao), trong đó đấu tranh quân sự, vũ trang giữ vai trò mũi nhọn quyết định.",
                        "Kháng chiến lâu dài: Lấy thời gian làm lực lượng vật chất để vừa tiêu hao địch vừa bồi dưỡng lực lượng ta, từng bước chuyển hóa tương quan từ yếu thành mạnh, đánh bại âm mưu 'đánh nhanh thắng nhanh', đồng thời luôn chớp thời cơ thắng từng bước đi đến thắng lợi cuối cùng.",
                        "Dựa vào sức mình là chính (tự lực cánh sinh): Lấy nội lực dân tộc làm chỗ dựa chủ yếu, giữ vững độc lập tự chủ về đường lối, đồng thời tranh thủ sự ủng hộ, giúp đỡ quốc tế."
                    ]
                },
                {
                    "heading": "3. Ý nghĩa và giá trị lịch sử của đường lối",
                    "points": [
                        "Là ngọn cờ dẫn đường tập hợp, động viên cao độ sức mạnh đại đoàn kết toàn dân tộc trong 9 năm trường kỳ kháng chiến.",
                        "Là nhân tố quan trọng hàng đầu quyết định thắng lợi của cuộc kháng chiến chống Pháp và can thiệp Mỹ (đỉnh cao là Chiến thắng Điện Biên Phủ 1954 và Hiệp định Giơnevơ).",
                        "Làm phong phú thêm lý luận chiến tranh nhân dân Việt Nam và để lại bài học xuyên suốt cho sự nghiệp bảo vệ Tổ quốc ngày nay."
                    ]
                }
            ],
            "conclusion": [
                "Đường lối kháng chiến toàn dân, toàn diện, lâu dài, tự lực cánh sinh là sáng tạo lý luận quân sự - chính trị kiệt xuất của Đảng và Chủ tịch Hồ Chí Minh."
            ]
        },
        "keywords": [
            "Toàn dân kháng chiến",
            "Kháng chiến nhất định thắng lợi",
            "toàn dân",
            "toàn diện",
            "lâu dài",
            "dựa vào sức mình là chính",
            "chiến tranh nhân dân",
            "chính nghĩa"
        ],
        "rubricChecklist": [
            {"id": "r1", "label": "Nêu đúng 3 văn kiện cốt lõi (Chỉ thị 12/12, Lời kêu gọi 19/12, Kháng chiến nhất định thắng lợi)", "weight": 20},
            {"id": "r2", "label": "Trình bày đúng mục tiêu và tính chất chính nghĩa, dân tộc - dân chủ mới", "weight": 15},
            {"id": "r3", "label": "Phân tích sâu sắc 4 trụ cột phương châm: toàn dân, toàn diện, lâu dài, tự lực cánh sinh", "weight": 45},
            {"id": "r4", "label": "Đánh giá được ý nghĩa và giá trị lịch sử của đường lối", "weight": 20}
        ],
        "studentReflection": (
            "Triết lý 'toàn dân, toàn diện, tự lực cánh sinh' hoàn toàn tương đồng với chiến lược 'An ninh mạng toàn dân' hiện đại: bảo mật không chỉ là việc của riêng chuyên gia mà đòi hỏi nhận thức của từng người dùng ('mỗi công dân số là một chiến sĩ'), phòng thủ đa tầng ('toàn diện') và làm chủ công nghệ lõi trong nước ('tự lực cánh sinh')."
        ),
        "citation": {
            "chapterSection": "Chương 2, Mục I.2.a & I.4",
            "printedPage": "149-151, 176-178",
            "pdfPage": page_to_pdf(150),
            "pageImages": imgs([149, 150, 151, 176, 177]),
            "keyQuote": "Nội dung cơ bản của đường lối là: dựa trên sức mạnh toàn dân, tiến hành kháng chiến toàn dân, toàn diện, lâu dài và dựa vào sức mình là chính.",
            "status": "verified",
        },
    },
    {
        "id": "E25",
        "title": "Ai là người chủ động mở chiến dịch Việt Bắc Thu - Đông 1947? Vì sao?",
        "chapter": 2,
        "chapterTitle": "Chương 2 (1945 - 1975)",
        "category": "ly-thuyet",
        "sources": [
            {
                "sourceId": "tu-luan-29",
                "sourceName": "Ngân hàng 29 câu Tự luận",
                "originalLabel": "Câu 10",
            }
        ],
        "outline": {
            "introduction": [
                "Thu - Đông năm 1947 diễn ra cuộc đọ sức chiến lược quy mô lớn đầu tiên giữa quân dân ta và quân đội viễn chinh Pháp tại chiến khu Việt Bắc."
            ],
            "body": [
                {
                    "heading": "1. Khẳng định: Thực dân Pháp là bên chủ động mở cuộc tiến công lên Việt Bắc Thu - Đông 1947",
                    "points": [
                        "Tháng 10/1947, Pháp huy động khoảng 15.000 quân tinh nhuệ gồm lục quân, hải quân và không quân chia làm ba mũi tiến công quy mô lớn lên vùng An toàn khu (ATK) Việt Bắc (trải rộng trên 12 tỉnh, trọng tâm Bắc Kạn, Chợ Mới, Chợ Đồn, đường số 4 và sông Lô – sông Gâm)."
                    ]
                },
                {
                    "heading": "2. Vì sao thực dân Pháp chủ động mở cuộc tiến công này?",
                    "points": [
                        "Nhằm thực hiện âm mưu 'đánh nhanh, thắng nhanh' để kết thúc sớm chiến tranh trước khi mùa đông khắc nghiệt và trước khi lực lượng kháng chiến của ta kịp lớn mạnh.",
                        "Hòng bất ngờ bắt gọn cơ quan đầu não kháng chiến (Chính phủ Hồ Chí Minh, Trung ương Đảng) và tiêu diệt bộ đội chủ lực của ta tập trung tại căn cứ địa Việt Bắc.",
                        "Khóa chặt biên giới Việt – Trung, cô lập căn cứ địa kháng chiến với bên ngoài, từ đó nhanh chóng lập chính quyền bù nhìn toàn quốc."
                    ]
                },
                {
                    "heading": "3. Phản ứng chủ động của ta",
                    "points": [
                        "Ngày 15/10/1947, Ban Thường vụ Trung ương Đảng ra Chỉ thị 'Phải phá tan cuộc tấn công mùa đông của giặc Pháp'.",
                        "Sau 75 ngày đêm chiến đấu (đến 21/12/1947), quân dân ta bẻ gãy hoàn toàn cả 3 mũi tiến công của Pháp, bảo toàn cơ quan đầu não và đánh bại chiến lược 'đánh nhanh, thắng nhanh'."
                    ]
                }
            ],
            "conclusion": [
                "Khác với Chiến dịch Biên giới 1950 (ta chủ động mở), chiến dịch Việt Bắc Thu - Đông 1947 là cuộc phản công thắng lợi của ta đập tan cuộc hành quân chủ động quy mô lớn của thực dân Pháp."
            ]
        },
        "keywords": [
            "thực dân Pháp chủ động",
            "15.000 quân",
            "ATK Việt Bắc",
            "đánh nhanh thắng nhanh",
            "bắt gọn cơ quan đầu não",
            "Chỉ thị 15/10/1947",
            "75 ngày đêm"
        ],
        "rubricChecklist": [
            {"id": "r1", "label": "Trả lời dứt khoát và chính xác: Thực dân Pháp là bên chủ động mở cuộc tiến công Thu-Đông 1947", "weight": 30},
            {"id": "r2", "label": "Nêu quy mô và 3 mũi tiến công của Pháp (nhảy dù Bắc Kạn, đường số 4, sông Lô - sông Gâm)", "weight": 25},
            {"id": "r3", "label": "Giải thích đủ 3 mục tiêu chiến lược của Pháp (đánh nhanh thắng nhanh, diệt đầu não & chủ lực, khóa biên giới)", "weight": 30},
            {"id": "r4", "label": "Nêu ngắn gọn Chỉ thị 15/10/1947 và kết quả ta đánh bại sau 75 ngày đêm", "weight": 15}
        ],
        "studentReflection": (
            "Phân biệt rõ 'chiến dịch ta phản công' (Việt Bắc 1947) và 'chiến dịch ta chủ động tiến công' (Biên giới 1950) giúp nắm chắc bước chuyển thế trận chiến lược. Trong an ninh mạng, khả năng chịu đòn khi bị tập kích bất ngờ vào hệ thống đầu não (Việt Bắc 1947) là điều kiện tiên quyết trước khi phản công giành lại quyền chủ động."
        ),
        "citation": {
            "chapterSection": "Chương 2, Mục I.2.b",
            "printedPage": "153-154",
            "pdfPage": page_to_pdf(153),
            "pageImages": imgs([153, 154]),
            "keyQuote": "Để đối phó với cuộc tấn công của địch lên Việt Bắc, ngày 15/10/1947, Ban Thường vụ Trung ương Đảng đã ra Chỉ thị Phải phá tan cuộc tấn công mùa đông của giặc Pháp.",
            "status": "verified",
        },
    },
    {
        "id": "E26",
        "title": "Phân tích những nét đặc sắc của nghệ thuật chiến đấu trong chiến dịch Việt Bắc Thu - Đông 1947",
        "chapter": 2,
        "chapterTitle": "Chương 2 (1945 - 1975)",
        "category": "ly-thuyet",
        "sources": [
            {
                "sourceId": "tu-luan-29",
                "sourceName": "Ngân hàng 29 câu Tự luận",
                "originalLabel": "Câu 11",
            }
        ],
        "outline": {
            "introduction": [
                "Chiến dịch phản công Việt Bắc Thu - Đông 1947 (7/10 – 21/12/1947) không chỉ bảo vệ thành công cơ quan đầu não kháng chiến mà còn đánh dấu bước trưởng thành vượt bậc về nghệ thuật quân sự chiến tranh nhân dân của Đảng và Quân đội ta."
            ],
            "body": [
                {
                    "heading": "1. Chỉ đạo chiến lược sắc bén: 'Lấy yếu đánh mạnh', khoét sâu chỗ yếu của địch",
                    "points": [
                        "Chỉ thị ngày 15/10/1947 'Phải phá tan cuộc tấn công mùa đông của giặc Pháp' đã vạch trúng điểm yếu của địch: lực lượng Pháp dù tinh nhuệ nhưng bị dàn mỏng trên địa hình rừng núi hiểm trở, hậu cần tiếp tế kéo dài dễ bị cắt đứt.",
                        "Chủ trương không đánh dàn hàng ngang mà lấy đại đội độc lập, tiểu đoàn tập trung phối hợp du kích bám đánh từng bước."
                    ]
                },
                {
                    "heading": "2. Nghệ thuật bao vây, chia cắt trên cả đường bộ, đường sông và đường không",
                    "points": [
                        "Thực hiện phương châm chặt đứt giao thông, bao vây không để 3 mũi tiến công của địch tiếp tế, liên lạc tiếp ứng cho nhau.",
                        "Đánh địch đồng loạt trên các hướng chính diện: phục kích tiêu diệt địch trên đường số 4 (Đèo Bông Lau...), bắn chìm tàu chiến trên sông Lô (Đoan Hùng, Khe Lau), vây đánh quân nhảy dù tại Chợ Mới, Chợ Đồn, Bắc Kạn."
                    ]
                },
                {
                    "heading": "3. Phối hợp chặt chẽ giữa chiến trường chính và vùng sau lưng địch",
                    "points": [
                        "Phát động mạnh mẽ chiến tranh du kích ở đồng bằng Bắc Bộ và Trung Bộ để kìm chân, phân tán lực lượng Pháp, kết hợp diệt tề trừ gian ngay trong vùng tạm chiếm.",
                        "Kết hợp chiến tranh nhân dân 'vườn không, nhà trống' khiến quân Pháp rơi vào thế cô lập, đói khát, buộc phải rút chạy sau 75 ngày đêm."
                    ]
                }
            ],
            "conclusion": [
                "Nghệ thuật tác chiến linh hoạt trong Việt Bắc Thu - Đông 1947 đã bẻ gãy gọng kìm 'đánh nhanh, thắng nhanh' của Pháp, buộc Pháp phải chuyển sang đánh kéo dài — điều mà thực dân Pháp rất bất lợi."
            ]
        },
        "keywords": [
            "Chỉ thị 15/10/1947",
            "khoét sâu chỗ yếu",
            "chặt đứt giao thông",
            "đường bộ và đường sông",
            "sông Lô",
            "đường số 4",
            "phối hợp chính diện và sau lưng địch",
            "chiến tranh nhân dân"
        ],
        "rubricChecklist": [
            {"id": "r1", "label": "Nêu được chỉ đạo sắc bén tại Chỉ thị 15/10/1947 (phát hiện thế yếu dàn mỏng, lệ thuộc tiếp tế của Pháp)", "weight": 30},
            {"id": "r2", "label": "Phân tích nghệ thuật bao vây chia cắt, đánh giao thông đường bộ (đường 4) và đường sông (sông Lô)", "weight": 35},
            {"id": "r3", "label": "Làm rõ sự phối hợp giữa chiến trường chính Việt Bắc với chiến tranh du kích vùng sau lưng địch", "weight": 25},
            {"id": "r4", "label": "Tổng kết ý nghĩa nghệ thuật quân sự làm phá sản 'đánh nhanh thắng nhanh'", "weight": 10}
        ],
        "studentReflection": (
            "Chiến thuật chia cắt liên lạc, đánh vào tuyến tiếp tế (logistics) và phối hợp đa mặt trận ở Việt Bắc 1947 có nét tương đồng thú vị với nguyên lý phòng thủ chiều sâu (Defense in Depth) và cô lập phân vùng mạng (Network Segmentation) trong an ninh thông tin: chặn đứng luồng tiếp ứng của kẻ xâm nhập giữa các phân hệ để vô hiệu hóa cuộc tấn công."
        ),
        "citation": {
            "chapterSection": "Chương 2, Mục I.2.b",
            "printedPage": "153-155",
            "pdfPage": page_to_pdf(154),
            "pageImages": imgs([153, 154, 155]),
            "keyQuote": "Phát động mạnh mẽ cuộc chiến tranh du kích ở đồng bằng Bắc Bộ và Trung Bộ; chặt đứt giao thông, bao vây không để địch tiếp tế, liên lạc tiếp ứng cho nhau; tổ chức cuộc chiến tranh nhân dân, đồng loạt tấn công đánh địch trên tất cả các hướng tiến công của chúng cả đường bộ và đường sông.",
            "status": "verified",
        },
    },
    {
        "id": "E27",
        "title": "Vì sao đế quốc Mỹ không trực tiếp can thiệp sâu vào Việt Nam ngay từ năm 1945 mà phải đợi đến năm 1950?",
        "chapter": 2,
        "chapterTitle": "Chương 2 (1945 - 1975)",
        "category": "ly-thuyet",
        "sources": [
            {
                "sourceId": "tu-luan-29",
                "sourceName": "Ngân hàng 29 câu Tự luận",
                "originalLabel": "Câu 16",
            }
        ],
        "outline": {
            "introduction": [
                "Ngay sau Cách mạng Tháng Tám 1945, Mỹ đứng sau ủng hộ Pháp tái xâm lược Đông Dương (nhưng chưa can thiệp quân sự trực tiếp). Bước sang năm 1950, Mỹ mới bắt đầu can thiệp sâu và viện trợ ồ ạt cho Pháp tại chiến trường Việt Nam."
            ],
            "body": [
                {
                    "heading": "1. Giai đoạn 1945–1949: Mỹ ưu tiên chiến lược toàn cầu ở châu Âu và Trung Quốc",
                    "points": [
                        "Tại Hội nghị Ianta (2/1945) và sau khi Truman lên cầm quyền, Mỹ cam kết không cản trở Pháp khôi phục thuộc địa Đông Dương nhằm lôi kéo Pháp vào liên minh chống Liên Xô ở Tây Âu.",
                        "Giai đoạn 1945–1949, trọng tâm chiến lược của Mỹ là tái thiết Tây Âu (Kế hoạch Marshall), kiềm chế Liên Xô ở châu Âu và dồn viện trợ cho Tưởng Giới Thạch trong Nội chiến Trung Quốc (1946–1949).",
                        "Mặt khác, Mỹ tin tưởng thực dân Pháp đủ sức tự bình định Đông Dương và chưa muốn trực tiếp sa lầy."
                    ]
                },
                {
                    "heading": "2. Bước ngoặt năm 1949–1950 khiến Mỹ can thiệp trực tiếp vào Việt Nam",
                    "points": [
                        "Ngày 1/10/1949, nước Cộng hòa nhân dân Trung Hoa ra đời làm thay đổi căn bản cục diện châu Á; đầu năm 1950 Trung Quốc, Liên Xô và các nước XHCN đặt quan hệ ngoại giao với Việt Nam Dân chủ Cộng hòa.",
                        "Chiến tranh lạnh lan rộng sang châu Á (đặc biệt khi Chiến tranh Triều Tiên bùng nổ 6/1950), Mỹ lo ngại 'hiệu ứng Domino' nên quyết tâm biến Đông Dương thành tiền đồn ngăn chặn chủ nghĩa cộng sản.",
                        "Thực dân Pháp ngày càng suy yếu, sa lầy ở Đông Dương phải cầu viện Mỹ. Từ đầu 1950, Mỹ ký hiệp định viện trợ quân sự cho Pháp - Bảo Đại, cử phái đoàn quân sự và đưa tàu chiến tới cảng Sài Gòn (19/3/1950, dẫn tới cuộc biểu tình chống Mỹ của hơn 500.000 người dân Sài Gòn)."
                    ]
                }
            ],
            "conclusion": [
                "Từ năm 1950, cuộc kháng chiến của nhân dân ta không chỉ chống thực dân Pháp mà còn trực tiếp đánh bại âm mưu can thiệp từng bước của đế quốc Mỹ."
            ]
        },
        "keywords": [
            "Ianta 1945",
            "Truman",
            "châu Âu và Trung Quốc",
            "Cộng hòa nhân dân Trung Hoa 1949",
            "Chiến tranh lạnh",
            "ngăn chặn chủ nghĩa cộng sản",
            "viện trợ Pháp 1950",
            "19/3/1950"
        ],
        "rubricChecklist": [
            {"id": "r1", "label": "Giải thích thái độ của Mỹ 1945-1949: thỏa hiệp với Pháp tại Ianta, ưu tiên Tây Âu (Marshall) & Trung Quốc", "weight": 35},
            {"id": "r2", "label": "Phân tích biến động 1949-1950: CHND Trung Hoa ra đời, phe XHCN công nhận VNDCCH, Chiến tranh Lạnh sang châu Á", "weight": 35},
            {"id": "r3", "label": "Nêu sự sa lầy của Pháp buộc phải dựa vào Mỹ và sự kiện Mỹ đưa tàu chiến/viện trợ từ 1950", "weight": 30}
        ],
        "studentReflection": (
            "Sự thay đổi thái độ của Mỹ từ 1945 sang 1950 cho thấy cục diện địa chính trị luôn vận động theo lợi ích chiến lược của các cường quốc. Sinh viên KMA cần hiểu sâu bối cảnh quốc tế để giữ vững tinh thần độc lập, tự chủ của đất nước trong hội nhập công nghệ và an ninh mạng."
        ),
        "citation": {
            "chapterSection": "Chương 1, Mục II.3.c & Chương 2, Mục I.2.b",
            "printedPage": "110, 155-158, 161",
            "pdfPage": page_to_pdf(158),
            "pageImages": imgs([110, 155, 156, 158, 161]),
            "keyQuote": "Mỹ ngày càng can thiệp sâu vào chiến tranh ở Việt Nam và Đông Dương để tìm cơ hội thay thế Pháp... Ngày 19/3/1950, hơn 500.000 người dân Sài Gòn biểu tình chống Mỹ khi Mỹ đưa tàu chiến tới cảng Sài Gòn.",
            "status": "verified",
        },
    },
    {
        "id": "E28",
        "title": "Vì sao Đảng ta quyết định chủ động mở Chiến dịch Biên giới thu - đông năm 1950?",
        "chapter": 2,
        "chapterTitle": "Chương 2 (1945 - 1975)",
        "category": "ly-thuyet",
        "sources": [
            {
                "sourceId": "tu-luan-29",
                "sourceName": "Ngân hàng 29 câu Tự luận",
                "originalLabel": "Câu 17",
            }
        ],
        "outline": {
            "introduction": [
                "Tháng 6/1950, Ban Thường vụ Trung ương Đảng quyết định mở Chiến dịch Biên giới thu - đông 1950 (16/9 – 17/10/1950) tiến công địch dọc tuyến biên giới Việt – Trung từ Cao Bằng đến Đình Lập."
            ],
            "body": [
                {
                    "heading": "1. Bối cảnh và âm mưu mới của địch (Kế hoạch Rơve)",
                    "points": [
                        "Từ giữa 1949, tướng Pháp Rơve (Revers) đề ra kế hoạch mở rộng chiếm đóng đồng bằng, trung du Bắc Bộ và tăng cường phòng thủ Đường số 4 nhằm phong tỏa, khóa chặt biên giới Việt – Trung, cô lập căn cứ địa Việt Bắc với Trung Quốc và phe XHCN.",
                        "Mỹ bắt đầu can thiệp sâu, viện trợ cho Pháp và chính quyền Bảo Đại hòng xoay chuyển cục diện."
                    ]
                },
                {
                    "heading": "2. Điều kiện thuận lợi và mục đích chiến lược của ta",
                    "points": [
                        "Thuận lợi quốc tế: Cách mạng Trung Quốc thắng lợi (1/10/1949); đầu năm 1950 Trung Quốc, Liên Xô và các nước XHCN công nhận, đặt quan hệ ngoại giao và ủng hộ Việt Nam Dân chủ Cộng hòa.",
                        "Thực lực trong nước: Sau 3 năm kháng chiến, lực lượng ba thứ quân (đặc biệt bộ đội chủ lực có các đại đoàn 304, 308) đã trưởng thành vượt bậc, vượt qua quân cơ động chiến lược của Pháp ở Bắc Bộ.",
                        "Ba mục tiêu chiến dịch: (1) Tiêu diệt một bộ phận quan trọng sinh lực địch; (2) Giải phóng biên giới, mở rộng và củng cố căn cứ địa Việt Bắc; (3) Phá thế bị bao vây, khai thông hành lang liên lạc quốc tế với Trung Quốc, Liên Xô và các nước XHCN."
                    ]
                }
            ],
            "conclusion": [
                "Chiến dịch Biên giới 1950 là chiến dịch tiến công quy mô lớn đầu tiên do quân ta chủ động mở, do Chủ tịch Hồ Chí Minh trực tiếp đi thị sát và chỉ đạo.",
                "Thắng lợi của chiến dịch đã 'kết thúc thời kỳ chiến đấu trong vòng vây', mở ra bước ngoặt đưa cuộc kháng chiến sang giai đoạn giữ quyền chủ động chiến lược trên chiến trường chính."
            ]
        },
        "keywords": [
            "Chiến dịch Biên giới 1950",
            "Kế hoạch Rơve",
            "khóa chặt biên giới Việt - Trung",
            "kết thúc thời kỳ trong vòng vây",
            "chủ động tiến công",
            "Cao Bằng - Đình Lập",
            "Hồ Chí Minh trực tiếp chỉ đạo"
        ],
        "rubricChecklist": [
            {"id": "r1", "label": "Nêu âm mưu Kế hoạch Rơve của Pháp (khóa chặt biên giới Việt-Trung, cô lập Việt Bắc)", "weight": 25},
            {"id": "r2", "label": "Phân tích điều kiện chín muồi quốc tế (1949-1950) và sự lớn mạnh của quân đội ta", "weight": 25},
            {"id": "r3", "label": "Trình bày đúng 3 mục tiêu của chiến dịch (diệt sinh lực, mở rộng Việt Bắc, khai thông liên lạc quốc tế)", "weight": 35},
            {"id": "r4", "label": "Nêu ý nghĩa: chiến dịch chủ động lớn đầu tiên, kết thúc thời kỳ chiến đấu trong vòng vây", "weight": 15}
        ],
        "studentReflection": (
            "Chiến dịch Biên giới 1950 minh họa bước chuyển từ 'phòng ngự bị động' sang 'chủ động phá vỡ thế bao vây'. Trong an toàn thông tin, chỉ phòng thủ thụ động là chưa đủ; cần chủ động săn tìm mối đe dọa (Threat Hunting) và mở rộng kết nối chia sẻ thông tin an ninh mạng quốc tế để không rơi vào thế cô lập."
        ),
        "citation": {
            "chapterSection": "Chương 2, Mục I.2.b",
            "printedPage": "159-160",
            "pdfPage": page_to_pdf(159),
            "pageImages": imgs([159, 160]),
            "keyQuote": "Đây là chiến dịch quân sự lớn, quan trọng đầu tiên do quân ta chủ động tấn công... giành được thắng lợi to lớn, 'đạt được mục tiêu diệt địch, kết thúc thời kỳ chiến đấu trong vòng vây'.",
            "status": "verified",
        },
    },
    {
        "id": "E29",
        "title": "Hệ thống hóa các chiến dịch lớn trong thời kỳ kháng chiến chống thực dân Pháp (1946–1954)",
        "chapter": 2,
        "chapterTitle": "Chương 2 (1945 - 1975)",
        "category": "ly-thuyet",
        "sources": [
            {
                "sourceId": "de-cuong-cu",
                "sourceName": "Đề cương tự luận (cũ)",
                "originalLabel": "Câu 8",
            }
        ],
        "outline": {
            "introduction": [
                "Trong 9 năm kháng chiến chống thực dân Pháp (1946–1954), dưới sự lãnh đạo của Đảng và Chủ tịch Hồ Chí Minh, quân dân ta đã tiến hành thắng lợi nhiều chiến dịch quân sự tiêu biểu, chuyển dần từ thế giữ gìn lực lượng sang phản công và tổng tiến công chiến lược."
            ],
            "body": [
                {
                    "heading": "1. Giai đoạn phòng ngự, phản công và giành quyền chủ động (1946–1950)",
                    "points": [
                        "Cuộc chiến đấu ở các đô thị Bắc vĩ tuyến 16 (12/1946 – 2/1947), tiêu biểu là 60 ngày đêm ở Thủ đô Hà Nội: giam chân địch, bảo toàn cơ quan đầu não và lực lượng lên Việt Bắc.",
                        "Chiến dịch Việt Bắc Thu - Đông (7/10 – 21/12/1947): Chiến dịch phản công lớn đầu tiên, đánh bại 15.000 quân Pháp, làm phá sản hoàn toàn âm mưu 'đánh nhanh, thắng nhanh'.",
                        "Các chiến dịch nhỏ và vừa năm 1949: Chiến dịch Sông Lô, Sông Thao, Cầu Kè - Trà Vinh... làm tiêu hao địch và phát triển chiến tranh du kích.",
                        "Chiến dịch Biên giới Thu - Đông (16/9 – 17/10/1950): Chiến dịch tiến công quy mô lớn đầu tiên ta chủ động mở, giải phóng dải biên giới Cao Bằng – Đình Lập, kết thúc thời kỳ chiến đấu trong vòng vây, giành quyền chủ động trên chiến trường chính Bắc Bộ."
                    ]
                },
                {
                    "heading": "2. Giai đoạn đẩy mạnh tiến công và tổng tiến công quyết định (1951–1954)",
                    "points": [
                        "Các chiến dịch tiến công ở trung du, đồng bằng Bắc Bộ, Chiến dịch Hòa Bình (12/1951) và Chiến dịch Tây Bắc Thu - Đông (10–12/1952): giải phóng vùng rộng lớn Tây Bắc, phá âm mưu lập 'xứ Thái tự trị'.",
                        "Cuộc Tiến công chiến lược Đông Xuân 1953–1954: phối hợp nhiều hướng chiến lược (Lai Châu, Trung-Hạ Lào, Tây Nguyên, Thượng Lào) buộc quân Pháp phân tán lực lượng, phá vỡ Kế hoạch Nava.",
                        "Chiến dịch lịch sử Điện Biên Phủ (13/3 – 7/5/1954): Trải qua 56 ngày đêm với 3 đợt tiến công theo phương châm 'đánh chắc, tiến chắc', tiêu diệt và bắt sống toàn bộ tập đoàn cứ điểm Điện Biên Phủ (tướng Đờ Cátơri), kết thúc thắng lợi cuộc kháng chiến chống Pháp."
                    ]
                }
            ],
            "conclusion": [
                "Chuỗi chiến dịch từ 1946 đến 1954 phản ánh quy luật phát triển tất yếu của chiến tranh nhân dân: đi từ chiến đấu phòng ngự giữ lực lượng, phản công cục bộ, chủ động tiến công từng bước đến trận quyết chiến chiến lược Điện Biên Phủ."
            ]
        },
        "keywords": [
            "60 ngày đêm Hà Nội",
            "Việt Bắc Thu - Đông 1947",
            "Biên giới 1950",
            "Hòa Bình 1951",
            "Tây Bắc 1952",
            "Đông Xuân 1953 - 1954",
            "Điện Biên Phủ 7/5/1954",
            "đánh chắc tiến chắc"
        ],
        "rubricChecklist": [
            {"id": "r1", "label": "Nêu được mở đầu 60 ngày đêm đô thị (1946-1947) và Chiến dịch phản công Việt Bắc (1947)", "weight": 25},
            {"id": "r2", "label": "Trình bày bước ngoặt Chiến dịch Biên giới (1950) giành quyền chủ động chiến trường Bắc Bộ", "weight": 25},
            {"id": "r3", "label": "Nêu các chiến dịch 1951-1953 (Hòa Bình, Tây Bắc, Đông Xuân 1953-1954)", "weight": 20},
            {"id": "r4", "label": "Phân tích đỉnh cao Chiến dịch Điện Biên Phủ (13/3 - 7/5/1954) và ý nghĩa kết thúc kháng chiến", "weight": 30}
        ],
        "studentReflection": (
            "Tiến trình các chiến dịch 1946–1954 thể hiện tư duy leo thang năng lực từng bước vững chắc ('thắng từng bước tiến lên giành thắng lợi quyết định'). Sinh viên KMA khi chinh phục các chứng chỉ hoặc giải quyết bài toán kỹ thuật lớn cũng cần lộ trình từng bước từ phòng thủ cơ bản đến làm chủ kiến trúc hệ thống phức tạp."
        ),
        "citation": {
            "chapterSection": "Chương 2, Mục I.2–3",
            "printedPage": "148-172",
            "pdfPage": page_to_pdf(172),
            "pageImages": imgs([148, 154, 160, 165, 170, 172]),
            "keyQuote": "Chiến dịch Điện Biên Phủ kết thúc đã đưa cuộc tiến công chiến lược Đông Xuân 1953 - 1954 và cuộc kháng chiến của dân tộc Việt Nam chống thực dân Pháp xâm lược đến thắng lợi vẻ vang.",
            "status": "verified",
        },
    },
    {
        "id": "E30",
        "title": "Vì sao Hiệp định Giơnevơ (7/1954) lấy vĩ tuyến 17 (sông Bến Hải - cầu Hiền Lương) làm giới tuyến tạm thời chia hai miền?",
        "chapter": 2,
        "chapterTitle": "Chương 2 (1945 - 1975)",
        "category": "ly-thuyet",
        "sources": [
            {
                "sourceId": "tu-luan-29",
                "sourceName": "Ngân hàng 29 câu Tự luận",
                "originalLabel": "Câu 28",
            }
        ],
        "outline": {
            "introduction": [
                "Ngày 21/7/1954, Hiệp định đình chỉ chiến sự ở Việt Nam được ký kết tại Hội nghị Giơnevơ, quy định lấy vĩ tuyến 17 (dọc sông Bến Hải, Quảng Trị) làm giới tuyến quân sự tạm thời để tập kết, chuyển quân giữa hai bên."
            ],
            "body": [
                {
                    "heading": "1. Kết quả đấu tranh và thỏa hiệp dựa trên tương quan lực lượng thực tế tại Hội nghị Giơnevơ",
                    "points": [
                        "Tại Hội nghị Giơnevơ (5–7/1954), phía Việt Nam Dân chủ Cộng hòa ban đầu đấu tranh đề nghị lấy vĩ tuyến 13 hoặc 14, còn phía Pháp đòi vĩ tuyến 18 (thậm chí muốn cắt sâu hơn).",
                        "Do bối cảnh quốc tế phức tạp (sức ép thỏa hiệp của các nước lớn tham dự hội nghị như Pháp, Anh, Mỹ, Liên Xô, Trung Quốc trong khi ta tuy thắng lớn ở Điện Biên Phủ nhưng Pháp vẫn còn lực lượng lớn ở miền Nam và đồng bằng), hai bên đi đến thỏa hiệp chọn vĩ tuyến 17 làm giới tuyến quân sự tạm thời."
                    ]
                },
                {
                    "heading": "2. Bản chất pháp lý: Chỉ là giới tuyến quân sự tạm thời, không phải biên giới quốc gia",
                    "points": [
                        "Bản Tuyên bố cuối cùng của Hội nghị Giơnevơ khẳng định rõ cam kết tôn trọng độc lập, chủ quyền, thống nhất và toàn vẹn lãnh thổ của Việt Nam.",
                        "Vĩ tuyến 17 chỉ nhằm phân vùng tập kết quân đội hai bên sau ngừng bắn và dự kiến sẽ xóa bỏ sau cuộc Tổng tuyển cử tự do thống nhất đất nước vào tháng 7/1956.",
                        "Tuy nhiên sau đó, Mỹ và chính quyền Ngô Đình Diệm đã phá hoại Hiệp định, từ chối tổng tuyển cử và ngang ngược tuyên bố 'Biên giới Hoa Kỳ kéo dài đến vĩ tuyến 17' (13/5/1957), âm mưu chia cắt lâu dài đất nước ta."
                    ]
                }
            ],
            "conclusion": [
                "Việc chọn vĩ tuyến 17 phản ánh cục diện so sánh lực lượng và sự chi phối của các nước lớn năm 1954; đó chỉ là giới tuyến tạm thời về quân sự chứ tuyệt đối không chia cắt được chủ quyền thống nhất thiêng liêng của dân tộc Việt Nam."
            ]
        },
        "keywords": [
            "vĩ tuyến 17",
            "Hiệp định Giơnevơ",
            "giới tuyến quân sự tạm thời",
            "tương quan lực lượng",
            "sức ép nước lớn",
            "tổng tuyển cử 1956",
            "Mỹ - Diệm phá hoại"
        ],
        "rubricChecklist": [
            {"id": "r1", "label": "Giải thích được quá trình đàm phán thỏa hiệp tại Giơnevơ dựa trên tương quan lực lượng và tác động của các nước lớn", "weight": 40},
            {"id": "r2", "label": "Khẳng định đúng bản chất pháp lý: vĩ tuyến 17 chỉ là giới tuyến quân sự tạm thời (chờ tổng tuyển cử 7/1956), không phải biên giới chính trị", "weight": 40},
            {"id": "r3", "label": "Chỉ rõ âm mưu của Mỹ - Diệm phá hoại Hiệp định, biến giới tuyến tạm thời thành chia cắt lâu dài", "weight": 20}
        ],
        "studentReflection": (
            "Hiểu đúng bản chất pháp lý của vĩ tuyến 17 theo Tuyên bố cuối cùng Giơnevơ 1954 giúp sinh viên KMA có căn cứ lịch sử – pháp lý sắc bén để phản bác các luận điệu xuyên tạc chủ quyền, thống nhất lãnh thổ của Việt Nam trên không gian mạng."
        ),
        "citation": {
            "chapterSection": "Chương 2, Mục I.3.c & II.1.a",
            "printedPage": "173-175, 187-188",
            "pdfPage": page_to_pdf(174),
            "pageImages": imgs([174, 175, 187, 188]),
            "keyQuote": "Bản Tuyên bố nêu rõ: Pháp và các nước tham dự Hội nghị long trọng cam kết tôn trọng các quyền dân tộc cơ bản của Việt Nam, Lào, Campuchia là độc lập, chủ quyền, thống nhất và toàn vẹn lãnh thổ... Ngày 13/5/1957, Ngô Đình Diệm thăm Mỹ và tuyên bố: 'Biên giới Hoa Kỳ kéo dài đến vĩ tuyến 17', đó là hành động bán nước trắng trợn.",
            "status": "verified",
        },
    },
    {
        "id": "E31",
        "title": "Phân tích mối quan hệ giữa cách mạng hai miền Nam – Bắc sau Hiệp định Giơnevơ 1954. Tại sao nói cách mạng ở miền Bắc có vai trò quyết định nhất đối với toàn bộ sự phát triển của cách mạng Việt Nam?",
        "chapter": 2,
        "chapterTitle": "Chương 2 (1945 - 1975)",
        "category": "ly-thuyet",
        "congressTags": ["DH-III"],
        "sources": [
            {
                "sourceId": "tu-luan-29",
                "sourceName": "Ngân hàng 29 câu Tự luận",
                "originalLabel": "Câu 12",
            }
        ],
        "outline": {
            "introduction": [
                "Sau Hiệp định Giơnevơ (7/1954), đất nước tạm thời bị chia cắt làm hai miền với hai chế độ chính trị – xã hội khác nhau: miền Bắc hoàn toàn giải phóng đi lên CNXH; miền Nam trở thành thuộc địa kiểu mới của đế quốc Mỹ.",
                "Đại hội III của Đảng (9/1960) đã hoạch định xuất sắc đường lối tiến hành đồng thời hai chiến lược cách mạng ở hai miền và xác định rõ mối quan hệ biện chứng giữa chúng."
            ],
            "body": [
                {
                    "heading": "1. Mối quan hệ gắn bó mật thiết giữa cách mạng hai miền Nam – Bắc",
                    "points": [
                        "Hai miền tiến hành hai chiến lược cách mạng khác nhau (miền Bắc: cách mạng XHCN; miền Nam: cách mạng dân tộc dân chủ nhân dân), có mục tiêu cụ thể riêng nhưng cùng hướng về một mục tiêu chiến lược chung: giải phóng miền Nam, hòa bình, thống nhất Tổ quốc.",
                        "Hai nhiệm vụ chiến lược có mối quan hệ tác động qua lại, hỗ trợ lẫn nhau chặt chẽ: miền Bắc là hậu phương lớn vững chắc chi viện sức người, sức của; miền Nam là tiền tuyến lớn trực tiếp đánh bại lực lượng xâm lược của Mỹ – ngụy, góp phần bảo vệ miền Bắc."
                    ]
                },
                {
                    "heading": "2. Vì sao cách mạng XHCN ở miền Bắc giữ vai trò 'quyết định nhất'?",
                    "points": [
                        "Miền Bắc xây dựng tiềm lực kinh tế, chính trị, quốc phòng vững mạnh để làm căn cứ địa chung của cả nước.",
                        "Miền Bắc trực tiếp làm nhiệm vụ hậu phương lớn chi viện sức người, vũ khí, lương thực cho chiến trường miền Nam (đảm bảo 80% bộ đội chủ lực, 70% vũ khí và lương thực, 65% thực phẩm cho miền Nam theo Giáo trình 2021, tr. 223) và chi viện quốc tế cho Lào, Campuchia.",
                        "Miền Bắc chuẩn bị mô hình và cơ sở vật chất cho cả nước cùng đi lên CNXH sau khi thống nhất; đồng thời trực tiếp đánh thắng hai cuộc chiến tranh phá hoại bằng không quân, hải quân của Mỹ (lập nên 'Điện Biên Phủ trên không' 12/1972)."
                    ]
                },
                {
                    "heading": "3. Vai trò của cách mạng miền Nam (Phân biệt để tránh nhầm lẫn)",
                    "points": [
                        "Cách mạng dân tộc dân chủ nhân dân ở miền Nam giữ vai trò 'quyết định trực tiếp' đối với sự nghiệp giải phóng miền Nam khỏi ách thống trị của đế quốc Mỹ và tay sai."
                    ]
                }
            ],
            "conclusion": [
                "Sự kết hợp giữa vai trò 'quyết định nhất' của miền Bắc và 'quyết định trực tiếp' của miền Nam là nét sáng tạo độc đáo của Đảng tại Đại hội III (1960), tạo nên sức mạnh tổng hợp làm nên Đại thắng mùa Xuân 1975."
            ]
        },
        "keywords": [
            "hai chiến lược cách mạng",
            "Đại hội III 9/1960",
            "miền Bắc quyết định nhất",
            "miền Nam quyết định trực tiếp",
            "hậu phương lớn",
            "tiền tuyến lớn",
            "thống nhất đất nước"
        ],
        "rubricChecklist": [
            {"id": "r1", "label": "Nêu đúng bối cảnh đất nước chia 2 miền sau 1954 và chủ trương Đại hội III (9/1960)", "weight": 20},
            {"id": "r2", "label": "Phân tích mối quan hệ thống nhất, tác động qua lại giữa 2 chiến lược hướng tới mục tiêu chung", "weight": 25},
            {"id": "r3", "label": "Giải thích sâu sắc 3 lý do miền Bắc giữ vai trò 'quyết định nhất' (căn cứ địa, chi viện hậu phương, chuẩn bị tương lai XHCN)", "weight": 40},
            {"id": "r4", "label": "Phân biệt chính xác vai trò 'quyết định trực tiếp' của cách mạng miền Nam", "weight": 15}
        ],
        "studentReflection": (
            "Bài học phối hợp 'hậu phương - tiền tuyến' từ Đại hội III cho thấy không có thắng lợi nào ở tuyến đầu mà thiếu nền tảng hậu phương vững chắc. Trong bảo mật và phát triển công nghệ tại KMA, lực lượng nghiên cứu nền tảng (crypto, nghiên cứu lỗ hổng, đào tạo nhân lực) chính là 'hậu phương' quyết định sức bền cho đội ngũ ứng cứu trực tiếp ở tuyến đầu."
        ),
        "citation": {
            "chapterSection": "Chương 2, Mục II.1.b & II.2.c",
            "printedPage": "193-195, 223",
            "pdfPage": page_to_pdf(194),
            "pageImages": imgs([193, 194, 195, 223]),
            "keyQuote": "Cách mạng xã hội chủ nghĩa ở miền Bắc có nhiệm vụ xây dựng tiềm lực và bảo vệ căn cứ địa của cả nước, hậu thuẫn cho cách mạng miền Nam, chuẩn bị cho cả nước đi lên chủ nghĩa xã hội về sau, nên giữ vai trò quyết định nhất đối với sự phát triển của toàn bộ cách mạng Việt Nam.",
            "status": "verified",
        },
    },
    {
        "id": "E32",
        "title": "Phong trào Đồng khởi (1959–1960) diễn ra trong hoàn cảnh lịch sử nào? Tại sao nói Đồng khởi thắng lợi đã đánh dấu bước phát triển nhảy vọt của cách mạng miền Nam?",
        "chapter": 2,
        "chapterTitle": "Chương 2 (1945 - 1975)",
        "category": "ly-thuyet",
        "sources": [
            {
                "sourceId": "tu-luan-29",
                "sourceName": "Ngân hàng 29 câu Tự luận",
                "originalLabel": "Câu 13",
            }
        ],
        "outline": {
            "introduction": [
                "Cuối những năm 1950, trước sự khủng bố tàn bạo của chế độ Mỹ – Diệm, Đảng ban hành Nghị quyết Trung ương 15 (1/1959) mở đường cho phong trào Đồng khởi bùng nổ đầu năm 1960 tại Bến Tre và lan rộng khắp miền Nam."
            ],
            "body": [
                {
                    "heading": "1. Hoàn cảnh lịch sử dẫn tới phong trào Đồng khởi (1959–1960)",
                    "points": [
                        "Mỹ – Diệm phá hoại Hiệp định Giơnevơ, từ chối tổng tuyển cử, ráo riết thực hiện quốc sách 'tố cộng, diệt cộng', lập khu trù mật, khu dinh điền; ban hành Luật 10/59 (5/1959) đặt miền Nam trong tình trạng chiến tranh, lê máy chém giết hại hàng chục vạn cán bộ và người yêu nước.",
                        "Mâu thuẫn giữa nhân dân miền Nam với chế độ Mỹ – Diệm trở nên cực kỳ gay gắt; đấu tranh chính trị hòa bình đơn thuần không thể tự vệ được nữa.",
                        "Tháng 1/1959, Hội nghị Trung ương 15 (mở rộng) ra nghị quyết lịch sử: sử dụng bạo lực cách mạng (kết hợp lực lượng chính trị và vũ trang) tiến tới khởi nghĩa vũ trang giành chính quyền; mở đường 559 chi viện miền Nam."
                    ]
                },
                {
                    "heading": "2. Vì sao thắng lợi của Đồng khởi đánh dấu bước phát triển nhảy vọt của cách mạng miền Nam?",
                    "points": [
                        "Từ khởi nghĩa ở huyện Mỏ Cày (Bến Tre, 17/1/1960 do đồng chí Nguyễn Thị Định lãnh đạo), phong trào lan rộng khắp Nam Bộ, Tây Nguyên, Trung Bộ, làm tan rã từng mảng lớn hệ thống kìm kẹp của địch (1.383/2.627 xã lập chính quyền tự quản).",
                        "Làm phá sản chiến lược 'Chiến tranh đơn phương' của Mỹ và chính quyền Ngô Đình Diệm, mở ra vùng giải phóng rộng lớn.",
                        "Dẫn tới sự ra đời của Mặt trận Dân tộc giải phóng miền Nam Việt Nam (20/12/1960, do Luật sư Nguyễn Hữu Thọ làm Chủ tịch) — tập hợp khối đại đoàn kết toàn dân miền Nam.",
                        "Bước nhảy vọt về thế trận: Chuyển cách mạng miền Nam từ thế giữ gìn lực lượng (1954–1959) sang thế tiến công, từ khởi nghĩa từng phần sang chiến tranh cách mạng chống chủ nghĩa thực dân mới của Mỹ."
                    ]
                }
            ],
            "conclusion": [
                "Đồng khởi 1959–1960 là bước ngoặt lịch sử vĩ đại mở ra thế tiến công chiến lược không gì đảo ngược của cách mạng miền Nam."
            ]
        },
        "keywords": [
            "Luật 10/59",
            "Nghị quyết Trung ương 15",
            "Đồng khởi 1959 - 1960",
            "Bến Tre",
            "Nguyễn Thị Định",
            "Mặt trận Dân tộc giải phóng miền Nam",
            "giữ gìn lực lượng sang tiến công"
        ],
        "rubricChecklist": [
            {"id": "r1", "label": "Nêu hoàn cảnh tàn bạo của Mỹ-Diệm (tố cộng diệt cộng, Luật 10/59) và Nghị quyết TW 15 (1/1959)", "weight": 35},
            {"id": "r2", "label": "Trình bày mốc nổ ra tại Mỏ Cày, Bến Tre (17/1/1960) và kết quả làm tan rã chính quyền cơ sở địch", "weight": 25},
            {"id": "r3", "label": "Phân tích đúng bước nhảy vọt: từ giữ gìn lực lượng sang thế tiến công, ra đời MTDTGPMNVN (20/12/1960) & làm phá sản Chiến tranh đơn phương", "weight": 40}
        ],
        "studentReflection": (
            "Phong trào Đồng khởi chứng minh giá trị của quyết sách kịp thời dựa trên đòi hỏi thực tiễn (Nghị quyết TW 15): khi cách làm cũ không còn bảo vệ được lực lượng, phải dũng cảm chuyển phương thức đấu tranh để giành lại thế chủ động."
        ),
        "citation": {
            "chapterSection": "Chương 2, Mục II.1.a",
            "printedPage": "187-192",
            "pdfPage": page_to_pdf(192),
            "pageImages": imgs([188, 190, 191, 192]),
            "keyQuote": "Thắng lợi của phong trào Đồng khởi là bước nhảy vọt có ý nghĩa lịch sử của cách mạng miền Nam, chuyển cách mạng miền Nam từ thế giữ gìn lực lượng sang thế tiến công, từ khởi nghĩa từng phần sang chiến tranh cách mạng chống chủ nghĩa thực dân mới của Mỹ.",
            "status": "verified",
        },
    },
    {
        "id": "E33",
        "title": "Trong kháng chiến chống Mỹ (1954–1975), chiến thắng nào đã mở đầu cao trào 'Tìm Mỹ mà đánh, lùng Ngụy mà diệt'? Chiến thắng đó chứng minh điều gì?",
        "chapter": 2,
        "chapterTitle": "Chương 2 (1945 - 1975)",
        "category": "ly-thuyet",
        "sources": [
            {
                "sourceId": "tu-luan-29",
                "sourceName": "Ngân hàng 29 câu Tự luận",
                "originalLabel": "Câu 14",
            }
        ],
        "outline": {
            "introduction": [
                "Từ ngày 8/3/1965, đế quốc Mỹ ồ ạt đưa quân viễn chinh đổ bộ vào Đà Nẵng, triển khai chiến lược 'Chiến tranh cục bộ' với vũ khí hiện đại nhất hòng đè bẹp quân giải phóng miền Nam."
            ],
            "body": [
                {
                    "heading": "1. Khẳng định: Chiến thắng Vạn Tường (8/1965) tại Quảng Ngãi",
                    "points": [
                        "Trước đó quân dân ta đã thắng trận Núi Thành (5/1965), nhưng chính Chiến thắng Vạn Tường (18–19/8/1965, Quảng Ngãi) — cuộc đọ sức trực diện quy mô lớn đầu tiên giữa bộ đội chủ lực và địa phương ta với lực lượng thủy quân lục chiến Mỹ có không quân, pháo binh, xe tăng yểm trợ — đã mở đầu cho cao trào 'Tìm Mỹ mà đánh, lùng Ngụy mà diệt' trên khắp chiến trường miền Nam."
                    ]
                },
                {
                    "heading": "2. Chiến thắng Vạn Tường đã chứng minh những chân lý quan trọng nào?",
                    "points": [
                        "Chứng minh thực tế quân và dân miền Nam hoàn toàn có khả năng đánh thắng quân chiến đấu Mỹ về mặt quân sự, bất chấp ưu thế áp đảo của Mỹ về vũ khí, hỏa lực và phương tiện chiến tranh hiện đại.",
                        "Khẳng định sự đúng đắn của quyết tâm chiến lược trong Nghị quyết Hội nghị Trung ương 11 (3/1965) và 12 (12/1965): mặc dù Mỹ đưa hàng chục vạn quân vào miền Nam, so sánh lực lượng không thay đổi bất lợi cho ta, ta hoàn toàn giữ vững thế chủ động tiến công.",
                        "Giải tỏa tâm lý e ngại sức mạnh quân viễn chinh Mỹ, cổ vũ mạnh mẽ khí thế đánh Mỹ, thắng Mỹ từ Khu V đến Tây Nguyên và Nam Bộ (tiếp nối đánh bại 2 cuộc phản công mùa khô 1965–1966 và 1966–1967)."
                    ]
                }
            ],
            "conclusion": [
                "Chiến thắng Vạn Tường (8/1965) được ví như 'Ấp Bắc đối với quân Mỹ', đặt dấu mốc khởi đầu cho sự phá sản của chiến lược 'Chiến tranh cục bộ'."
            ]
        },
        "keywords": [
            "Chiến thắng Vạn Tường 8/1965",
            "Tìm Mỹ mà đánh lùng Ngụy mà diệt",
            "Chiến tranh cục bộ",
            "Quảng Ngãi",
            "đánh thắng quân chiến đấu Mỹ",
            "Nghị quyết TW 11 và 12"
        ],
        "rubricChecklist": [
            {"id": "r1", "label": "Xác định chính xác Chiến thắng Vạn Tường (8/1965, Quảng Ngãi) là mốc mở đầu cao trào (có nhắc Núi Thành 5/1965)", "weight": 35},
            {"id": "r2", "label": "Nêu được điều chứng minh cốt lõi: quân dân miền Nam hoàn toàn đánh thắng được quân chiến đấu Mỹ về quân sự", "weight": 35},
            {"id": "r3", "label": "Khẳng định giá trị cổ vũ tinh thần, củng cố niềm tin vào quyết tâm chiến lược TW 11 & 12 (1965)", "weight": 30}
        ],
        "studentReflection": (
            "Chiến thắng Vạn Tường cho thấy ưu thế công nghệ hay vũ khí tối tân không thể thay thế bản lĩnh, chiến thuật sáng tạo và ý chí con người. Sinh viên KMA khi đối diện với các đối thủ tấn công mạng sở hữu công cụ hiện đại vẫn có thể đánh bại nếu nắm chắc bản chất hệ thống và vận dụng chiến thuật phòng thủ linh hoạt."
        ),
        "citation": {
            "chapterSection": "Chương 2, Mục II.2.b",
            "printedPage": "214",
            "pdfPage": page_to_pdf(214),
            "pageImages": imgs([214]),
            "keyQuote": "Quân và dân miền Nam đã đánh thắng quân chiến đấu Mỹ ở Núi Thành (5/1965), Vạn Tường (8/1965), Plâyme (11/1965)... Sau chiến thắng Vạn Tường, một cao trào đánh Mỹ, diệt ngụy được dấy lên mạnh mẽ khắp chiến trường miền Nam.",
            "status": "verified",
        },
    },
    {
        "id": "E34",
        "title": "So sánh Hiệp định Giơnevơ (21/7/1954) và Hiệp định Pari (27/1/1973), qua đó chỉ rõ bước tiến của ta trong đấu tranh ngoại giao",
        "chapter": 2,
        "chapterTitle": "Chương 2 (1945 - 1975)",
        "category": "so-sanh",
        "sources": [
            {
                "sourceId": "tu-luan-29",
                "sourceName": "Ngân hàng 29 câu Tự luận",
                "originalLabel": "Câu 15",
            }
        ],
        "outline": {
            "introduction": [
                "Hiệp định Giơnevơ (21/7/1954) và Hiệp định Pari (27/1/1973) là hai văn kiện ngoại giao lịch sử đánh dấu hai thắng lợi vĩ đại của dân tộc Việt Nam trong thế kỷ XX trước thực dân Pháp và đế quốc Mỹ."
            ],
            "body": [
                {
                    "heading": "1. Điểm giống nhau giữa hai Hiệp định",
                    "points": [
                        "Đều là kết quả của sự kết hợp đấu tranh quân sự, chính trị thắng lợi trên chiến trường với đấu tranh ngoại giao trên bàn đàm phán.",
                        "Đều buộc các cường quốc đế quốc (Pháp, Mỹ) phải cam kết tôn trọng các quyền dân tộc cơ bản của Việt Nam: độc lập, chủ quyền, thống nhất và toàn vẹn lãnh thổ."
                    ]
                },
                {
                    "heading": "2. Điểm khác nhau thể hiện bước tiến vượt bậc của ta tại Hiệp định Pari (1973)",
                    "points": [
                        "Thành phần và tính chất đàm phán: Hội nghị Giơnevơ (75 ngày, 9 bên tham gia) chịu nhiều chi phối, sức ép thỏa hiệp từ các nước lớn; còn Hội nghị Pari kéo dài 4 năm 8 tháng 14 ngày là cuộc đàm phán trực tiếp (4 bên / 2 bên chủ yếu Việt Nam – Mỹ) do ta hoàn toàn giữ thế độc lập, tự chủ.",
                        "Vấn đề lực lượng vũ trang sau hiệp định: Tại Giơnevơ 1954, quân dân ta phải tập kết ra Bắc vĩ tuyến 17 (tạm thời phân chia hai miền); còn tại Pari 1973, Mỹ buộc phải rút hết quân viễn chinh và chư hầu về nước, trong khi quân giải phóng miền Nam vẫn giữ nguyên vị trí tại chỗ ('da báo'), tạo thế so sánh lực lượng áp đảo cho ta ('đánh cho Mỹ cút, đánh cho ngụy nhào').",
                        "Cam kết quốc tế: Ở Giơnevơ Mỹ không ký văn bản cuối cùng; ở Pari Chính phủ Hoa Kỳ buộc phải chính thức ký kết và chấm dứt chiến tranh phá hoại miền Bắc sau thất bại của cuộc tập kích B.52 ('Điện Biên Phủ trên không' 12/1972)."
                    ]
                }
            ],
            "conclusion": [
                "Từ Giơnevơ đến Pari là bước trưởng thành vượt bậc của nền ngoại giao Việt Nam: giữ vững độc lập tự chủ, mở mặt trận 'vừa đánh, vừa đàm' và biết kết thúc đàm phán ở thế thắng có lợi nhất cho mục tiêu giải phóng hoàn toàn miền Nam."
            ]
        },
        "keywords": [
            "Hiệp định Giơnevơ 1954",
            "Hiệp định Pari 1973",
            "quyền dân tộc cơ bản",
            "vừa đánh vừa đàm",
            "Mỹ rút quân",
            "lực lượng ta ở lại",
            "độc lập tự chủ ngoại giao"
        ],
        "rubricChecklist": [
            {"id": "r1", "label": "Nêu điểm giống nhau: thắng lợi trên chiến trường quyết định bàn đàm phán, công nhận các quyền dân tộc cơ bản", "weight": 20},
            {"id": "r2", "label": "So sánh tính chất đàm phán: từ đa phương chịu sức ép nước lớn (1954) sang trực tiếp độc lập tự chủ (1973)", "weight": 30},
            {"id": "r3", "label": "Phân tích bước tiến quyết định về lực lượng: Giơnevơ tập kết ra Bắc vs Pari Mỹ rút hết quân còn quân ta ở nguyên tại chỗ", "weight": 35},
            {"id": "r4", "label": "Khẳng định ý nghĩa tạo cơ hội 'đánh cho Mỹ cút, đánh cho ngụy nhào'", "weight": 15}
        ],
        "studentReflection": (
            "Bước tiến từ Giơnevơ đến Pari khẳng định chân lý: độc lập tự chủ về đường lối và thực lực vững mạnh là điều kiện để không bị phụ thuộc trên bàn đàm phán. Trong lĩnh vực mật mã và an toàn thông tin KMA, tự chủ thuật toán và công nghệ bảo mật giúp quốc gia không bị ép buộc các điều khoản bất lợi khi hợp tác quốc tế."
        ),
        "citation": {
            "chapterSection": "Chương 2, Mục I.3.c & II.2.c",
            "printedPage": "173-175, 227-228",
            "pdfPage": page_to_pdf(228),
            "pageImages": imgs([173, 174, 175, 227, 228]),
            "keyQuote": "Nhân dân ta đã đạt được mục tiêu quan trọng hàng đầu là đè bẹp ý chí xâm lược của đế quốc Mỹ, buộc Mỹ phải chấm dứt chiến tranh, rút hết quân viễn chinh và quân chư hầu ra khỏi miền Nam Việt Nam.",
            "status": "verified",
        },
    },
    {
        "id": "E35",
        "title": "Đường lối kháng chiến chống đế quốc Mỹ, cứu nước và thống nhất Tổ quốc của Đảng thời kỳ 1954–1975",
        "chapter": 2,
        "chapterTitle": "Chương 2 (1945 - 1975)",
        "category": "ly-thuyet",
        "congressTags": ["DH-III"],
        "sources": [
            {
                "sourceId": "de-cuong-cu",
                "sourceName": "Đề cương tự luận (cũ)",
                "originalLabel": "Câu 9",
            }
        ],
        "outline": {
            "introduction": [
                "Trong suốt 21 năm kháng chiến chống đế quốc Mỹ (1954–1975), Đảng đã kiên trì giương cao hai ngọn cờ độc lập dân tộc và chủ nghĩa xã hội, không ngừng bổ sung và phát triển đường lối qua từng giai đoạn chiến tranh."
            ],
            "body": [
                {
                    "heading": "1. Giai đoạn 1954–1964: Hình thành đường lối hai chiến lược cách mạng",
                    "points": [
                        "Hội nghị TW 6 (7/1954) xác định đế quốc Mỹ là kẻ thù chính, trực tiếp; ban đầu chuyển sang đấu tranh chính trị đòi thi hành Hiệp định Giơnevơ.",
                        "Nghị quyết TW 15 (1/1959): Dùng bạo lực cách mạng kết hợp chính trị và vũ trang ở miền Nam → dẫn tới Phong trào Đồng khởi (1960).",
                        "Đại hội III của Đảng (9/1960): Đề ra đường lối tiến hành đồng thời hai chiến lược cách mạng (XHCN ở miền Bắc giữ vai trò quyết định nhất; CM DTDCND ở miền Nam giữ vai trò quyết định trực tiếp), đánh bại chiến lược 'Chiến tranh đặc biệt'."
                    ]
                },
                {
                    "heading": "2. Giai đoạn 1965–1975: Phát động chống Mỹ toàn quốc và Tổng tiến công giải phóng miền Nam",
                    "points": [
                        "Hội nghị TW 11 (3/1965) và TW 12 (12/1965): Phát động kháng chiến chống Mỹ toàn quốc với quyết tâm 'Quyết tâm đánh thắng giặc Mỹ xâm lược'; miền Bắc chuyển hướng xây dựng kinh tế và đánh thắng chiến tranh phá hoại lần 1; miền Nam giữ thế tiến công bằng 2 chân, 3 mũi, 3 vùng, đánh bại 'Chiến tranh cục bộ' với đỉnh cao Tết Mậu Thân 1968.",
                        "Hội nghị TW 13 (1/1967): Mở mặt trận ngoại giao ('vừa đánh, vừa đàm').",
                        "Giai đoạn 1969–1973: Đánh bại 'Việt Nam hóa chiến tranh', lập nên 'Điện Biên Phủ trên không' (12/1972), buộc Mỹ ký Hiệp định Pari (27/1/1973) và rút quân.",
                        "Hội nghị TW 21 (7/1973) & Bộ Chính trị (cuối 1974 – đầu 1975): Giữ vững đường lối bạo lực cách mạng, chớp thời cơ giải phóng miền Nam ngay trong năm 1975 qua các chiến dịch Tây Nguyên, Huế – Đà Nẵng và Chiến dịch Hồ Chí Minh toàn thắng (30/4/1975)."
                    ]
                }
            ],
            "conclusion": [
                "Đường lối kháng chiến chống Mỹ độc lập, tự chủ, sáng tạo của Đảng là nhân tố quyết định đưa cuộc kháng chiến 21 năm đi tới thắng lợi trọn vẹn, kết thúc 30 năm chiến tranh giải phóng và thu non sông về một mối."
            ]
        },
        "keywords": [
            "độc lập dân tộc và CNXH",
            "Nghị quyết TW 15",
            "Đại hội III 1960",
            "Nghị quyết TW 11 và 12",
            "ba mũi giáp công",
            "vừa đánh vừa đàm",
            "Hội nghị TW 21",
            "Chiến dịch Hồ Chí Minh 30/4/1975"
        ],
        "rubricChecklist": [
            {"id": "r1", "label": "Trình bày đường lối giai đoạn 1954-1964 (NQ TW 15, Đại hội III tiến hành đồng thời 2 chiến lược)", "weight": 30},
            {"id": "r2", "label": "Phân tích đường lối chống Mỹ toàn quốc 1965-1968 (NQ TW 11, 12, mở mặt trận ngoại giao NQ TW 13)", "weight": 30},
            {"id": "r3", "label": "Nêu đường lối giai đoạn 1969-1975 (đánh bại VN hóa, Pari 1973, NQ TW 21, quyết tâm giải phóng 1975)", "weight": 30},
            {"id": "r4", "label": "Khẳng định ý nghĩa lịch sử thắng lợi 1954-1975", "weight": 10}
        ],
        "studentReflection": (
            "Đường lối chống Mỹ 1954–1975 kết hợp sức mạnh dân tộc với sức mạnh thời đại, kết hợp chặt chẽ quân sự - chính trị - ngoại giao. Với sinh viên KMA, tinh thần 'vừa chiến đấu vừa sản xuất' và quyết tâm 'Không có gì quý hơn độc lập, tự do' là kim chỉ nam rèn luyện ý chí vượt mọi áp lực học tập, nghiên cứu."
        ),
        "citation": {
            "chapterSection": "Chương 2, Mục II.1–3",
            "printedPage": "188-234",
            "pdfPage": page_to_pdf(206),
            "pageImages": imgs([191, 193, 206, 208, 218, 228, 232, 233]),
            "keyQuote": "Thắng lợi vĩ đại của cuộc Tổng tiến công và nổi dậy mùa xuân 1975 đã kết thúc 21 năm chiến đấu chống đế quốc Mỹ xâm lược, 30 năm chiến tranh cách mạng, 117 năm chống đế quốc xâm lược, giành lại nền độc lập, thống nhất, toàn vẹn lãnh thổ cho đất nước.",
            "status": "verified",
        },
    },
    {
        "id": "E36",
        "title": "Phân tích các chiến lược chiến tranh mà đế quốc Mỹ đã thực hiện tại miền Nam Việt Nam (1954–1973) và thắng lợi của quân dân ta",
        "chapter": 2,
        "chapterTitle": "Chương 2 (1945 - 1975)",
        "category": "so-sanh",
        "sources": [
            {
                "sourceId": "de-cuong-cu",
                "sourceName": "Đề cương tự luận (cũ)",
                "originalLabel": "Câu 10",
            }
        ],
        "outline": {
            "introduction": [
                "Trong gần 20 năm (1954–1973), để áp đặt chủ nghĩa thực dân mới ở miền Nam Việt Nam, đế quốc Mỹ qua các đời Tổng thống đã liên tiếp triển khai 4 chiến lược chiến tranh ngày càng leo thang về quy mô và mức độ tàn bạo."
            ],
            "body": [
                {
                    "heading": "1. Chiến lược 'Chiến tranh đơn phương' (1954–1960)",
                    "points": [
                        "Lực lượng & Thủ đoạn: Dựa vào chính quyền tay sai Ngô Đình Diệm và quân đội Sài Gòn với cố vấn, viện trợ Mỹ; thực hiện 'tố cộng, diệt cộng', lập khu trù mật, Luật 10/59.",
                        "Thất bại bởi: Phong trào Đồng khởi (1959–1960) nổ ra từ Bến Tre làm tan rã chính quyền cơ sở địch."
                    ]
                },
                {
                    "heading": "2. Chiến lược 'Chiến tranh đặc biệt' (1961–1965)",
                    "points": [
                        "Lực lượng & Thủ đoạn: Công thức 'cố vấn, vũ khí Mỹ + quân chủ lực Việt Nam Cộng hòa'; kế hoạch Staley–Taylor (18 tháng) và Johnson–McNamara (2 năm); quốc sách 17.000 'ấp chiến lược', chiến thuật 'trực thăng vận', 'thiết xa vận'.",
                        "Thất bại bởi: Chiến thắng Ấp Bắc (1/1963), Bình Giã (12/1964), Ba Gia (5/1965), Đồng Xoài (7/1965) cùng phong trào phá ấp chiến lược và đấu tranh đô thị."
                    ]
                },
                {
                    "heading": "3. Chiến lược 'Chiến tranh cục bộ' (1965–1968)",
                    "points": [
                        "Lực lượng & Thủ đoạn: Đưa quân chiến đấu Mỹ (lên tới 48 vạn) và quân đồng minh trực tiếp tham chiến làm lực lượng chủ yếu; mở 2 cuộc phản công mùa khô với chiến thuật 'tìm diệt' và 'bình định', đồng thời đánh phá miền Bắc lần 1.",
                        "Thất bại bởi: Núi Thành (5/1965), Vạn Tường (8/1965), đánh bại 2 mùa khô và đòn Tổng tiến công nổi dậy Tết Mậu Thân 1968 buộc Mỹ xuống thang đàm phán ở Paris."
                    ]
                },
                {
                    "heading": "4. Chiến lược 'Việt Nam hóa chiến tranh' (1969–1973)",
                    "points": [
                        "Lực lượng & Thủ đoạn: Thực hiện Học thuyết Nixon ('dùng người Việt đánh người Việt'), rút dần quân Mỹ nhưng tăng cường ngụy quân với hỏa lực Mỹ, bình định cấp tốc, mở rộng sang Campuchia (1970) và Lào (1971), đánh phá miền Bắc lần 2 (1972).",
                        "Thất bại bởi: Chiến thắng Đường 9 – Nam Lào (1971), Tiến công chiến lược Xuân–Hè 1972, 'Điện Biên Phủ trên không' (12/1972) buộc Mỹ ký Hiệp định Paris (27/1/1973)."
                    ]
                }
            ],
            "conclusion": [
                "Cả 4 chiến lược chiến tranh thực dân mới của Mỹ đều lần lượt phá sản trước đường lối chiến tranh nhân dân sáng tạo của Đảng và ý chí bất khuất của toàn dân tộc Việt Nam."
            ]
        },
        "keywords": [
            "Chiến tranh đơn phương",
            "Chiến tranh đặc biệt",
            "Chiến tranh cục bộ",
            "Việt Nam hóa chiến tranh",
            "ấp chiến lược",
            "tìm diệt bình định",
            "Tết Mậu Thân 1968",
            "Hiệp định Paris 1973"
        ],
        "rubricChecklist": [
            {"id": "r1", "label": "Phân tích đúng Chiến tranh đơn phương (1954-1960): Luật 10/59 và thắng lợi Đồng khởi", "weight": 25},
            {"id": "r2", "label": "Phân tích đúng Chiến tranh đặc biệt (1961-1965): Staley-Taylor, ấp chiến lược, Ấp Bắc - Bình Giã - Ba Gia - Đồng Xoài", "weight": 25},
            {"id": "r3", "label": "Phân tích đúng Chiến tranh cục bộ (1965-1968): quân Mỹ trực tiếp, Vạn Tường, Tết Mậu Thân 1968", "weight": 25},
            {"id": "r4", "label": "Phân tích đúng Việt Nam hóa chiến tranh (1969-1973): Học thuyết Nixon, 1972, ĐBP trên không & Hiệp định Paris", "weight": 25}
        ],
        "studentReflection": (
            "Theo dõi 4 lần Mỹ thay đổi chiến lược cho thấy khi đối phương thay đổi phương thức tấn công liên tục (từ ủy nhiệm sang trực tiếp rồi quay lại ủy nhiệm kết hợp ngoại giao), hệ thống phòng thủ chỉ thắng khi nắm chắc quy luật bất biến và thích ứng nhanh chiến thuật. Sinh viên KMA cần học cách phân tích các biến thể tấn công mạng tương tự."
        ),
        "citation": {
            "chapterSection": "Chương 2, Mục II.1–2",
            "printedPage": "186-192, 200-228",
            "pdfPage": page_to_pdf(201),
            "pageImages": imgs([187, 192, 201, 204, 206, 214, 218, 224, 228]),
            "keyQuote": "Thắng lợi... làm phá sản các chiến lược chiến tranh thực dân kiểu mới của đế quốc Mỹ và tác động đến nội tình nước Mỹ.",
            "status": "verified",
        },
    },
    {
        "id": "E37",
        "title": "Phân tích những quan điểm chỉ đạo mới, nổi bật của Đảng Cộng sản Việt Nam qua các kỳ Đại hội từ Đại hội IV (1976) đến Đại hội XIII (2021)",
        "chapter": 3,
        "chapterTitle": "Chương 3 (1975 - nay)",
        "category": "dai-hoi",
        "congressTags": [
            "DH-IV", "DH-V", "DH-VI", "DH-VII", "DH-VIII",
            "DH-IX", "DH-X", "DH-XI", "DH-XII", "DH-XIII"
        ],
        "sources": [
            {
                "sourceId": "de-cuong-cu",
                "sourceName": "Đề cương tự luận (cũ)",
                "originalLabel": "Câu 11 (đã cập nhật ĐH XIII)",
            }
        ],
        "outline": {
            "introduction": [
                "Từ sau ngày thống nhất đất nước đến nay (1976–2021), qua 10 kỳ Đại hội (từ Đại hội IV đến Đại hội XIII), tư duy lý luận và đường lối lãnh đạo của Đảng đã không ngừng phát triển, bổ sung và hoàn thiện từ mô hình bao cấp sang đường lối Đổi mới toàn diện, đẩy mạnh CNH, HĐH và chuyển đổi số."
            ],
            "body": [
                {
                    "heading": "1. Giai đoạn trước Đổi mới (Đại hội IV – V: 1976–1985)",
                    "points": [
                        "Đại hội IV (12/1976): Đổi tên Đảng thành Đảng Cộng sản Việt Nam; đề ra đường lối tiến hành đồng thời 3 cuộc cách mạng (CM KH-KT là then chốt), ưu tiên công nghiệp nặng trên cơ sở phát triển nông nghiệp và công nghiệp nhẹ.",
                        "Đại hội V (3/1982): Xác định nước ta đang ở 'chặng đường đầu tiên' của thời kỳ quá độ; đề ra 2 nhiệm vụ chiến lược (xây dựng CNXH và bảo vệ Tổ quốc); coi nông nghiệp là mặt trận hàng đầu."
                    ]
                },
                {
                    "heading": "2. Giai đoạn khởi xướng và phát triển Đổi mới (Đại hội VI – IX: 1986–2005)",
                    "points": [
                        "Đại hội VI (12/1986, Tổng Bí thư Nguyễn Văn Linh): Nhìn thẳng vào sự thật; khởi xướng đường lối Đổi mới toàn diện; xóa bỏ cơ chế tập trung quan liêu bao cấp, phát triển kinh tế nhiều thành phần; tập trung 3 chương trình kinh tế lớn; bài học đầu tiên 'Lấy dân làm gốc'.",
                        "Đại hội VII (6/1991): Thông qua Cương lĩnh 1991 (6 đặc trưng, 7 phương hướng) và Chiến lược đến năm 2000; lần đầu khẳng định lấy Chủ nghĩa Mác – Lênin và Tư tưởng Hồ Chí Minh làm nền tảng tư tưởng.",
                        "Đại hội VIII (6/1996): Tuyên bố nước ta đã ra khỏi khủng hoảng KT-XH, chuyển sang thời kỳ đẩy mạnh CNH, HĐH; khẳng định KH-CN là động lực, xây dựng Đảng là nhiệm vụ then chốt.",
                        "Đại hội IX (4/2001): Xác lập 'Kinh tế thị trường định hướng xã hội chủ nghĩa' là mô hình kinh tế tổng quát; định nghĩa Tư tưởng Hồ Chí Minh; đối ngoại 'sẵn sàng là bạn, là đối tác tin cậy'."
                    ]
                },
                {
                    "heading": "3. Giai đoạn đẩy mạnh CNH, HĐH, hội nhập sâu rộng và khát vọng 2045 (Đại hội X – XIII: 2006–2021)",
                    "points": [
                        "Đại hội X (4/2006): Bổ sung 2 đặc trưng CNXH; làm rõ bản chất Đảng; cho phép đảng viên làm kinh tế tư nhân (kể cả tư bản tư nhân); gắn CNH, HĐH với kinh tế tri thức.",
                        "Đại hội XI (1/2011): Thông qua Cương lĩnh (bổ sung, phát triển năm 2011) với 8 đặc trưng, 8 phương hướng và 3 đột phá chiến lược.",
                        "Đại hội XII (1/2016): Xác định KT-XH là trung tâm, xây dựng Đảng là then chốt, văn hóa là nền tảng tinh thần, quốc phòng an ninh là trọng yếu thường xuyên; quyết liệt chỉnh đốn Đảng ngăn chặn suy thoái, 'tự diễn biến', 'tự chuyển hóa'.",
                        "Đại hội XIII (1–2/2021, cập nhật Giáo trình 2021): Đề ra tầm nhìn chiến lược 3 dấu mốc (2025 – 2030 – 2045) phấn đấu đến giữa thế kỷ XXI trở thành nước phát triển theo định hướng XHCN; khơi dậy khát vọng phát triển đất nước phồn vinh, hạnh phúc; có cơ chế đột phá thu hút trọng dụng nhân tài; ứng dụng mạnh mẽ CMCN 4.0, thực hiện chuyển đổi số quốc gia, phát triển kinh tế số, xã hội số."
                    ]
                }
            ],
            "conclusion": [
                "Tiến trình từ Đại hội IV đến Đại hội XIII khẳng định bản lĩnh tự đổi mới, tự chỉnh đốn và năng lực tổng kết thực tiễn để phát triển lý luận của Đảng Cộng sản Việt Nam."
            ]
        },
        "keywords": [
            "Đại hội IV",
            "Đại hội VI Đổi mới",
            "Cương lĩnh 1991",
            "Kinh tế thị trường định hướng XHCN",
            "kinh tế tư nhân",
            "Cương lĩnh 2011",
            "tự diễn biến tự chuyển hóa",
            "Đại hội XIII",
            "khát vọng 2045",
            "chuyển đổi số quốc gia"
        ],
        "rubricChecklist": [
            {"id": "r1", "label": "Nêu chính xác ĐH IV (đổi tên Đảng, 3 cuộc CM) và ĐH V (chặng đường đầu, nông nghiệp mặt trận hàng đầu)", "weight": 15},
            {"id": "r2", "label": "Phân tích đúng ĐH VI (Đổi mới toàn diện, TBT Nguyễn Văn Linh), ĐH VII (Cương lĩnh 1991, TT HCM) và ĐH VIII (đẩy mạnh CNH-HĐH)", "weight": 25},
            {"id": "r3", "label": "Trình bày đúng ĐH IX (KTTT định hướng XHCN), ĐH X (đảng viên làm kinh tế tư nhân), ĐH XI (Cương lĩnh 2011, 3 đột phá)", "weight": 25},
            {"id": "r4", "label": "Nêu rõ ĐH XII (6 nhiệm vụ trọng tâm, chống 'tự diễn biến') và ĐH XIII (tầm nhìn 2025-2030-2045, CMCN 4.0, chuyển đổi số)", "weight": 35}
        ],
        "studentReflection": (
            "Đại hội XIII (2021) đặt trọng tâm trực tiếp vào 'ứng dụng thành tựu Cách mạng công nghiệp lần thứ tư, xây dựng hạ tầng thông tin - viễn thông tạo nền tảng chuyển đổi số quốc gia, phát triển kinh tế số, xã hội số' và 'đột phá thu hút, trọng dụng nhân tài'. Đây chính là không gian cống hiến trực tiếp của sinh viên Học viện Kỹ thuật Mật mã (KMA)."
        ),
        "citation": {
            "chapterSection": "Chương 3, Mục I.1–2 & II.1–2",
            "printedPage": "242-393",
            "pdfPage": page_to_pdf(388),
            "pageImages": imgs([242, 251, 261, 272, 286, 299, 313, 339, 370, 387, 388, 393]),
            "keyQuote": "Đại hội XIII đã xác định... có cơ chế đột phá để thu hút, trọng dụng nhân tài, ứng dụng mạnh mẽ khoa học và công nghệ, nhất là những thành tựu của cuộc Cách mạng công nghiệp lần thứ tư... thực hiện chuyển đổi số quốc gia, phát triển kinh tế số.",
            "status": "verified",
        },
    },
    {
        "id": "E38",
        "title": "Liên hệ trách nhiệm bản thân sinh viên trong sự nghiệp bảo vệ chủ quyền biển, đảo Việt Nam hiện nay",
        "chapter": 3,
        "chapterTitle": "Chương 3 (1975 - nay)",
        "category": "lien-he-thuc-tien",
        "congressTags": ["DH-X", "DH-XII", "DH-XIII"],
        "sources": [
            {
                "sourceId": "pdf-p216",
                "sourceName": "Tài liệu Tự luận PDF trang 216",
                "originalLabel": "Câu 1",
            }
        ],
        "outline": {
            "introduction": [
                "Biển, đảo là một bộ phận cấu thành chủ quyền thiêng liêng của Tổ quốc, là không gian sinh tồn và cửa ngõ giao lưu quốc tế (Nghị quyết TW 4 khóa X năm 2007 và Nghị quyết số 36-NQ/TW khóa XII năm 2018 về Chiến lược phát triển bền vững kinh tế biển Việt Nam đến năm 2030, tầm nhìn 2045).",
                "Mỗi sinh viên hôm nay cần nhận thức đúng đắn và có hành động thiết thực góp phần bảo vệ chủ quyền biển, đảo quê hương."
            ],
            "body": [
                {
                    "heading": "1. Nâng cao nhận thức, trau dồi kiến thức pháp luật và tuyên truyền chủ quyền",
                    "points": [
                        "Tích cực học tập, nghiên cứu lịch sử, cơ sở pháp lý (Công ước Liên Hợp Quốc về Luật Biển UNCLOS 1982, Luật Biển Việt Nam 2012) khẳng định chủ quyền không thể chối cãi của Việt Nam đối với hai quần đảo Hoàng Sa và Trường Sa.",
                        "Tích cực tuyên truyền, nâng cao nhận thức cộng đồng về bảo vệ, quản lý và phát triển bền vững biển, đảo Việt Nam; quảng bá hình ảnh, vị thế quốc gia biển."
                    ]
                },
                {
                    "heading": "2. Hành động thiết thực bảo vệ môi trường, phát triển kinh tế biển bền vững và đấu tranh trên không gian mạng",
                    "points": [
                        "Tham gia tuyên truyền sử dụng, khai thác bền vững tài nguyên biển, bảo vệ môi trường vùng ven biển và hải đảo; phổ biến kiến thức phòng ngừa, ứng phó thiên tai, sự cố môi trường biển.",
                        "Cảnh giác và chủ động đấu tranh phản bác các thông tin sai lệch, luận điệu xuyên tạc chủ quyền biển, đảo trên không gian mạng bằng lập luận lịch sử và pháp lý chuẩn xác.",
                        "Tranh thủ sự ủng hộ, hợp tác quốc tế đúng đắn với bạn bè và các tổ chức quốc tế vì hòa bình, ổn định, thượng tôn pháp luật trên Biển Đông."
                    ]
                }
            ],
            "conclusion": [
                "Bảo vệ chủ quyền biển, đảo là trách nhiệm của cả hệ thống chính trị, là quyền và nghĩa vụ của mọi công dân Việt Nam, trong đó thế hệ trẻ trí thức giữ vai trò tiên phong."
            ]
        },
        "keywords": [
            "chủ quyền biển đảo",
            "Hoàng Sa - Trường Sa",
            "Chiến lược biển Việt Nam",
            "Nghị quyết 36-NQ/TW",
            "pháp luật biển đảo",
            "phát triển bền vững",
            "không gian mạng",
            "thượng tôn pháp luật"
        ],
        "rubricChecklist": [
            {"id": "r1", "label": "Nêu được quan điểm chỉ đạo của Đảng về vị trí chiến lược của biển, đảo (NQ TW 4 khóa X, NQ 36 khóa XII)", "weight": 25},
            {"id": "r2", "label": "Trình bày giải pháp nâng cao nhận thức, học tập pháp luật và tuyên truyền bảo vệ chủ quyền biển đảo", "weight": 25},
            {"id": "r3", "label": "Nêu giải pháp bảo vệ tài nguyên môi trường biển, ứng phó thiên tai và hợp tác quốc tế", "weight": 25},
            {"id": "r4", "label": "Liên hệ thực tiễn sát với bản thân sinh viên (đặc biệt bảo vệ chủ quyền số & đấu tranh thông tin trên mạng)", "weight": 25}
        ],
        "studentReflection": (
            "Với sinh viên Học viện Kỹ thuật Mật mã (KMA), bảo vệ chủ quyền biển đảo còn gắn liền với bảo vệ 'chủ quyền trên không gian mạng': phát hiện và ngăn chặn các chiến dịch tấn công giả mạo bản đồ 'đường lưỡi bò' trên website/ứng dụng, bảo vệ an toàn hạ tầng thông tin phục vụ cảnh báo thiên tai, tìm kiếm cứu nạn và giám sát hàng hải."
        ),
        "citation": {
            "chapterSection": "Chương 3, Mục II.2.c–d & Tài liệu PDF tr. 216",
            "printedPage": "315, 379-380",
            "pdfPage": 216,
            "pageImages": imgs([315, 380], extra=["/textbook_pages/p216_essays.webp"]),
            "keyQuote": "Biển là bộ phận cấu thành chủ quyền thiêng liêng của Tổ quốc, là không gian sinh tồn, cửa ngõ giao lưu quốc tế, gắn bó mật thiết với sự nghiệp xây dựng và bảo vệ Tổ quốc.",
            "status": "verified",
        },
    },
    {
        "id": "E39",
        "title": "Liên hệ trách nhiệm của thanh niên, sinh viên trong sự nghiệp công nghiệp hóa, hiện đại hóa đất nước hiện nay",
        "chapter": 3,
        "chapterTitle": "Chương 3 (1975 - nay)",
        "category": "lien-he-thuc-tien",
        "congressTags": ["DH-VIII", "DH-XIII"],
        "sources": [
            {
                "sourceId": "pdf-p216",
                "sourceName": "Tài liệu Tự luận PDF trang 216",
                "originalLabel": "Câu 2",
            }
        ],
        "outline": {
            "introduction": [
                "Từ Đại hội VIII (1996) đến Đại hội XIII (2021), Đảng xác định công nghiệp hóa, hiện đại hóa gắn với kinh tế tri thức và chuyển đổi số là con đường tất yếu đưa Việt Nam trở thành nước phát triển đến năm 2045.",
                "Thanh niên, sinh viên là rường cột nước nhà, lực lượng xung kích quyết định thành công của sự nghiệp CNH, HĐH."
            ],
            "body": [
                {
                    "heading": "1. Rèn luyện bản lĩnh chính trị, đạo đức và trình độ chuyên môn kỹ thuật",
                    "points": [
                        "Tích cực học tập nâng cao trình độ lý luận chính trị, giữ vững lập trường tư tưởng, lòng yêu nước và niềm tin vào sự lãnh đạo của Đảng; đấu tranh chống tham nhũng, tiêu cực và các luận điệu sai trái.",
                        "Không ngừng học tập nâng cao trình độ văn hóa, ngoại ngữ, chuyên môn kỹ thuật, tay nghề và làm chủ khoa học – công nghệ hiện đại (nhất là thành tựu Cách mạng công nghiệp 4.0).",
                        "Nỗ lực sáng tạo ra sản phẩm, giải pháp kỹ thuật, quy trình mới có ích cho đất nước."
                    ]
                },
                {
                    "heading": "2. Xung kích phát triển kinh tế – xã hội, bảo vệ Tổ quốc và hội nhập quốc tế",
                    "points": [
                        "Tích cực tham gia xây dựng Đảng, Đoàn Thanh niên, Hội Sinh viên; phấn đấu trở thành đoàn viên, đảng viên xuất sắc.",
                        "Xung kích trong phát triển kinh tế – xã hội, giữ gìn an ninh trật tự, sẵn sàng thực hiện nghĩa vụ quân sự bảo vệ Tổ quốc; tham gia bảo vệ môi trường xanh, sạch, đẹp và ứng phó biến đổi khí hậu.",
                        "Chủ động hội nhập quốc tế, tham gia giải quyết các vấn đề toàn cầu (gìn giữ hòa bình, an ninh mạng, chống khủng bố, bảo vệ môi trường) và quảng bá bản sắc văn hóa Việt Nam ra thế giới."
                    ]
                }
            ],
            "conclusion": [
                "Sinh viên cần biến khát vọng phát triển đất nước phồn vinh, hạnh phúc thành hành động học tập và cống hiến cụ thể mỗi ngày."
            ]
        },
        "keywords": [
            "công nghiệp hóa hiện đại hóa",
            "thanh niên xung kích",
            "chuyên môn kỹ thuật",
            "CMCN 4.0",
            "lập trường tư tưởng",
            "hội nhập quốc tế",
            "bảo vệ Tổ quốc",
            "sáng tạo"
        ],
        "rubricChecklist": [
            {"id": "r1", "label": "Nêu quan điểm của Đảng về vai trò thanh niên, nguồn nhân lực và KH-CN trong CNH, HĐH (ĐH VIII - XIII)", "weight": 20},
            {"id": "r2", "label": "Trình bày trách nhiệm rèn luyện lý luận chính trị, lập trường tư tưởng và đạo đức lối sống", "weight": 25},
            {"id": "r3", "label": "Nêu trách nhiệm học tập làm chủ chuyên môn kỹ thuật, đổi mới sáng tạo sản phẩm ích nước", "weight": 30},
            {"id": "r4", "label": "Nêu tinh thần xung kích cộng đồng, bảo vệ Tổ quốc, môi trường và hội nhập quốc tế", "weight": 25}
        ],
        "studentReflection": (
            "Đóng góp thiết thực nhất của sinh viên Học viện Kỹ thuật Mật mã (KMA) cho CNH, HĐH đất nước là tham gia trực tiếp vào công cuộc chuyển đổi số an toàn: nghiên cứu mật mã hậu lượng tử, bảo mật hạ tầng Chính phủ số, IoT công nghiệp và phát triển phần mềm 'Make in Vietnam' có tính bảo mật cao."
        ),
        "citation": {
            "chapterSection": "Chương 3, Mục II.2.a & e + Tài liệu PDF tr. 216",
            "printedPage": "287, 388, 391-393",
            "pdfPage": 216,
            "pageImages": imgs([287, 388, 391, 393], extra=["/textbook_pages/p216_essays.webp"]),
            "keyQuote": "Lấy việc phát huy nguồn lực con người là yếu tố cơ bản cho sự phát triển nhanh và bền vững. Khoa học và công nghệ là động lực của công nghiệp hóa, hiện đại hóa.",
            "status": "verified",
        },
    },
    {
        "id": "E40",
        "title": "Theo em, Đảng và Nhà nước cần làm gì để thu hút, trọng dụng nhân tài trong giai đoạn hiện nay?",
        "chapter": 3,
        "chapterTitle": "Chương 3 (1975 - nay)",
        "category": "lien-he-thuc-tien",
        "congressTags": ["DH-XI", "DH-XIII"],
        "sources": [
            {
                "sourceId": "pdf-p216",
                "sourceName": "Tài liệu Tự luận PDF trang 216",
                "originalLabel": "Câu 3",
            }
        ],
        "outline": {
            "introduction": [
                "Trọng dụng nhân tài là truyền thống quý báu của dân tộc ('Hiền tài là nguyên khí quốc gia'). Tại Đại hội XI và Đại hội XIII, Đảng nhấn mạnh phải có cơ chế đột phá để phát triển nguồn nhân lực chất lượng cao, thu hút và trọng dụng nhân tài."
            ],
            "body": [
                {
                    "heading": "1. Hoàn thiện tiêu chí đánh giá, môi trường làm việc và cơ chế sử dụng nhân tài",
                    "points": [
                        "Xây dựng bộ tiêu chí cụ thể, minh bạch nhằm xác định đúng nhân tài ở từng lĩnh vực.",
                        "Tạo môi trường làm việc dân chủ, minh bạch, tôn trọng tự do sáng tạo, nuôi dưỡng và bảo vệ nhân tài; giao nhiệm vụ tương xứng với tài năng để họ phát huy hết năng lực.",
                        "Bổ nhiệm chức danh, tạo cơ hội thăng tiến dựa trên năng lực thực chất và hiệu quả công việc thay vì chỉ dựa vào thâm niên hay bằng cấp hình thức."
                    ]
                },
                {
                    "heading": "2. Đổi mới chính sách đãi ngộ và thu hút chất xám Việt kiều, du học sinh",
                    "points": [
                        "Cải thiện điều kiện cơ sở vật chất, phòng thí nghiệm và chế độ tiền lương, đãi ngộ xứng đáng dựa trên hiệu quả đóng góp, bảo đảm sức cạnh tranh với khu vực ngoài nhà nước.",
                        "Đẩy mạnh cơ chế linh hoạt thu hút nhân tài là Việt kiều, du học sinh trở về phục vụ đất nước (làm việc toàn thời gian hoặc bán thời gian, tư vấn từ xa, kiêm nhiệm...) nhằm khắc phục tình trạng 'chảy máu chất xám'."
                    ]
                },
                {
                    "heading": "3. Đồng bộ chiến lược quy hoạch, đào tạo và thanh tra giám sát",
                    "points": [
                        "Xây dựng chiến lược, quy hoạch phát triển nhân tài dài hạn gắn với hợp tác quốc tế trong đào tạo, bồi dưỡng.",
                        "Tăng cường thanh tra, kiểm tra, giám sát việc thực hiện chính sách trọng dụng nhân tài, chống bệnh thành tích và chủ nghĩa thân quen."
                    ]
                }
            ],
            "conclusion": [
                "Chính sách thu hút và trọng dụng nhân tài đồng bộ chính là đòn bẩy then chốt để Việt Nam bứt phá về khoa học công nghệ và quản trị quốc gia trong kỷ nguyên mới."
            ]
        },
        "keywords": [
            "thu hút nhân tài",
            "trọng dụng nhân tài",
            "nguồn nhân lực chất lượng cao",
            "tiêu chí đánh giá",
            "đãi ngộ xứng đáng",
            "chảy máu chất xám",
            "Việt kiều du học sinh",
            "cơ chế đột phá"
        ],
        "rubricChecklist": [
            {"id": "r1", "label": "Nêu quan điểm Đảng về nhân tài (ĐH XI, ĐH XIII: 'cơ chế đột phá thu hút trọng dụng nhân tài')", "weight": 20},
            {"id": "r2", "label": "Trình bày giải pháp xác định tiêu chí, tạo môi trường làm việc và bổ nhiệm theo hiệu quả thực tế", "weight": 30},
            {"id": "r3", "label": "Nêu giải pháp cải cách cơ sở vật chất, đãi ngộ cạnh tranh và thu hút Việt kiều/du học sinh chống chảy máu chất xám", "weight": 30},
            {"id": "r4", "label": "Đề cập đồng bộ quy hoạch đào tạo, giám sát thực thi và liên hệ bản thân sinh viên", "weight": 20}
        ],
        "studentReflection": (
            "Trong ngành An toàn thông tin (KMA), tình trạng 'chảy máu chất xám' khỏi khu vực công diễn ra rất gay gắt vì mức đãi ngộ chênh lệch. Do đó, bên cạnh cơ chế lương thưởng đặc thù cho chuyên gia an ninh mạng quốc gia, bản thân sinh viên cũng cần không ngừng nâng cao năng lực thực chiến để xứng đáng với danh hiệu 'nhân lực chất lượng cao' phụng sự Tổ quốc."
        ),
        "citation": {
            "chapterSection": "Chương 3, Mục II.2.d–e + Tài liệu PDF tr. 216",
            "printedPage": "343-344, 388, 393",
            "pdfPage": 216,
            "pageImages": imgs([343, 344, 388, 393], extra=["/textbook_pages/p216_essays.webp"]),
            "keyQuote": "Nâng cao chất lượng nguồn nhân lực, có cơ chế đột phá để thu hút, trọng dụng nhân tài, ứng dụng mạnh mẽ khoa học và công nghệ... phát triển nhanh nguồn nhân lực chất lượng cao.",
            "status": "verified",
        },
    },
    {
        "id": "E41",
        "title": "Phân tích vấn đề nghiêm trọng nhất hiện nay của Đảng Cộng sản Việt Nam (tệ nạn tham nhũng, lãng phí, suy thoái) và các biện pháp khắc phục",
        "chapter": 3,
        "chapterTitle": "Chương 3 (1975 - nay)",
        "category": "lien-he-thuc-tien",
        "congressTags": ["DH-X", "DH-XI", "DH-XII", "DH-XIII"],
        "sources": [
            {
                "sourceId": "pdf-p216",
                "sourceName": "Tài liệu Tự luận PDF trang 216",
                "originalLabel": "Câu 4",
            }
        ],
        "outline": {
            "introduction": [
                "Từ Hội nghị Trung ương 3 khóa X (Nghị quyết 04-NQ/TW ngày 31/8/2006), Cương lĩnh 2011 đến Đại hội XII và XIII, Đảng luôn thẳng thắn chỉ ra tệ nạn tham nhũng, lãng phí và sự suy thoái tư tưởng chính trị, đạo đức, lối sống ('tự diễn biến', 'tự chuyển hóa') của một bộ phận cán bộ, đảng viên là một trong những nguy cơ lớn đe dọa sự tồn vong của Đảng và chế độ."
            ],
            "body": [
                {
                    "heading": "1. Tác hại nghiêm trọng của tham nhũng, lãng phí, suy thoái",
                    "points": [
                        "Gây thiệt hại to lớn cho nền kinh tế, thất thoát ngân sách và tài sản công, cản trở phát triển đất nước.",
                        "Làm suy thoái đạo đức, lối sống cán bộ, công chức; làm bộ máy nhà nước hoạt động kém hiệu lực, hiệu quả.",
                        "Nguy hiểm nhất: làm xói mòn, giảm sút nghiêm trọng niềm tin của nhân dân đối với sự lãnh đạo của Đảng và chế độ XHCN ('Quan liêu, tham nhũng, xa rời nhân dân sẽ dẫn đến những tổn thất khôn lường đối với vận mệnh của đất nước', tr. 337)."
                    ]
                },
                {
                    "heading": "2. Hệ thống giải pháp phòng, chống tham nhũng, tiêu cực hiệu quả",
                    "points": [
                        "Nêu cao trách nhiệm gương mẫu, quyết liệt của người đứng đầu cơ quan, đơn vị trong công tác phòng, chống tham nhũng.",
                        "Tăng cường tuyên truyền, giáo dục, tập huấn pháp luật về phòng chống tham nhũng; bảo vệ, biểu dương người dũng cảm tố giác, đấu tranh chống tham nhũng.",
                        "Đẩy mạnh thực hiện nghiêm túc việc 'Học tập và làm theo tư tưởng, đạo đức, phong cách Hồ Chí Minh', đặc biệt thực hành 'cần, kiệm, liêm, chính, chí công, vô tư'.",
                        "Hoàn thiện thể chế kiểm soát quyền lực ('nhốt quyền lực vào trong lồng cơ chế'), công khai minh bạch tài sản và xử lý nghiêm minh mọi cán bộ, đảng viên vi phạm ('không có vùng cấm, không có ngoại lệ')."
                    ]
                }
            ],
            "conclusion": [
                "Đấu tranh phòng, chống tham nhũng, lãng phí gắn với xây dựng, chỉnh đốn Đảng là nhiệm vụ vừa cấp bách vừa lâu dài để giữ vững bản chất cách mạng trong sạch và củng cố niềm tin của nhân dân."
            ]
        },
        "keywords": [
            "tham nhũng lãng phí",
            "tồn vong của Đảng và chế độ",
            "niềm tin của nhân dân",
            "tự diễn biến tự chuyển hóa",
            "cần kiệm liêm chính",
            "trách nhiệm người đứng đầu",
            "xử lý nghiêm minh",
            "Học tập và làm theo Bác"
        ],
        "rubricChecklist": [
            {"id": "r1", "label": "Nhận diện đúng vấn đề nghiêm trọng nhất (tham nhũng, lãng phí, suy thoái đạo đức & xa rời nhân dân)", "weight": 25},
            {"id": "r2", "label": "Phân tích rõ 3 tác hại (thiệt hại kinh tế, suy yếu bộ máy nhà nước, xói mòn niềm tin nhân dân)", "weight": 25},
            {"id": "r3", "label": "Trình bày đủ hệ thống biện pháp (gương mẫu người đứng đầu, giáo dục pháp luật, học tập làm theo Bác, xử lý nghiêm minh & kiểm soát quyền lực)", "weight": 40},
            {"id": "r4", "label": "Liên hệ trách nhiệm sinh viên liêm chính", "weight": 10}
        ],
        "studentReflection": (
            "Công nghệ số và an toàn thông tin là công cụ đắc lực để phòng, chống tham nhũng thông qua minh bạch hóa dữ liệu tài chính công, đấu thầu điện tử và nhật ký truy vết bất biến (audit log). Với sinh viên KMA, đạo đức nghề nghiệp 'liêm chính' — không tiếp tay cho gian lận dữ liệu, không lạm dụng đặc quyền hệ thống — là nền tảng đầu tiên của người kỹ sư bảo mật."
        ),
        "citation": {
            "chapterSection": "Chương 3, Mục II.2.c–e + Tài liệu PDF tr. 216",
            "printedPage": "319-320, 337, 370, 390",
            "pdfPage": 216,
            "pageImages": imgs([319, 320, 337, 370, 390], extra=["/textbook_pages/p216_essays.webp"]),
            "keyQuote": "Tham nhũng, lãng phí vẫn diễn ra nghiêm trọng ở nhiều ngành, nhiều cấp, nhiều lĩnh vực... làm giảm sút lòng tin của nhân dân, là một trong những nguy cơ lớn đe dọa sự tồn vong của Đảng và chế độ ta.",
            "status": "verified",
        },
    },
    {
        "id": "E42",
        "title": "Nguyên nhân của tình trạng một bộ phận sinh viên chưa hứng thú đối với việc học tập các môn Lý luận chính trị là gì?",
        "chapter": 0,
        "chapterTitle": "Chương nhập môn",
        "category": "lien-he-thuc-tien",
        "sources": [
            {
                "sourceId": "pdf-p216",
                "sourceName": "Tài liệu Tự luận PDF trang 216",
                "originalLabel": "Câu 5",
            }
        ],
        "outline": {
            "introduction": [
                "Các môn Lý luận chính trị (trong đó có Lịch sử Đảng Cộng sản Việt Nam) đóng vai trò bồi đắp thế giới quan khoa học và bản lĩnh chính trị cho sinh viên.",
                "Tuy nhiên trên thực tế, vẫn còn một bộ phận sinh viên học tập với tâm lý đối phó, thiếu hứng thú — xuất phát từ nhiều nguyên nhân khách quan và chủ quan."
            ],
            "body": [
                {
                    "heading": "1. Nguyên nhân từ nội dung, chương trình và tổ chức đào tạo",
                    "points": [
                        "Thời lượng giảng dạy trên lớp hạn chế (2 tín chỉ = 30 tiết lý thuyết, tr. 30) trong khi khối lượng sự kiện, văn kiện lịch sử rất lớn khiến việc tiếp thu dễ rơi vào tình trạng 'cưỡi ngựa xem hoa'.",
                        "Tính chất kiến thức lý luận trừu tượng, nhiều khái niệm và mốc thời gian nếu không được liên hệ thực tiễn sẽ trở nên khô khan.",
                        "Việc sắp xếp lớp học ở một số cơ sở đào tạo quá đông, thiếu gắn kết với đặc thù từng khối ngành chuyên môn."
                    ]
                },
                {
                    "heading": "2. Nguyên nhân từ phương pháp giảng dạy",
                    "points": [
                        "Một bộ phận giảng viên còn chậm đổi mới phương pháp giảng dạy và kiểm tra đánh giá; thuyết trình một chiều, độc thoại áp đặt, thiếu kích thích tư duy phản biện khiến người học thụ động.",
                        "Một số giảng viên trẻ còn thiếu vốn sống thực tiễn hoặc né tránh các vấn đề lý luận - thực tiễn gai góc mà sinh viên quan tâm."
                    ]
                },
                {
                    "heading": "3. Nguyên nhân chủ quan từ phía sinh viên",
                    "points": [
                        "Thiếu hụt nền tảng kiến thức lịch sử, chính trị – xã hội từ phổ thông và ít trải nghiệm thực tiễn.",
                        "Nhận thức chưa đầy đủ về vị trí, vai trò của môn học đối với việc hình thành tư duy chiến lược và phẩm chất công dân, dẫn tới tâm lý coi đây là 'môn phụ', chỉ học vẹt để thi qua môn thay vì 'học để hành'."
                    ]
                }
            ],
            "conclusion": [
                "Nhận diện đúng các nguyên nhân từ cả phía người dạy, chương trình lẫn người học là cơ sở để đổi mới căn bản việc dạy và học môn Lịch sử Đảng theo hướng thực chất, hấp dẫn hơn."
            ]
        },
        "keywords": [
            "lý luận chính trị",
            "sinh viên thiếu hứng thú",
            "học đối phó",
            "truyền thụ một chiều",
            "thời lượng ít kiến thức lớn",
            "khô khan trừu tượng",
            "học để hành"
        ],
        "rubricChecklist": [
            {"id": "r1", "label": "Phân tích nguyên nhân từ phương pháp giảng dạy và kiểm tra đánh giá (một chiều, chậm đổi mới, thiếu vốn sống)", "weight": 35},
            {"id": "r2", "label": "Phân tích nguyên nhân từ chương trình, thời lượng ít (30 tiết) trong khi lượng kiến thức lớn", "weight": 25},
            {"id": "r3", "label": "Phân tích nguyên nhân chủ quan từ sinh viên (hổng nền tảng sử, coi nhẹ môn LLCT, học đối phó)", "weight": 30},
            {"id": "r4", "label": "Liên hệ giải pháp khắc phục từ góc nhìn sinh viên kỹ thuật", "weight": 10}
        ],
        "studentReflection": (
            "Với sinh viên kỹ thuật tại KMA, sự thiếu hứng thú thường xuất hiện khi học Lịch sử Đảng như những con số rời rạc thay vì nhìn thấy 'kiến trúc logic' đằng sau mỗi quyết sách lịch sử. Khi ứng dụng công cụ số trực quan (như hệ thống Flashcard Timeline, Bảng so sánh đối chiếu và trích dẫn trang sách gốc trên ứng dụng này), việc học lý luận trở nên khoa học và thú vị hơn hẳn."
        ),
        "citation": {
            "chapterSection": "Chương nhập môn, Mục III–IV + Tài liệu PDF tr. 216",
            "printedPage": "28-30",
            "pdfPage": 216,
            "pageImages": imgs([28, 29, 30], extra=["/textbook_pages/p216_essays.webp"]),
            "keyQuote": "Đối với bậc đại học hệ không chuyên lý luận chính trị, phân bổ 2 tín chỉ (30 tiết giảng lý thuyết), tập trung nghiên cứu nội dung tương ứng với 3 thời kỳ nổi bật của lịch sử Đảng.",
            "status": "verified",
        },
    },
    {
        "id": "E43",
        "title": "Môn Lịch sử Đảng Cộng sản Việt Nam cần được giảng dạy và học tập như thế nào để sinh viên tự giác, tích cực hơn?",
        "chapter": 0,
        "chapterTitle": "Chương nhập môn",
        "category": "lien-he-thuc-tien",
        "sources": [
            {
                "sourceId": "pdf-p216",
                "sourceName": "Tài liệu Tự luận PDF trang 216",
                "originalLabel": "Câu 6",
            }
        ],
        "outline": {
            "introduction": [
                "Để khắc phục tình trạng học đối phó và khơi dậy niềm tự giác, say mê môn Lịch sử Đảng, Giáo trình 2021 (Mục III.2.c) và tài liệu hướng dẫn đã đề xuất đổi mới đồng bộ cả phương pháp giảng dạy của giảng viên lẫn cách tiếp cận của sinh viên."
            ],
            "body": [
                {
                    "heading": "1. Đổi mới phương pháp giảng dạy theo hướng đối thoại, nêu vấn đề",
                    "points": [
                        "Xóa bỏ lối truyền thụ độc thoại một chiều, nhồi nhét lý thuyết chung chung; thay bằng phương pháp đối thoại hai chiều, gợi mở, nêu tình huống 'có vấn đề' để sinh viên cùng tư duy và phản biện.",
                        "Linh hoạt tổ chức thảo luận nhóm đa dạng theo hướng tích hợp, phù hợp trình độ sinh viên; đôi khi đưa ra các góc nhìn khác nhau để sinh viên tự lập luận logic đi tới chân lý.",
                        "Giảng viên trau dồi ngôn ngữ gần gũi, truyền cảm, kết hợp ví dụ thực tiễn thời sự sinh động thay vì quá nặng ngôn ngữ hàn lâm khô cứng."
                    ]
                },
                {
                    "heading": "2. Gắn kết lý luận với thực tiễn tư tưởng sinh viên và tích hợp chuyên ngành",
                    "points": [
                        "Sau mỗi bài học, liên hệ trực tiếp với diễn biến tư tưởng sinh viên, hướng dẫn sinh viên vận dụng lý luận để nhận diện các quan điểm sai trái.",
                        "Tích hợp liên môn với từng khối ngành đào tạo (ví dụ: liên hệ lịch sử Đảng với bài học bảo vệ chủ quyền số, an ninh mạng, công nghiệp hóa số đối với khối ngành kỹ thuật).",
                        "Tăng cường ứng dụng công nghệ thông tin trong dạy – học và tổ chức tham quan thực tế tại bảo tàng, di tích lịch sử cách mạng (tr. 28)."
                    ]
                }
            ],
            "conclusion": [
                "Khi giảng dạy khơi gợi được tư duy phản biện, gắn chặt với chuyên ngành và sử dụng công nghệ hiện đại, sinh viên sẽ tự giác học tập môn Lịch sử Đảng với tâm thế chủ động và trách nhiệm."
            ]
        },
        "keywords": [
            "đối thoại hai chiều",
            "tư duy phản biện",
            "nêu vấn đề",
            "thảo luận nhóm",
            "gần gũi truyền cảm",
            "tích hợp chuyên ngành",
            "ứng dụng công nghệ thông tin",
            "tham quan bảo tàng"
        ],
        "rubricChecklist": [
            {"id": "r1", "label": "Nêu giải pháp bỏ độc thoại áp đặt, chuyển sang đối thoại, gợi mở và đặt tình huống 'có vấn đề'", "weight": 30},
            {"id": "r2", "label": "Trình bày vai trò thảo luận nhóm, khuyến khích lập luận logic và ngôn ngữ truyền cảm + ví dụ thực tiễn", "weight": 30},
            {"id": "r3", "label": "Nhấn mạnh gắn với diễn biến tư tưởng sinh viên và tích hợp đặc thù chuyên ngành đào tạo", "weight": 25},
            {"id": "r4", "label": "Đề cập ứng dụng CNTT, tham quan bảo tàng di tích (tr. 28) và liên hệ bản thân KMA", "weight": 15}
        ],
        "studentReflection": (
            "Ứng dụng ôn thi Lịch sử Đảng dành riêng cho sinh viên KMA này chính là một minh chứng cho việc ứng dụng công nghệ thông tin vào học tập lý luận chính trị: mỗi luận điểm đều gắn trích dẫn trang sách gốc minh bạch để kiểm chứng khoa học, mỗi bài tự luận đều tích hợp góc nhìn An toàn thông tin để sinh viên kỹ thuật thấy lịch sử Đảng thực sự sống động và gắn liền với nghề nghiệp tương lai."
        ),
        "citation": {
            "chapterSection": "Chương nhập môn, Mục III.2.c + Tài liệu PDF tr. 216",
            "printedPage": "28-29",
            "pdfPage": 216,
            "pageImages": imgs([28, 29], extra=["/textbook_pages/p216_essays.webp"]),
            "keyQuote": "Thực hiện phương pháp làm việc nhóm, tiến hành thảo luận, trao đổi các vấn đề do giảng viên đặt ra để hiểu rõ hơn nội dung chủ yếu của môn học. Sử dụng công nghệ thông tin trong giảng dạy và học tập.",
            "status": "verified",
        },
    },
]
