import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TEXTBOOK_PATH = ROOT / "data" / "raw" / "textbook_pages.json"
OUT_DIR = ROOT / "public" / "data"
OUT_DIR.mkdir(parents=True, exist_ok=True)


def page_to_pdf(printed_page: int) -> int | None:
    if printed_page == 11:
        return 1
    if 12 <= printed_page <= 439:
        return (printed_page - 8) // 2
    return None


def page_image(printed_page: int) -> str:
    return f"/textbook_pages/p{printed_page:03d}.webp"


def make_page_images(pages: list[int]) -> list[str]:
    return [page_image(p) for p in pages]


def build_congresses() -> list[dict]:
    return [
        {
            "id": "DH-I",
            "romanNumeral": "I",
            "order": 1,
            "name": "Đại hội đại biểu toàn quốc lần thứ I của Đảng",
            "partyNameAtTime": "Đảng Cộng sản Đông Dương",
            "time": "27 - 31/3/1935",
            "year": 1935,
            "location": "Ma Cao (Trung Quốc)",
            "generalSecretary": "Lê Hồng Phong",
            "chapter": 1,
            "era": "truoc-1945",
            "context": (
                "Sau cao trào 1930–1931 và đợt khủng bố trắng của thực dân Pháp, hệ thống tổ chức của Đảng "
                "được phục hồi từ đầu năm 1935 thông qua Ban Chỉ huy ở ngoài của Đảng Cộng sản Đông Dương (thành lập đầu năm 1934)."
            ),
            "corePolicies": [
                "Đề ra 3 nhiệm vụ trước mắt: (1) Củng cố và phát triển Đảng; (2) Đẩy mạnh cuộc vận động tập hợp quần chúng; (3) Mở rộng tuyên truyền chống đế quốc, chống chiến tranh, ủng hộ Liên Xô và ủng hộ cách mạng Trung Quốc.",
                "Thông qua Nghị quyết chính trị, Điều lệ Đảng và các nghị quyết về vận động quần chúng.",
                "Bầu Ban Chấp hành Trung ương do đồng chí Lê Hồng Phong làm Tổng Bí thư; cử đồng chí Nguyễn Ái Quốc làm đại diện của Đảng bên cạnh Quốc tế Cộng sản."
            ],
            "breakthroughs": [
                "Đánh dấu sự phục hồi hệ thống tổ chức của Đảng và phong trào cách mạng quần chúng sau khủng bố trắng.",
                "Hạn chế: Chưa đặt nhiệm vụ giải phóng dân tộc lên hàng đầu và chưa đề ra chủ trương tập hợp lực lượng toàn dân tộc (những hạn chế này được khắc phục từ Hội nghị Trung ương 7/1936 và đặc biệt từ 1939–1941)."
            ],
            "citation": {
                "chapterSection": "Chương 1, Mục II.1.b",
                "printedPage": "82-83",
                "pdfPage": page_to_pdf(82),
                "pageImages": make_page_images([82, 83]),
            },
        },
        {
            "id": "DH-II",
            "romanNumeral": "II",
            "order": 2,
            "name": "Đại hội đại biểu toàn quốc lần thứ II của Đảng",
            "partyNameAtTime": "Đảng Lao động Việt Nam",
            "time": "11 - 19/2/1951",
            "year": 1951,
            "location": "Xã Vinh Quang (nay là Kim Bình), huyện Chiêm Hóa, tỉnh Tuyên Quang",
            "generalSecretary": "Trường Chinh (Tổng Bí thư); Hồ Chí Minh (Chủ tịch Đảng)",
            "chapter": 2,
            "era": "khang-chien-1945-1975",
            "context": (
                "Sau Chiến thắng Biên giới thu đông 1950, cuộc kháng chiến chống thực dân Pháp chuyển sang giai đoạn phát triển cao hơn. "
                "Nước Cộng hòa nhân dân Trung Hoa ra đời (1949), các nước XHCN công nhận và đặt quan hệ ngoại giao với Việt Nam; trong khi Mỹ tăng cường giúp Pháp can thiệp vào Đông Dương."
            ),
            "corePolicies": [
                "Quyết định tách Đảng Cộng sản Đông Dương: mỗi nước Việt Nam, Lào, Campuchia thành lập một đảng riêng; ở Việt Nam, Đảng ra hoạt động công khai lấy tên là Đảng Lao động Việt Nam.",
                "Thông qua Báo cáo chính trị của Chủ tịch Hồ Chí Minh và Chính cương Đảng Lao động Việt Nam do Tổng Bí thư Trường Chinh trình bày.",
                "Xác định tính chất xã hội Việt Nam có 3 tính chất: 'dân chủ nhân dân, một phần thuộc địa và nửa phong kiến'; nhiệm vụ chính lúc này là đánh đuổi đế quốc xâm lược (Pháp và can thiệp Mỹ), hoàn thành giải phóng dân tộc, xóa bỏ di tích phong kiến, gây cơ sở cho CNXH.",
                "Xác định động lực cách mạng gồm 4 giai cấp: công nhân, nông dân, tiểu tư sản và tư sản dân tộc (cùng thân sĩ yêu nước, tiến bộ), lấy nền tảng là công nhân, nông dân và lao động trí óc."
            ],
            "breakthroughs": [
                "Là 'Đại hội kháng chiến kiến quốc', đưa Đảng ra hoạt động công khai sau hơn 5 năm rút vào bí mật (từ 11/1945).",
                "Hoàn chỉnh đường lối cách mạng dân tộc dân chủ nhân dân tiến lên chủ nghĩa xã hội thông qua Chính cương Đảng Lao động Việt Nam (2/1951)."
            ],
            "citation": {
                "chapterSection": "Chương 2, Mục I.3.a",
                "printedPage": "160-165",
                "pdfPage": page_to_pdf(160),
                "pageImages": make_page_images([160, 161, 162, 163, 164, 165]),
            },
        },
        {
            "id": "DH-III",
            "romanNumeral": "III",
            "order": 3,
            "name": "Đại hội đại biểu toàn quốc lần thứ III của Đảng",
            "partyNameAtTime": "Đảng Lao động Việt Nam",
            "time": "5 - 10/9/1960",
            "year": 1960,
            "location": "Thủ đô Hà Nội",
            "generalSecretary": "Lê Duẩn (Bí thư thứ nhất); Hồ Chí Minh (Chủ tịch Đảng)",
            "chapter": 2,
            "era": "khang-chien-1945-1975",
            "context": (
                "Miền Bắc đã cơ bản hoàn thành khôi phục kinh tế và cải tạo XHCN (1958–1960); miền Nam vừa giành thắng lợi bước ngoặt qua phong trào Đồng khởi (1959–1960), chuyển từ thế giữ gìn lực lượng sang thế tiến công."
            ),
            "corePolicies": [
                "Xác định đường lối chung: tiến hành đồng thời hai chiến lược cách mạng khác nhau ở hai miền — đẩy mạnh cách mạng XHCN ở miền Bắc và tiến hành cách mạng dân tộc dân chủ nhân dân ở miền Nam, cùng hướng tới mục tiêu giải phóng miền Nam, hòa bình thống nhất đất nước.",
                "Phân định vai trò từng miền: Miền Bắc giữ vai trò quyết định nhất đối với sự phát triển của toàn bộ cách mạng Việt Nam và sự nghiệp thống nhất nước nhà; Miền Nam giữ vai trò quyết định trực tiếp đối với sự nghiệp giải phóng miền Nam.",
                "Thông qua Kế hoạch nhà nước 5 năm lần thứ nhất (1961–1965) xây dựng CNXH ở miền Bắc; xác định công nghiệp hóa XHCN là nhiệm vụ trung tâm trong suốt thời kỳ quá độ.",
                "Quyết nghị lấy ngày 3 tháng 2 dương lịch hằng năm làm ngày kỷ niệm thành lập Đảng (tr. 61)."
            ],
            "breakthroughs": [
                "Hoạch định hoàn chỉnh đường lối 'tiến hành đồng thời hai chiến lược cách mạng' — nét độc đáo, sáng tạo chưa từng có của cách mạng Việt Nam giai đoạn 1954–1975.",
                "Xác định rõ vị trí 'quyết định nhất' (miền Bắc) và 'quyết định trực tiếp' (miền Nam) — câu hỏi trọng tâm xuất hiện liên tục trong đề thi KMA."
            ],
            "citation": {
                "chapterSection": "Chương 2, Mục II.1.b",
                "printedPage": "193-196",
                "pdfPage": page_to_pdf(193),
                "pageImages": make_page_images([193, 194, 195, 196]),
            },
        },
        {
            "id": "DH-IV",
            "romanNumeral": "IV",
            "order": 4,
            "name": "Đại hội đại biểu toàn quốc lần thứ IV của Đảng",
            "partyNameAtTime": "Đảng Cộng sản Việt Nam",
            "time": "14 - 20/12/1976",
            "year": 1976,
            "location": "Thủ đô Hà Nội",
            "generalSecretary": "Lê Duẩn",
            "chapter": 3,
            "era": "ca-nuoc-xhcn-1975-1985",
            "context": (
                "Cuộc kháng chiến chống Mỹ, cứu nước toàn thắng (30/4/1975); đất nước hòa bình, độc lập và vừa hoàn thành thống nhất về mặt nhà nước (Quốc hội khóa VI, 6–7/1976) với tên nước Cộng hòa xã hội chủ nghĩa Việt Nam."
            ),
            "corePolicies": [
                "Quyết định đổi tên Đảng Lao động Việt Nam thành Đảng Cộng sản Việt Nam và sửa đổi Điều lệ Đảng.",
                "Nêu 3 đặc điểm lớn của cách mạng Việt Nam trong giai đoạn mới (đặc điểm lớn nhất là từ sản xuất nhỏ tiến thẳng lên CNXH, bỏ qua giai đoạn phát triển TBCN).",
                "Xác định đường lối chung: Nắm vững chuyên chính vô sản, phát huy quyền làm chủ tập thể của nhân dân lao động, tiến hành đồng thời ba cuộc cách mạng (quan hệ sản xuất, khoa học - kỹ thuật [then chốt], tư tưởng và văn hóa).",
                "Đường lối kinh tế & Kế hoạch 5 năm (1976–1980): Đẩy mạnh CNH XHCN bằng ưu tiên phát triển công nghiệp nặng một cách hợp lý trên cơ sở phát triển nông nghiệp và công nghiệp nhẹ; thực hiện 2 mục tiêu cơ bản, cấp bách (đời sống nhân dân và tích lũy)."
            ],
            "breakthroughs": [
                "Đại hội toàn thắng của sự nghiệp giải phóng dân tộc, thống nhất Tổ quốc, đưa cả nước quá độ lên CNXH.",
                "Hạn chế: Còn nóng vội, duy trì cơ chế tập trung quan liêu bao cấp, dự kiến kết thúc thời kỳ quá độ trong khoảng 20 năm và đặt chỉ tiêu kinh tế vượt khả năng thực tế."
            ],
            "citation": {
                "chapterSection": "Chương 3, Mục I.1.b",
                "printedPage": "242-246",
                "pdfPage": page_to_pdf(242),
                "pageImages": make_page_images([242, 243, 244, 245, 246]),
            },
        },
        {
            "id": "DH-V",
            "romanNumeral": "V",
            "order": 5,
            "name": "Đại hội đại biểu toàn quốc lần thứ V của Đảng",
            "partyNameAtTime": "Đảng Cộng sản Việt Nam",
            "time": "27 - 31/3/1982",
            "year": 1982,
            "location": "Thủ đô Hà Nội",
            "generalSecretary": "Lê Duẩn",
            "chapter": 3,
            "era": "ca-nuoc-xhcn-1975-1985",
            "context": (
                "Kế hoạch 5 năm (1976–1980) không đạt chỉ tiêu, đời sống nhân dân rất khó khăn, lạm phát và phân phối lưu thông rối ren; đất nước đối mặt chiến tranh biên giới và bao vây cấm vận của Mỹ cùng các thế lực thù địch."
            ),
            "corePolicies": [
                "Khẳng định nước ta đang ở chặng đường đầu tiên của thời kỳ quá độ lên CNXH (thời kỳ khó khăn, phức tạp, lâu dài gồm nhiều chặng đường).",
                "Xác định cách mạng Việt Nam có hai nhiệm vụ chiến lược có quan hệ mật thiết: xây dựng thành công CNXH và bảo vệ vững chắc Tổ quốc Việt Nam XHCN (đặt lên hàng đầu nhiệm vụ xây dựng CNXH trong khi không lơi lỏng quốc phòng).",
                "Điều chỉnh bước đi CNH trong chặng đường đầu tiên: tập trung sức phát triển mạnh nông nghiệp, coi nông nghiệp là mặt trận hàng đầu; đẩy mạnh sản xuất hàng tiêu dùng và xuất khẩu; kết hợp nông nghiệp, công nghiệp hàng tiêu dùng và công nghiệp nặng hợp lý."
            ],
            "breakthroughs": [
                "Lần đầu xác định khái niệm 'chặng đường đầu tiên' của thời kỳ quá độ và đặt nông nghiệp lên vị trí 'mặt trận hàng đầu' thay cho ưu tiên công nghiệp nặng tràn lan.",
                "Sau Đại hội V, Hội nghị TW 8 khóa V (6/1985) tạo bước đột phá thứ hai: chủ trương xóa bỏ cơ chế tập trung quan liêu bao cấp, lấy giá - lương - tiền làm khâu đột phá."
            ],
            "citation": {
                "chapterSection": "Chương 3, Mục I.2.a",
                "printedPage": "251-255",
                "pdfPage": page_to_pdf(251),
                "pageImages": make_page_images([251, 252, 253, 254, 255]),
            },
        },
        {
            "id": "DH-VI",
            "romanNumeral": "VI",
            "order": 6,
            "name": "Đại hội đại biểu toàn quốc lần thứ VI của Đảng",
            "partyNameAtTime": "Đảng Cộng sản Việt Nam",
            "time": "15 - 18/12/1986",
            "year": 1986,
            "location": "Thủ đô Hà Nội",
            "generalSecretary": "Nguyễn Văn Linh",
            "chapter": 3,
            "era": "doi-moi-1986-nay",
            "context": (
                "Đất nước rơi vào khủng hoảng kinh tế - xã hội trầm trọng: lương thực thực phẩm khan hiếm, lạm phát tăng từ 300% (1985) lên hơn 774% (1986); Liên Xô và các nước XHCN cải tổ; đổi mới trở thành đòi hỏi bức thiết của thực tiễn."
            ),
            "corePolicies": [
                "Với tinh thần 'nhìn thẳng vào sự thật, đánh giá đúng sự thật, nói rõ sự thật', chỉ rõ sai lầm thời kỳ 1975–1986 bắt nguồn từ bệnh chủ quan duy ý chí, tư duy tiểu tư sản; rút ra 4 bài học quý báu (đầu tiên là 'lấy dân làm gốc').",
                "Khởi xướng đường lối đổi mới toàn diện, trọng tâm là đổi mới tư duy kinh tế: thực hiện nhất quán chính sách phát triển nhiều thành phần kinh tế; xóa bỏ cơ chế tập trung quan liêu, hành chính, bao cấp, chuyển sang hạch toán, kinh doanh, kết hợp kế hoạch với thị trường.",
                "Thực hiện 3 chương trình kinh tế lớn: lương thực - thực phẩm, hàng tiêu dùng và hàng xuất khẩu (cụ thể hóa CNH chặng đường đầu); đề ra 5 phương hướng lớn phát triển kinh tế và 4 nhóm chính sách xã hội.",
                "Thực hiện dân chủ 'dân biết, dân bàn, dân làm, dân kiểm tra'; đổi mới sự lãnh đạo của Đảng và tăng cường hiệu lực quản lý của Nhà nước."
            ],
            "breakthroughs": [
                "Đại hội mở đầu công cuộc Đổi mới toàn diện đất nước, chấm dứt mô hình kinh tế kế hoạch hóa tập trung bao cấp.",
                "Lưu ý chống nhầm lẫn: Tháng 7/1986 đồng chí Trường Chinh giữ chức Tổng Bí thư sau khi đồng chí Lê Duẩn qua đời, nhưng tại Đại hội VI (12/1986), đồng chí Nguyễn Văn Linh được bầu làm Tổng Bí thư."
            ],
            "citation": {
                "chapterSection": "Chương 3, Mục II.1.a",
                "printedPage": "260-264",
                "pdfPage": page_to_pdf(260),
                "pageImages": make_page_images([260, 261, 262, 263, 264]),
            },
        },
        {
            "id": "DH-VII",
            "romanNumeral": "VII",
            "order": 7,
            "name": "Đại hội đại biểu toàn quốc lần thứ VII của Đảng",
            "partyNameAtTime": "Đảng Cộng sản Việt Nam",
            "time": "24 - 27/6/1991",
            "year": 1991,
            "location": "Thủ đô Hà Nội",
            "generalSecretary": "Đỗ Mười",
            "chapter": 3,
            "era": "doi-moi-1986-nay",
            "context": (
                "Sau hơn 4 năm đổi mới, tình hình cơ bản ổn định nhưng đất nước chưa ra khỏi khủng hoảng kinh tế - xã hội; hệ thống XHCN ở Đông Âu sụp đổ và Liên Xô khủng hoảng toàn diện (sụp đổ 12/1991)."
            ),
            "corePolicies": [
                "Thông qua Cương lĩnh xây dựng đất nước trong thời kỳ quá độ lên CNXH (Cương lĩnh năm 1991): tổng kết 5 bài học lớn, xác định xã hội XHCN có 6 đặc trưng cơ bản và 7 phương hướng lớn.",
                "Lần đầu tiên giương cao ngọn cờ tư tưởng Hồ Chí Minh, khẳng định: 'Đảng Cộng sản Việt Nam lấy chủ nghĩa Mác - Lênin và tư tưởng Hồ Chí Minh làm nền tảng tư tưởng, kim chỉ nam cho hành động'.",
                "Lần đầu tiên thông qua Chiến lược ổn định và phát triển kinh tế - xã hội đến năm 2000 (mục tiêu đưa GDP năm 2000 tăng gấp đôi năm 1990).",
                "Phát triển nền kinh tế hàng hóa nhiều thành phần, vận động theo cơ chế thị trường có sự quản lý của Nhà nước, theo định hướng XHCN."
            ],
            "breakthroughs": [
                "Là 'Đại hội của trí tuệ - đổi mới, dân chủ - kỷ cương - đoàn kết'.",
                "Lần đầu tiên khẳng định Tư tưởng Hồ Chí Minh cùng Chủ nghĩa Mác - Lênin là nền tảng tư tưởng của Đảng; ban hành Cương lĩnh năm 1991."
            ],
            "citation": {
                "chapterSection": "Chương 3, Mục II.1.b",
                "printedPage": "272-277",
                "pdfPage": page_to_pdf(272),
                "pageImages": make_page_images([272, 273, 274, 275, 276, 277]),
            },
        },
        {
            "id": "DH-VIII",
            "romanNumeral": "VIII",
            "order": 8,
            "name": "Đại hội đại biểu toàn quốc lần thứ VIII của Đảng",
            "partyNameAtTime": "Đảng Cộng sản Việt Nam",
            "time": "28/6 - 1/7/1996",
            "year": 1996,
            "location": "Thủ đô Hà Nội",
            "generalSecretary": "Đỗ Mười",
            "chapter": 3,
            "era": "doi-moi-1986-nay",
            "context": (
                "Sau 10 năm đổi mới (1986–1996), đất nước đã ra khỏi khủng hoảng kinh tế - xã hội, phá được thế bị bao vây, cô lập; nhiệm vụ chuẩn bị tiền đề cho công nghiệp hóa ở chặng đường đầu cơ bản hoàn thành."
            ),
            "corePolicies": [
                "Tổng kết 10 năm đổi mới và rút ra 6 bài học chủ yếu (kết hợp chặt chẽ ngay từ đầu đổi mới kinh tế với đổi mới chính trị, lấy đổi mới kinh tế làm trọng tâm).",
                "Đưa đất nước chuyển sang thời kỳ mới: đẩy mạnh công nghiệp hóa, hiện đại hóa đất nước.",
                "Nêu 6 quan điểm về CNH trong thời kỳ mới: giữ vững độc lập tự chủ đi đôi với đa phương hóa, đa dạng hóa đối ngoại; phát huy nguồn lực con người là yếu tố cơ bản; khoa học và công nghệ là động lực của CNH, HĐH.",
                "Bổ sung đặc trưng tổng quát mục tiêu xây dựng CNXH: 'Dân giàu, nước mạnh, xã hội công bằng, văn minh'; coi xây dựng Đảng là nhiệm vụ then chốt."
            ],
            "breakthroughs": [
                "Đánh dấu bước ngoặt chuyển từ giai đoạn giải quyết khủng hoảng sang thời kỳ đẩy mạnh công nghiệp hóa, hiện đại hóa (CNH, HĐH) đất nước.",
                "Xác định rõ khoa học - công nghệ là động lực và nguồn lực con người là yếu tố cơ bản cho phát triển nhanh và bền vững."
            ],
            "citation": {
                "chapterSection": "Chương 3, Mục II.2.a",
                "printedPage": "285-288",
                "pdfPage": page_to_pdf(285),
                "pageImages": make_page_images([285, 286, 287, 288]),
            },
        },
        {
            "id": "DH-IX",
            "romanNumeral": "IX",
            "order": 9,
            "name": "Đại hội đại biểu toàn quốc lần thứ IX của Đảng",
            "partyNameAtTime": "Đảng Cộng sản Việt Nam",
            "time": "19 - 22/4/2001",
            "year": 2001,
            "location": "Thủ đô Hà Nội",
            "generalSecretary": "Nông Đức Mạnh",
            "chapter": 3,
            "era": "doi-moi-1986-nay",
            "context": (
                "Đại hội mở đầu thế kỷ XXI trong bối cảnh cách mạng KH-CN, kinh tế tri thức và toàn cầu hóa diễn ra mạnh mẽ; Việt Nam trải qua 15 năm đổi mới nhưng tăng trưởng còn chưa vững chắc, sức cạnh tranh thấp."
            ),
            "corePolicies": [
                "Thông qua Chiến lược phát triển kinh tế - xã hội 2001–2010 với mục tiêu tổng quát đưa nước ta ra khỏi tình trạng kém phát triển, tạo nền tảng để đến năm 2020 cơ bản trở thành nước công nghiệp theo hướng hiện đại.",
                "Xác định rõ nội dung cơ bản của Tư tưởng Hồ Chí Minh (là hệ thống quan điểm toàn diện và sâu sắc về những vấn đề cơ bản của cách mạng Việt Nam).",
                "Làm rõ nội hàm 'bỏ qua chế độ TBCN' (bỏ qua việc xác lập vị trí thống trị của QHSX và KTTT TBCN, nhưng tiếp thu thành tựu KH-CN của nhân loại).",
                "Xác định mô hình kinh tế tổng quát trong thời kỳ quá độ là: 'Nền kinh tế thị trường định hướng xã hội chủ nghĩa'; thực hiện đường lối đối ngoại: Việt Nam sẵn sàng là bạn, là đối tác tin cậy của các nước trong cộng đồng quốc tế."
            ],
            "breakthroughs": [
                "Lần đầu tiên chính thức xác lập 'Kinh tế thị trường định hướng xã hội chủ nghĩa' là mô hình kinh tế tổng quát của nước ta trong thời kỳ quá độ.",
                "Định nghĩa chuẩn xác Tư tưởng Hồ Chí Minh và chuyển phương châm đối ngoại sang 'sẵn sàng là bạn, là đối tác tin cậy'."
            ],
            "citation": {
                "chapterSection": "Chương 3, Mục II.2.b",
                "printedPage": "296-301",
                "pdfPage": page_to_pdf(296),
                "pageImages": make_page_images([296, 297, 298, 299, 300, 301]),
            },
        },
        {
            "id": "DH-X",
            "romanNumeral": "X",
            "order": 10,
            "name": "Đại hội đại biểu toàn quốc lần thứ X của Đảng",
            "partyNameAtTime": "Đảng Cộng sản Việt Nam",
            "time": "18 - 25/4/2006",
            "year": 2006,
            "location": "Thủ đô Hà Nội",
            "generalSecretary": "Nông Đức Mạnh",
            "chapter": 3,
            "era": "doi-moi-1986-nay",
            "context": (
                "Đất nước đã trải qua 20 năm đổi mới với thế và lực, uy tín quốc tế tăng lên nhiều, song vẫn đối mặt nguy cơ tụt hậu, tham nhũng, lãng phí và thách thức hội nhập quốc tế sâu rộng."
            ),
            "corePolicies": [
                "Chủ đề Đại hội: 'Nâng cao năng lực lãnh đạo và sức chiến đấu của Đảng, phát huy sức mạnh toàn dân tộc, đẩy mạnh toàn diện công cuộc đổi mới, sớm đưa nước ta ra khỏi tình trạng kém phát triển'.",
                "Bổ sung 2 đặc trưng mới của CNXH so với Cương lĩnh 1991: 'Dân giàu, nước mạnh, công bằng, dân chủ, văn minh' và 'Có Nhà nước pháp quyền xã hội chủ nghĩa'.",
                "Làm sáng tỏ bản chất của Đảng: là đội tiên phong của giai cấp công nhân, đồng thời là đội tiên phong của nhân dân lao động và của dân tộc Việt Nam.",
                "Cho phép đảng viên làm kinh tế tư nhân, kể cả tư bản tư nhân (tuân thủ Điều lệ Đảng và pháp luật Nhà nước); đẩy mạnh CNH, HĐH gắn với phát triển kinh tế tri thức; chủ động, tích cực hội nhập kinh tế quốc tế."
            ],
            "breakthroughs": [
                "Bước đột phá tư duy mới nổi bật: Cho phép đảng viên làm kinh tế tư nhân (kể cả tư bản tư nhân).",
                "Khẳng định Đảng là đội tiên phong của cả giai cấp công nhân, nhân dân lao động và dân tộc Việt Nam; gắn CNH, HĐH với kinh tế tri thức."
            ],
            "citation": {
                "chapterSection": "Chương 3, Mục II.2.c",
                "printedPage": "310-314",
                "pdfPage": page_to_pdf(310),
                "pageImages": make_page_images([310, 311, 312, 313, 314]),
            },
        },
        {
            "id": "DH-XI",
            "romanNumeral": "XI",
            "order": 11,
            "name": "Đại hội đại biểu toàn quốc lần thứ XI của Đảng",
            "partyNameAtTime": "Đảng Cộng sản Việt Nam",
            "time": "12 - 19/1/2011",
            "year": 2011,
            "location": "Thủ đô Hà Nội",
            "generalSecretary": "Nguyễn Phú Trọng",
            "chapter": 3,
            "era": "doi-moi-1986-nay",
            "context": (
                "Việt Nam đã ra khỏi tình trạng nước nghèo (từ 2008), bước vào nhóm nước thu nhập trung bình nhưng chất lượng tăng trưởng còn hạn chế; thế giới chịu tác động khủng hoảng tài chính toàn cầu, biến đổi khí hậu và tranh chấp biển đảo."
            ),
            "corePolicies": [
                "Thông qua Cương lĩnh xây dựng đất nước trong thời kỳ quá độ lên CNXH (bổ sung, phát triển năm 2011): bổ sung 2 vấn đề toàn cầu cấp bách (chống khủng bố và ứng phó biến đổi khí hậu), khẳng định 8 đặc trưng của xã hội XHCN và 8 phương hướng cơ bản.",
                "Sửa đổi bài học thứ 5 trong Cương lĩnh: sự lãnh đạo đúng đắn của Đảng là nhân tố hàng đầu 'quyết định' (thay cho 'bảo đảm') thắng lợi của cách mạng Việt Nam.",
                "Thông qua Chiến lược phát triển kinh tế - xã hội 2011–2020 với 3 đột phá chiến lược: (1) Hoàn thiện thể chế KTTT định hướng XHCN; (2) Phát triển nhanh nguồn nhân lực, nhất là nhân lực chất lượng cao; (3) Xây dựng hệ thống kết cấu hạ tầng đồng bộ."
            ],
            "breakthroughs": [
                "Ban hành Cương lĩnh (bổ sung, phát triển năm 2011) với mô hình CNXH gồm 8 đặc trưng và 8 phương hướng cơ bản.",
                "Đề ra 3 đột phá chiến lược xuyên suốt cho thập niên 2011–2020 và các nhiệm kỳ tiếp theo."
            ],
            "citation": {
                "chapterSection": "Chương 3, Mục II.2.d",
                "printedPage": "335-340, 349-350",
                "pdfPage": page_to_pdf(335),
                "pageImages": make_page_images([335, 336, 337, 338, 339, 340, 349, 350]),
            },
        },
        {
            "id": "DH-XII",
            "romanNumeral": "XII",
            "order": 12,
            "name": "Đại hội đại biểu toàn quốc lần thứ XII của Đảng",
            "partyNameAtTime": "Đảng Cộng sản Việt Nam",
            "time": "20 - 28/1/2016",
            "year": 2016,
            "location": "Thủ đô Hà Nội",
            "generalSecretary": "Nguyễn Phú Trọng",
            "chapter": 3,
            "era": "doi-moi-1986-nay",
            "context": (
                "Đất nước đã qua 30 năm đổi mới (1986–2016) với thế và lực tăng lên rõ rệt; tuy nhiên tình hình thế giới, khu vực diễn biến phức tạp và trong nội bộ còn nhiều thách thức về suy thoái tư tưởng, đạo đức, tham nhũng."
            ),
            "corePolicies": [
                "Đại hội 'Đoàn kết - Dân chủ - Kỷ cương - Đổi mới', tổng kết 30 năm đổi mới và đề ra mục tiêu nhiệm vụ 5 năm 2016–2020.",
                "Rút ra kinh nghiệm gắn kết đồng bộ: phát triển kinh tế - xã hội là trung tâm; xây dựng Đảng là then chốt; phát triển văn hóa - nền tảng tinh thần của xã hội; bảo đảm quốc phòng và an ninh là nhiệm vụ trọng yếu, thường xuyên.",
                "Đề ra 6 nhiệm vụ trọng tâm, đứng đầu là tăng cường xây dựng, chỉnh đốn Đảng; ngăn chặn, đẩy lùi sự suy thoái về tư tưởng chính trị, đạo đức, lối sống, biểu hiện 'tự diễn biến', 'tự chuyển hóa' trong nội bộ; tinh gọn bộ máy, đẩy mạnh phòng chống tham nhũng, lãng phí."
            ],
            "breakthroughs": [
                "Xây dựng Đảng không chỉ là then chốt mà nhấn mạnh cả xây dựng, chỉnh đốn Đảng về đạo đức, ngăn chặn 'tự diễn biến', 'tự chuyển hóa'.",
                "Hội nhập quốc tế chủ động, tích cực trên cơ sở giữ vững độc lập, tự chủ, lấy lợi ích quốc gia - dân tộc làm mục tiêu cao nhất."
            ],
            "citation": {
                "chapterSection": "Chương 3, Mục II.2.d",
                "printedPage": "367-371",
                "pdfPage": page_to_pdf(367),
                "pageImages": make_page_images([367, 368, 369, 370, 371]),
            },
        },
        {
            "id": "DH-XIII",
            "romanNumeral": "XIII",
            "order": 13,
            "name": "Đại hội đại biểu toàn quốc lần thứ XIII của Đảng",
            "partyNameAtTime": "Đảng Cộng sản Việt Nam",
            "time": "25/1 - 1/2/2021",
            "year": 2021,
            "location": "Thủ đô Hà Nội",
            "generalSecretary": "Nguyễn Phú Trọng",
            "chapter": 3,
            "era": "doi-moi-1986-nay",
            "context": (
                "Tổng kết 35 năm đổi mới, 30 năm thực hiện Cương lĩnh 1991, 10 năm thực hiện Cương lĩnh 2011; thế giới biến động phức tạp bởi cạnh tranh chiến lược, đại dịch Covid-19, biến đổi khí hậu và Cách mạng công nghiệp lần thứ tư."
            ),
            "corePolicies": [
                "Xác định 3 dấu mốc chiến lược: đến năm 2025 (50 năm giải phóng miền Nam) là nước đang phát triển có công nghiệp theo hướng hiện đại, vượt qua mức thu nhập trung bình thấp; đến năm 2030 (100 năm thành lập Đảng) là nước đang phát triển có công nghiệp hiện đại, thu nhập trung bình cao; đến năm 2045 (100 năm thành lập nước) trở thành nước phát triển, thu nhập cao, theo định hướng XHCN.",
                "Nêu 5 quan điểm chỉ đạo: Kiên định và vận dụng sáng tạo CN Mác - Lênin, tư tưởng HCM; bảo đảm cao nhất lợi ích quốc gia - dân tộc; khơi dậy mạnh mẽ tinh thần yêu nước, khát vọng phát triển đất nước phồn vinh, hạnh phúc, có cơ chế đột phá thu hút trọng dụng nhân tài, ứng dụng thành tựu CMCN 4.0; kết hợp sức mạnh dân tộc với thời đại (nguồn lực con người là quan trọng nhất); xây dựng, chỉnh đốn Đảng toàn diện.",
                "Đề ra 6 nhiệm vụ trọng tâm và 3 đột phá chiến lược (bổ sung quản trị quốc gia hiện đại, phát triển hạ tầng thông tin - viễn thông tạo nền tảng chuyển đổi số quốc gia, kinh tế số, xã hội số)."
            ],
            "breakthroughs": [
                "Khơi dậy mạnh mẽ 'khát vọng phát triển đất nước phồn vinh, hạnh phúc' với tầm nhìn các mốc 2025 – 2030 – 2045.",
                "Lần đầu tiên đưa 'chuyển đổi số quốc gia, kinh tế số, xã hội số', 'Cách mạng công nghiệp lần thứ tư' và 'hệ thống hạ tầng thông tin, viễn thông' vào nhiệm vụ trọng tâm và đột phá chiến lược."
            ],
            "citation": {
                "chapterSection": "Chương 3, Mục II.2.e",
                "printedPage": "386-393",
                "pdfPage": page_to_pdf(386),
                "pageImages": make_page_images([386, 387, 388, 389, 390, 391, 392, 393]),
            },
        },
    ]


def build_comparisons() -> list[dict]:
    return [
        {
            "id": "cmp-cuong-linh-luan-cuong",
            "title": "So sánh Cương lĩnh chính trị đầu tiên (2/1930) và Luận cương chính trị (10/1930)",
            "subtitle": "Đối chiếu đường lối chiến lược, nhiệm vụ, lực lượng, phương pháp và hạn chế giữa hai văn kiện nền tảng năm 1930",
            "chapter": 1,
            "columns": [
                {
                    "key": "cuong_linh_2_1930",
                    "label": "Cương lĩnh chính trị đầu tiên (2/1930)",
                    "subLabel": "Nguyễn Ái Quốc soạn thảo (Chánh cương & Sách lược vắn tắt)",
                },
                {
                    "key": "luan_cuong_10_1930",
                    "label": "Luận cương chính trị (10/1930)",
                    "subLabel": "Trần Phú soạn thảo (Hội nghị TW lần thứ nhất)",
                },
            ],
            "rows": [
                {
                    "criterion": "Hoàn cảnh & Tên Đảng",
                    "cells": {
                        "cuong_linh_2_1930": "Thông qua tại Hội nghị thành lập Đảng (6/1–7/2/1930) ở Cửu Long, Hương Cảng (Hồng Kông). Định tên Đảng là Đảng Cộng sản Việt Nam.",
                        "luan_cuong_10_1930": "Thông qua tại Hội nghị BCH Trung ương lần thứ nhất (14–31/10/1930) ở Hương Cảng (Hồng Kông). Đổi tên thành Đảng Cộng sản Đông Dương.",
                    },
                    "highlightKeywords": ["Đảng Cộng sản Việt Nam", "Đảng Cộng sản Đông Dương"],
                },
                {
                    "criterion": "Phương hướng chiến lược",
                    "cells": {
                        "cuong_linh_2_1930": "Làm 'tư sản dân quyền cách mạng và thổ địa cách mạng để đi tới xã hội cộng sản' (gắn độc lập dân tộc với CNXH).",
                        "luan_cuong_10_1930": "Cách mạng Đông Dương lúc đầu là 'cách mạng tư sản dân quyền' (có tính chất thổ địa và phản đế), sau đó tiếp tục phát triển, bỏ qua thời kỳ TBCN mà tranh đấu thẳng lên con đường XHCN.",
                    },
                    "highlightKeywords": ["tư sản dân quyền", "xã hội cộng sản", "bỏ qua thời kỳ TBCN"],
                },
                {
                    "criterion": "Mâu thuẫn & Nhiệm vụ chủ yếu",
                    "cells": {
                        "cuong_linh_2_1930": "Đánh đổ đế quốc Pháp và bọn phong kiến, làm cho nước Nam hoàn toàn độc lập. Đặt nhiệm vụ chống đế quốc, giải phóng dân tộc lên vị trí hàng đầu.",
                        "luan_cuong_10_1930": "Đánh đổ di tích phong kiến (thổ địa cách mạng triệt để) và đánh đổ đế quốc Pháp; coi hai nhiệm vụ khăng khít nhưng nhấn mạnh 'vấn đề thổ địa là cái cốt của cách mạng tư sản dân quyền'.",
                    },
                    "highlightKeywords": ["hàng đầu", "giải phóng dân tộc", "vấn đề thổ địa là cái cốt"],
                },
                {
                    "criterion": "Lực lượng cách mạng",
                    "cells": {
                        "cuong_linh_2_1930": "Đại đoàn kết dân tộc rộng rãi: công nhân, nông dân là gốc (công nhân lãnh đạo); lôi kéo tiểu tư sản, trí thức, trung nông; đối với phú nông, trung/tiểu địa chủ và tư bản An Nam chưa rõ mặt phản CM thì lợi dụng hoặc trung lập.",
                        "luan_cuong_10_1930": "Chủ yếu dựa vào hai động lực chính là giai cấp vô sản và nông dân (trong đó giai cấp vô sản là động lực chính và mạnh). Chưa thấy khả năng yêu nước của tiểu tư sản, tư sản dân tộc và một bộ phận địa chủ vừa và nhỏ.",
                    },
                    "highlightKeywords": ["đại đoàn kết", "lợi dụng", "trung lập", "vô sản và nông dân"],
                },
                {
                    "criterion": "Vai trò lãnh đạo & Phương pháp CM",
                    "cells": {
                        "cuong_linh_2_1930": "Lãnh đạo: Đảng Cộng sản (đội tiên phong của giai cấp vô sản). Phương pháp: Bạo lực cách mạng của quần chúng, không đi vào đường thỏa hiệp.",
                        "luan_cuong_10_1930": "Lãnh đạo: Đảng Cộng sản có đường chính trị đúng, kỷ luật tập trung. Phương pháp: 'Võ trang bạo động' để giành chính quyền cho công nông ('theo khuôn phép nhà binh').",
                    },
                    "highlightKeywords": ["bạo lực cách mạng", "võ trang bạo động"],
                },
                {
                    "criterion": "Quan hệ với cách mạng thế giới",
                    "cells": {
                        "cuong_linh_2_1930": "Cách mạng Việt Nam là một bộ phận khăng khít của cách mạng vô sản thế giới; đồng thời thực hành liên lạc với các dân tộc bị áp bức và vô sản thế giới (nhất là vô sản Pháp).",
                        "luan_cuong_10_1930": "Cách mạng Đông Dương là một bộ phận của cách mạng vô sản thế giới; giai cấp vô sản Đông Dương phải đoàn kết gắn bó với vô sản thế giới (trước hết là vô sản Pháp) và phong trào CM thuộc địa.",
                    },
                    "highlightKeywords": ["bộ phận", "cách mạng vô sản thế giới"],
                },
                {
                    "criterion": "Đánh giá & Hạn chế lịch sử",
                    "cells": {
                        "cuong_linh_2_1930": "Đúng đắn, sáng tạo, phù hợp thực tiễn Việt Nam (nắm đúng mâu thuẫn dân tộc là chủ yếu, xây dựng khối đại đoàn kết toàn dân tộc).",
                        "luan_cuong_10_1930": "Cơ bản thống nhất về phương hướng chiến lược, nhưng có 2 hạn chế tả khuynh: (1) Không đặt giải phóng dân tộc lên hàng đầu mà nặng về đấu tranh giai cấp, ruộng đất; (2) Không đề ra chiến lược liên minh dân tộc rộng rãi.",
                    },
                    "highlightKeywords": ["sáng tạo", "tả khuynh", "giải phóng dân tộc"],
                },
            ],
            "keyTakeaway": (
                "Cả hai văn kiện đều thống nhất về phương hướng chiến lược (làm CM tư sản dân quyền tiến lên XHCN), vai trò lãnh đạo của Đảng và con đường bạo lực cách mạng. "
                "Điểm khác biệt cốt lõi nằm ở: (1) Xác định nhiệm vụ hàng đầu (Cương lĩnh 2/1930 đặt giải phóng dân tộc lên hàng đầu; Luận cương 10/1930 nặng về thổ địa và đấu tranh giai cấp) và "
                "(2) Lực lượng cách mạng (Cương lĩnh tập hợp rộng rãi toàn dân tộc; Luận cương thu hẹp chỉ có công nhân và nông dân). Từ Hội nghị TW tháng 11/1939 và TW 8 (5/1941), Đảng đã trở lại và phát triển tư tưởng đúng đắn của Cương lĩnh 2/1930."
            ),
            "citation": {
                "chapterSection": "Chương 1, Mục I.3.c & Mục II.1.a–b",
                "printedPage": "64-68, 75-78",
                "pageImages": make_page_images([64, 65, 66, 67, 68, 75, 76, 77, 78]),
            },
        },
        {
            "id": "cmp-4-chien-luoc-my",
            "title": "So sánh 4 chiến lược chiến tranh của đế quốc Mỹ ở miền Nam (1954 – 1973)",
            "subtitle": "Hệ thống hóa âm mưu, lực lượng, thủ đoạn và các thắng lợi tiêu biểu của quân dân ta làm phá sản từng chiến lược",
            "chapter": 2,
            "columns": [
                {
                    "key": "don_phuong",
                    "label": "Chiến tranh đơn phương",
                    "subLabel": "1954 – 1960 (Tổng thống Eisenhower)",
                },
                {
                    "key": "dac_biet",
                    "label": "Chiến tranh đặc biệt",
                    "subLabel": "1961 – 1965 (Kennedy – Johnson)",
                },
                {
                    "key": "cuc_bo",
                    "label": "Chiến tranh cục bộ",
                    "subLabel": "1965 – 1968 (Tổng thống L. Johnson)",
                },
                {
                    "key": "viet_nam_hoa",
                    "label": "Việt Nam hóa chiến tranh",
                    "subLabel": "1969 – 1973 (Tổng thống R. Nixon)",
                },
            ],
            "rows": [
                {
                    "criterion": "Thời gian & Bối cảnh",
                    "cells": {
                        "don_phuong": "1954 – 1960: Ngay sau Hiệp định Giơnevơ (7/1954), Mỹ hất cẳng Pháp, dựng chính quyền Ngô Đình Diệm (từ chối hiệp thương tổng tuyển cử).",
                        "dac_biet": "1961 – 1965: Sau khi phong trào Đồng khởi (1959–1960) làm lung lay chính quyền Diệm, Mỹ chuyển sang chiến lược nằm trong 'Phản ứng linh hoạt'.",
                        "cuc_bo": "1965 – 1968: Khi 'Chiến tranh đặc biệt' phá sản hoàn toàn đầu 1965, Mỹ trực tiếp đổ quân viễn chinh vào Đà Nẵng (8/3/1965) và mở chiến tranh phá hoại miền Bắc lần 1.",
                        "viet_nam_hoa": "1969 – 1973: Sau đòn Tổng tiến công Tết Mậu Thân 1968 làm phá sản 'Chiến tranh cục bộ', Mỹ thực hiện Học thuyết Nixon rút dần quân Mỹ nhưng vẫn bám giữ miền Nam.",
                    },
                    "highlightKeywords": ["1954 – 1960", "1961 – 1965", "1965 – 1968", "1969 – 1973"],
                },
                {
                    "criterion": "Âm mưu & Lực lượng chủ yếu",
                    "cells": {
                        "don_phuong": "Biến miền Nam thành thuộc địa kiểu mới, căn cứ quân sự, chia cắt lâu dài đất nước. Lực lượng: Chính quyền tay sai Ngô Đình Diệm và quân đội Sài Gòn gần nửa triệu người với cố vấn và vũ khí Mỹ.",
                        "dac_biet": "Chiến tranh xâm lược thực dân mới theo công thức 'cố vấn, vũ khí Mỹ + quân chủ lực Việt Nam Cộng hòa' ('dùng người Việt đánh người Việt').",
                        "cuc_bo": "Chiến tranh xâm lược thực dân mới quy mô lớn nhất từ sau Thế chiến II: Quân chiến đấu Mỹ và quân đồng minh (chư hầu) đóng vai trò chủ yếu, quân đội Sài Gòn hỗ trợ và bình định.",
                        "viet_nam_hoa": "Dùng quân đội Sài Gòn làm lực lượng chủ yếu (xương sống) phối hợp hỏa lực, không quân, hải quân và cố vấn Mỹ ('dùng người Việt Nam đánh người Việt Nam', mở rộng 'Đông Dương hóa chiến tranh').",
                    },
                    "highlightKeywords": ["thuộc địa kiểu mới", "dùng người Việt đánh người Việt", "quân chiến đấu Mỹ", "Học thuyết Nixon"],
                },
                {
                    "criterion": "Thủ đoạn & Kế hoạch quân sự",
                    "cells": {
                        "don_phuong": "Thi hành quốc sách 'tố cộng, diệt cộng', lập 'khu trù mật', 'khu dinh điền'; ban hành Luật 10/59 (5/1959) lê máy chém giết hại người yêu nước.",
                        "dac_biet": "Triển khai kế hoạch Staley–Taylor (bình định trong 18 tháng) và Johnson–McNamara (bình định trong 2 năm); coi lập 17.000 'ấp chiến lược' là quốc sách; dùng chiến thuật 'trực thăng vận', 'thiết xa vận'.",
                        "cuc_bo": "Tăng quân Mỹ lên 48 vạn (cuối 1967); mở 2 cuộc phản công chiến lược mùa khô (1965–1966 và 1966–1967) với chiến thuật 'tìm diệt' và 'bình định'; đánh phá miền Bắc bằng không quân và hải quân.",
                        "viet_nam_hoa": "Rút dần quân Mỹ nhưng tăng cường viện trợ xây dựng ngụy quân đông và hiện đại; bình định cấp tốc nông thôn; mở rộng chiến tranh sang Campuchia (1970) và Lào (1971); ngoại giao hòa hoãn với Liên Xô, Trung Quốc; đánh phá miền Bắc lần 2 (1972).",
                    },
                    "highlightKeywords": ["Luật 10/59", "ấp chiến lược", "trực thăng vận", "tìm diệt", "bình định cấp tốc"],
                },
                {
                    "criterion": "Chủ trương của Đảng & Thắng lợi của ta",
                    "cells": {
                        "don_phuong": "Chuyển từ đấu tranh chính trị sang kết hợp bạo lực cách mạng (Nghị quyết TW 15, 1/1959). Thắng lợi đỉnh cao: Phong trào Đồng khởi (17/1/1960 ở Bến Tre), lập Mặt trận Dân tộc giải phóng miền Nam VN (20/12/1960).",
                        "dac_biet": "Đấu tranh trên 3 vùng chiến lược bằng 3 mũi giáp công (quân sự, chính trị, binh vận), phá 'ấp chiến lược'. Chiến thắng: Ấp Bắc (1/1963), Bình Giã (12/1964), Ba Gia (5/1965), Đồng Xoài (7/1965).",
                        "cuc_bo": "Nghị quyết TW 11, 12 (1965) phát động chống Mỹ toàn quốc. Chiến thắng: Núi Thành (5/1965), Vạn Tường (8/1965 - mở đầu cao trào 'Tìm Mỹ mà đánh'), đánh bại 2 mùa khô, đỉnh cao Tổng tiến công Tết Mậu Thân 1968.",
                        "viet_nam_hoa": "Chủ trương 'đánh cho Mỹ cút, đánh cho ngụy nhào', kết hợp vừa đánh vừa đàm. Thắng lợi: Đường 9 – Nam Lào / Lam Sơn 719 (1971), Tiến công chiến lược Xuân–Hè 1972, 'Điện Biên Phủ trên không' (12/1972), buộc Mỹ ký Hiệp định Pari (27/1/1973).",
                    },
                    "highlightKeywords": ["Đồng khởi", "Ấp Bắc", "Vạn Tường", "Tết Mậu Thân 1968", "Điện Biên Phủ trên không", "Hiệp định Pari"],
                },
            ],
            "keyTakeaway": (
                "Cả 4 chiến lược đều là hình thức chiến tranh xâm lược thực dân mới của đế quốc Mỹ. Điểm chuyển biến then chốt cần nhớ khi làm bài thi: "
                "Đồng khởi (1960) đánh bại 'Chiến tranh đơn phương'; Ấp Bắc & Bình Giã–Ba Gia–Đồng Xoài làm phá sản 'Chiến tranh đặc biệt'; "
                "Vạn Tường mở đầu cao trào đánh Mỹ và Tết Mậu Thân 1968 làm phá sản 'Chiến tranh cục bộ' buộc Mỹ ngồi vào bàn đàm phán Paris; "
                "Xuân–Hè 1972 và 'Điện Biên Phủ trên không' (12/1972) buộc Mỹ ký Hiệp định Paris (27/1/1973), rút hết quân viễn chinh khỏi Việt Nam."
            ),
            "citation": {
                "chapterSection": "Chương 2, Mục II.1.a–b & II.2.a–c",
                "printedPage": "186-192, 200-228",
                "pageImages": make_page_images([187, 191, 192, 201, 204, 206, 214, 218, 224, 227, 228]),
            },
        },
        {
            "id": "cmp-dai-hoi-iv-xiii",
            "title": "Quan điểm chỉ đạo nổi bật qua các kỳ Đại hội Đảng (Đại hội IV – Đại hội XIII)",
            "subtitle": "Hệ thống hóa tiến trình phát triển tư duy lý luận và đường lối lãnh đạo từ sau thống nhất đất nước (1976) đến Đại hội XIII (2021)",
            "chapter": 3,
            "columns": [
                {
                    "key": "time_leader",
                    "label": "Thời gian & Tổng Bí thư",
                    "subLabel": "Địa điểm: Hà Nội",
                },
                {
                    "key": "core_policies",
                    "label": "Quan điểm chỉ đạo & Đường lối nổi bật",
                    "subLabel": "Trọng tâm Kinh tế – Xã hội – Xây dựng Đảng",
                },
                {
                    "key": "historical_significance",
                    "label": "Dấu ấn / Văn kiện trọng tâm",
                    "subLabel": "Từ khóa hay thi KMA",
                },
            ],
            "rows": [
                {
                    "criterion": "Đại hội IV (1976)",
                    "cells": {
                        "time_leader": "14 – 20/12/1976 | Tổng Bí thư: Lê Duẩn",
                        "core_policies": "Đổi tên Đảng Lao động VN thành Đảng Cộng sản VN. Tiến hành đồng thời 3 cuộc cách mạng (CM KH-KT là then chốt). Ưu tiên phát triển công nghiệp nặng hợp lý trên cơ sở phát triển nông nghiệp và công nghiệp nhẹ; Kế hoạch 5 năm (1976–1980).",
                        "historical_significance": "Đại hội toàn thắng, đưa cả nước quá độ lên CNXH. Hạn chế: nóng vội, duy trì cơ chế tập trung quan liêu bao cấp.",
                    },
                    "highlightKeywords": ["Đảng Cộng sản Việt Nam", "3 cuộc cách mạng", "công nghiệp nặng"],
                },
                {
                    "criterion": "Đại hội V (1982)",
                    "cells": {
                        "time_leader": "27 – 31/3/1982 | Tổng Bí thư: Lê Duẩn",
                        "core_policies": "Xác định nước ta đang ở 'chặng đường đầu tiên' của thời kỳ quá độ. Hai nhiệm vụ chiến lược: xây dựng thành công CNXH và bảo vệ vững chắc Tổ quốc. Coi nông nghiệp là mặt trận hàng đầu, kết hợp nông nghiệp - công nghiệp hàng tiêu dùng - công nghiệp nặng.",
                        "historical_significance": "Bước chuyển tư duy sang chặng đường đầu tiên; sau ĐH V có Hội nghị TW 8 (6/1985) đột phá giá - lương - tiền.",
                    },
                    "highlightKeywords": ["chặng đường đầu tiên", "hai nhiệm vụ chiến lược", "nông nghiệp là mặt trận hàng đầu"],
                },
                {
                    "criterion": "Đại hội VI (1986)",
                    "cells": {
                        "time_leader": "15 – 18/12/1986 | Tổng Bí thư: Nguyễn Văn Linh",
                        "core_policies": "Nhìn thẳng vào sự thật, đánh giá đúng sự thật, nói rõ sự thật. Khởi xướng Đổi mới toàn diện (trọng tâm đổi mới tư duy kinh tế): phát triển kinh tế nhiều thành phần, xóa bỏ cơ chế tập trung bao cấp, chuyển sang hạch toán kinh doanh; tập trung 3 chương trình kinh tế lớn (lương thực-thực phẩm, hàng tiêu dùng, hàng xuất khẩu). Bài học đầu tiên: 'Lấy dân làm gốc'.",
                        "historical_significance": "Đại hội mở đầu công cuộc Đổi mới toàn diện đất nước; phương châm 'dân biết, dân bàn, dân làm, dân kiểm tra'.",
                    },
                    "highlightKeywords": ["Nguyễn Văn Linh", "Đổi mới toàn diện", "lấy dân làm gốc", "3 chương trình kinh tế lớn"],
                },
                {
                    "criterion": "Đại hội VII (1991)",
                    "cells": {
                        "time_leader": "24 – 27/6/1991 | Tổng Bí thư: Đỗ Mười",
                        "core_policies": "Thông qua Cương lĩnh năm 1991 (6 đặc trưng, 7 phương hướng, 5 bài học) và Chiến lược ổn định phát triển KT-XH đến năm 2000. Lần đầu khẳng định lấy chủ nghĩa Mác - Lênin và tư tưởng Hồ Chí Minh làm nền tảng tư tưởng, kim chỉ nam cho hành động. Kinh tế hàng hóa nhiều thành phần theo cơ chế thị trường có sự quản lý của Nhà nước theo định hướng XHCN.",
                        "historical_significance": "Đại hội 'Trí tuệ - Đổi mới, Dân chủ - Kỷ cương - Đoàn kết'; giương cao ngọn cờ Tư tưởng Hồ Chí Minh.",
                    },
                    "highlightKeywords": ["Cương lĩnh 1991", "Tư tưởng Hồ Chí Minh", "kinh tế hàng hóa nhiều thành phần"],
                },
                {
                    "criterion": "Đại hội VIII (1996)",
                    "cells": {
                        "time_leader": "28/6 – 1/7/1996 | Tổng Bí thư: Đỗ Mười",
                        "core_policies": "Tổng kết 10 năm đổi mới (nước ta đã ra khỏi khủng hoảng KT-XH), chuyển sang thời kỳ mới: đẩy mạnh công nghiệp hóa, hiện đại hóa (CNH, HĐH). Khoa học và công nghệ là động lực; nguồn lực con người là yếu tố cơ bản; xây dựng Đảng là nhiệm vụ then chốt.",
                        "historical_significance": "Bước ngoặt mở đầu thời kỳ đẩy mạnh CNH, HĐH; bổ sung mục tiêu 'Dân giàu, nước mạnh, xã hội công bằng, văn minh'.",
                    },
                    "highlightKeywords": ["ra khỏi khủng hoảng", "đẩy mạnh CNH, HĐH", "khoa học và công nghệ là động lực"],
                },
                {
                    "criterion": "Đại hội IX (2001)",
                    "cells": {
                        "time_leader": "19 – 22/4/2001 | Tổng Bí thư: Nông Đức Mạnh",
                        "core_policies": "Xác lập mô hình kinh tế tổng quát là 'Nền kinh tế thị trường định hướng xã hội chủ nghĩa'. Định nghĩa đầy đủ Tư tưởng Hồ Chí Minh và làm rõ nội hàm 'bỏ qua chế độ TBCN'. Chiến lược phát triển KT-XH 2001–2010 hướng tới 2020 cơ bản thành nước công nghiệp. Đối ngoại: 'Việt Nam sẵn sàng là bạn, là đối tác tin cậy'.",
                        "historical_significance": "Đại hội mở đầu thế kỷ XXI; xác lập mô hình Kinh tế thị trường định hướng XHCN.",
                    },
                    "highlightKeywords": ["kinh tế thị trường định hướng XHCN", "Tư tưởng Hồ Chí Minh", "đối tác tin cậy"],
                },
                {
                    "criterion": "Đại hội X (2006)",
                    "cells": {
                        "time_leader": "18 – 25/4/2006 | Tổng Bí thư: Nông Đức Mạnh",
                        "core_policies": "Bổ sung 2 đặc trưng CNXH ('Dân giàu, nước mạnh, công bằng, dân chủ, văn minh'; 'Nhà nước pháp quyền XHCN'). Làm rõ bản chất Đảng là đội tiên phong của GCCN, nhân dân lao động và dân tộc VN. Cho phép đảng viên làm kinh tế tư nhân (kể cả tư bản tư nhân). Gắn CNH, HĐH với kinh tế tri thức; chủ động tích cực hội nhập kinh tế quốc tế.",
                        "historical_significance": "Đột phá cho phép đảng viên làm kinh tế tư nhân; Hội nghị TW 4 khóa X (2007) ra Chiến lược biển VN đến 2020.",
                    },
                    "highlightKeywords": ["đảng viên làm kinh tế tư nhân", "kinh tế tri thức", "Nhà nước pháp quyền"],
                },
                {
                    "criterion": "Đại hội XI (2011)",
                    "cells": {
                        "time_leader": "12 – 19/1/2011 | Tổng Bí thư: Nguyễn Phú Trọng",
                        "core_policies": "Thông qua Cương lĩnh (bổ sung, phát triển năm 2011) với 8 đặc trưng và 8 phương hướng cơ bản; sửa đổi bài học 5: sự lãnh đạo đúng đắn của Đảng là nhân tố hàng đầu 'quyết định' thắng lợi. Đề ra 3 đột phá chiến lược (thể chế KTTT định hướng XHCN; nhân lực chất lượng cao; kết cấu hạ tầng đồng bộ) trong Chiến lược 2011–2020.",
                        "historical_significance": "Ban hành Cương lĩnh 2011 và 3 đột phá chiến lược; bổ sung thách thức toàn cầu (khủng bố, biến đổi khí hậu).",
                    },
                    "highlightKeywords": ["Cương lĩnh 2011", "8 đặc trưng", "3 đột phá chiến lược"],
                },
                {
                    "criterion": "Đại hội XII (2016)",
                    "cells": {
                        "time_leader": "20 – 28/1/2016 | Tổng Bí thư: Nguyễn Phú Trọng",
                        "core_policies": "Tổng kết 30 năm đổi mới; xác định KT-XH là trung tâm, xây dựng Đảng là then chốt, văn hóa là nền tảng tinh thần, quốc phòng an ninh là trọng yếu thường xuyên. Đứng đầu 6 nhiệm vụ trọng tâm là tăng cường xây dựng, chỉnh đốn Đảng, ngăn chặn suy thoái tư tưởng chính trị, đạo đức, lối sống và biểu hiện 'tự diễn biến', 'tự chuyển hóa'.",
                        "historical_significance": "Đại hội 'Đoàn kết - Dân chủ - Kỷ cương - Đổi mới'; quyết liệt phòng chống tham nhũng, 'tự diễn biến', 'tự chuyển hóa'.",
                    },
                    "highlightKeywords": ["tự diễn biến", "tự chuyển hóa", "6 nhiệm vụ trọng tâm", "chỉnh đốn Đảng"],
                },
                {
                    "criterion": "Đại hội XIII (2021)",
                    "cells": {
                        "time_leader": "25/1 – 1/2/2021 | Tổng Bí thư: Nguyễn Phú Trọng",
                        "core_policies": "Đề ra tầm nhìn chiến lược 3 dấu mốc (2025 – 2030 – 2045) phấn đấu đến giữa thế kỷ XXI Việt Nam trở thành nước phát triển, thu nhập cao, theo định hướng XHCN. Khơi dậy mạnh mẽ khát vọng phát triển đất nước phồn vinh, hạnh phúc; có cơ chế đột phá thu hút trọng dụng nhân tài; ứng dụng mạnh mẽ CMCN 4.0, thực hiện chuyển đổi số quốc gia, phát triển kinh tế số, xã hội số; lấy nguồn lực con người là quan trọng nhất.",
                        "historical_significance": "Cập nhật mới nhất trong Giáo trình 2021: tầm nhìn 2025–2030–2045, CMCN 4.0, chuyển đổi số quốc gia & quản trị quốc gia hiện đại.",
                    },
                    "highlightKeywords": ["khát vọng phát triển", "2025", "2030", "2045", "chuyển đổi số quốc gia", "CMCN 4.0"],
                },
            ],
            "keyTakeaway": (
                "Bảng đối chiếu cho thấy mạch phát triển liên tục trong tư duy của Đảng từ 1976 đến 2021: "
                "Từ kế hoạch hóa tập trung bao cấp (ĐH IV) → nhận thức 'chặng đường đầu tiên' (ĐH V) → Đổi mới toàn diện (ĐH VI) → Cương lĩnh 1991 & Tư tưởng Hồ Chí Minh (ĐH VII) → Đẩy mạnh CNH, HĐH (ĐH VIII) → Kinh tế thị trường định hướng XHCN (ĐH IX) → Đảng viên làm kinh tế tư nhân & kinh tế tri thức (ĐH X) → Cương lĩnh 2011 & 3 đột phá chiến lược (ĐH XI) → Chỉnh đốn Đảng chống 'tự diễn biến', 'tự chuyển hóa' (ĐH XII) → Khát vọng phát triển 2030–2045 & Chuyển đổi số quốc gia (ĐH XIII)."
            ),
            "citation": {
                "chapterSection": "Chương 3, Mục I.1–2 & Mục II.1–2",
                "printedPage": "242-246, 251-255, 260-264, 272-277, 285-288, 296-301, 310-314, 335-350, 367-371, 386-393",
                "pageImages": make_page_images([242, 251, 260, 272, 285, 296, 310, 335, 367, 386]),
            },
        },
    ]


def main():
    congresses = build_congresses()
    comparisons = build_comparisons()

    with open(OUT_DIR / "congresses.json", "w", encoding="utf-8") as f:
        json.dump(congresses, f, ensure_ascii=False, indent=2)

    with open(OUT_DIR / "comparisons.json", "w", encoding="utf-8") as f:
        json.dump(comparisons, f, ensure_ascii=False, indent=2)

    print(f"Wrote {len(congresses)} congresses to public/data/congresses.json")
    print(f"Wrote {len(comparisons)} comparison tables to public/data/comparisons.json")


if __name__ == "__main__":
    main()
