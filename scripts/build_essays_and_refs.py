# -*- coding: utf-8 -*-
"""Master builder and validator for essays.json, flashcards.json, congresses.json, comparisons.json."""

import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from essays_data_part1 import ESSAYS_PART_1, page_to_pdf  # noqa: E402
from essays_data_part2 import ESSAYS_PART_2  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
OUT_DIR = ROOT / "public" / "data"
TEXTBOOK_PATH = ROOT / "data" / "raw" / "textbook_pages.json"
OUT_DIR.mkdir(parents=True, exist_ok=True)


def fc(
    fid: str,
    front: str,
    back: str,
    date_label: str,
    sort_year: int,
    chapter: int,
    ftype: str,
    printed_page: str,
    img_page: int,
    congress_tag: str | None = None,
) -> dict:
    item = {
        "id": fid,
        "front": front,
        "back": back,
        "dateLabel": date_label,
        "sortYear": sort_year,
        "chapter": chapter,
        "type": ftype,
        "printedPage": printed_page,
        "pageImage": f"/textbook_pages/p{img_page:03d}.webp",
    }
    if congress_tag:
        item["congressTag"] = congress_tag
    return item


def build_flashcards() -> list[dict]:
    cards = [
        # Chương nhập môn (0)
        fc(
            "FC01",
            "Đối tượng nghiên cứu của khoa học Lịch sử Đảng Cộng sản Việt Nam là gì?",
            "Sự ra đời, phát triển và hoạt động lãnh đạo của Đảng qua các thời kỳ lịch sử (gồm sự kiện lịch sử Đảng, Cương lĩnh/đường lối, tổ chức thực tiễn và công tác xây dựng Đảng).",
            "Chương nhập môn",
            1930,
            0,
            "nhan-vat-khai-niem",
            "13-17",
            13,
        ),
        fc(
            "FC02",
            "Hai phương pháp nghiên cứu cơ bản nhất của môn Lịch sử Đảng Cộng sản Việt Nam là gì?",
            "Phương pháp lịch sử (tái hiện tiến trình cụ thể, sinh động, không gian, thời gian) và Phương pháp logic (khái quát bản chất, quy luật, khuynh hướng chung) trên nền tảng CNDV biện chứng và CNDV lịch sử.",
            "Chương nhập môn",
            1930,
            0,
            "nhan-vat-khai-niem",
            "24-27",
            25,
        ),
        # Chương 1 (1930 - 1945)
        fc(
            "FC03",
            "Sự kiện 1/9/1858 và Hiệp ước Patơnốt (6/6/1884) đánh dấu điều gì?",
            "1/9/1858 thực dân Pháp nổ súng xâm lược Việt Nam tại Đà Nẵng. 6/6/1884 với Hiệp ước Patơnốt, triều đình nhà Nguyễn đầu hàng hoàn toàn, Việt Nam trở thành nước thuộc địa nửa phong kiến.",
            "06/06/1884",
            1884,
            1,
            "moc-thoi-gian",
            "38",
            38,
        ),
        fc(
            "FC04",
            "Hai cuộc khai thác thuộc địa của thực dân Pháp ở Đông Dương diễn ra vào thời gian nào?",
            "Lần thứ nhất: 1897 – 1914. Lần thứ hai: 1919 – 1929 (làm phân hóa sâu sắc xã hội Việt Nam và hình thành giai cấp công nhân, tư sản, tiểu tư sản).",
            "1897 - 1929",
            1897,
            1,
            "moc-thoi-gian",
            "39",
            39,
        ),
        fc(
            "FC05",
            "Ngày 5/6/1911 diễn ra sự kiện lịch sử trọng đại nào?",
            "Nguyễn Tất Thành rời bến cảng Nhà Rồng (Sài Gòn) ra đi tìm đường cứu nước, giải phóng dân tộc.",
            "05/06/1911",
            1911,
            1,
            "moc-thoi-gian",
            "50",
            50,
        ),
        fc(
            "FC06",
            "Ngày 18/6/1919, Nguyễn Ái Quốc gửi văn kiện gì tới Hội nghị Vécxây (Pháp)?",
            "Bản Yêu sách của nhân dân An Nam (gồm 8 điểm đòi quyền tự do, dân chủ, bình đẳng cho nhân dân Việt Nam), tạo tiếng vang lớn và giúp Người nhận rõ bản chất giả dối của đế quốc.",
            "18/06/1919",
            1919,
            1,
            "van-kien",
            "50-51",
            50,
        ),
        fc(
            "FC07",
            "Sự kiện tháng 7/1920 đánh dấu bước ngoặt quyết định trong nhận thức của Nguyễn Ái Quốc là gì?",
            "Đọc 'Sơ thảo lần thứ nhất những luận cương về vấn đề dân tộc và vấn đề thuộc địa' của V.I. Lênin đăng trên báo Nhân đạo (L'Humanité), tìm thấy con đường cứu nước là cách mạng vô sản.",
            "07/1920",
            1920,
            1,
            "moc-thoi-gian",
            "51",
            51,
        ),
        fc(
            "FC08",
            "Tại Đại hội lần thứ XVIII Đảng Xã hội Pháp ở Tua (12/1920), Nguyễn Ái Quốc đã có quyết định lịch sử gì?",
            "Bỏ phiếu tán thành gia nhập Quốc tế III (Quốc tế Cộng sản) và tham gia sáng lập Đảng Cộng sản Pháp, trở thành người cộng sản đầu tiên của Việt Nam.",
            "12/1920",
            1920,
            1,
            "moc-thoi-gian",
            "51",
            51,
        ),
        fc(
            "FC09",
            "Tháng 6/1925, Nguyễn Ái Quốc thành lập tổ chức nào ở Quảng Châu và ra tờ báo gì?",
            "Thành lập Hội Việt Nam Cách mạng Thanh niên (nòng cốt là Cộng sản đoàn) và xuất bản báo Thanh niên (số đầu ngày 21/6/1925) — đánh dấu sự ra đời của báo chí cách mạng Việt Nam.",
            "06/1925",
            1925,
            1,
            "moc-thoi-gian",
            "55-56",
            55,
        ),
        fc(
            "FC10",
            "Tác phẩm 'Đường cách mệnh' (1927) có vị trí như thế nào?",
            "Là tập hợp các bài giảng của Nguyễn Ái Quốc tại Quảng Châu, cuốn sách chính trị đầu tiên của cách mạng Việt Nam, chuẩn bị trực tiếp về tư tưởng, chính trị và tổ chức cho sự ra đời của Đảng.",
            "1927",
            1927,
            1,
            "van-kien",
            "53, 57",
            57,
        ),
        fc(
            "FC11",
            "Phong trào 'Vô sản hóa' (từ ngày 28/9/1928) có ý nghĩa gì?",
            "Do Kỳ bộ Bắc Kỳ Hội Việt Nam Cách mạng Thanh niên phát động, đưa cán bộ vào nhà máy, hầm mỏ, đồn điền cùng lao động và tuyên truyền tư tưởng vô sản, rèn luyện cán bộ và phát triển phong trào công nhân.",
            "28/09/1928",
            1928,
            1,
            "moc-thoi-gian",
            "55",
            55,
        ),
        fc(
            "FC12",
            "Ba tổ chức cộng sản ra đời ở Việt Nam năm 1929 theo đúng thứ tự thời gian và địa bàn là gì?",
            "1) Đông Dương Cộng sản Đảng (17/6/1929, Bắc Kỳ); 2) Đông Dương Cộng sản Liên đoàn (9/1929, Trung Kỳ); 3) An Nam Cộng sản Đảng (11/1929, Nam Kỳ).",
            "1929",
            1929,
            1,
            "moc-thoi-gian",
            "59-60",
            59,
        ),
        fc(
            "FC13",
            "Hội nghị thành lập Đảng Cộng sản Việt Nam (6/1 – 7/2/1930) diễn ra ở đâu và thông qua văn kiện nào?",
            "Diễn ra tại Cửu Long (Hương Cảng, Hồng Kông) dưới sự chủ trì của Nguyễn Ái Quốc; thông qua Chánh cương vắn tắt, Sách lược vắn tắt (hợp thành Cương lĩnh chính trị đầu tiên), Chương trình tóm tắt và Điều lệ vắn tắt.",
            "03/02/1930",
            1930,
            1,
            "van-kien",
            "61-64",
            61,
        ),
        fc(
            "FC14",
            "Nội dung cốt lõi về nhiệm vụ hàng đầu và lực lượng trong Cương lĩnh chính trị đầu tiên (2/1930) là gì?",
            "Đặt nhiệm vụ chống đế quốc Pháp, giành độc lập dân tộc lên hàng đầu; lực lượng là công nhân, nông dân làm gốc, lôi kéo tiểu tư sản, trí thức, trung nông và lợi dụng hoặc trung lập phú nông, trung tiểu địa chủ, tư sản An Nam chưa phản cách mạng.",
            "02/1930",
            1930,
            1,
            "van-kien",
            "65-67",
            65,
        ),
        fc(
            "FC15",
            "Đỉnh cao của phong trào cách mạng 1930–1931 là sự kiện nào?",
            "Sự ra đời của chính quyền Xô viết Nghệ - Tĩnh (9/1930) dưới hình thức ủy ban tự quản của Nông hội đỏ, thực hiện chuyên chính với kẻ thù, dân chủ với quần chúng nhân dân.",
            "09/1930",
            1930,
            1,
            "moc-thoi-gian",
            "73-74",
            73,
        ),
        fc(
            "FC16",
            "Hội nghị Ban Chấp hành Trung ương lần thứ nhất (10/1930) quyết định những nội dung lớn nào?",
            "Họp tại Hương Cảng, đổi tên Đảng thành Đảng Cộng sản Đông Dương, bầu đồng chí Trần Phú làm Tổng Bí thư và thông qua Luận cương chính trị tháng 10/1930 (nặng về thổ địa và đấu tranh giai cấp).",
            "10/1930",
            1930,
            1,
            "hoi-nghi-tw",
            "75-78",
            75,
        ),
        fc(
            "FC17",
            "Đại hội đại biểu toàn quốc lần thứ I của Đảng (DH-I) họp khi nào, ở đâu, ai làm Tổng Bí thư?",
            "Tháng 3/1935 tại Ma Cao (Trung Quốc); bầu đồng chí Lê Hồng Phong làm Tổng Bí thư; đánh dấu sự phục hồi hệ thống tổ chức Đảng sau khủng bố trắng.",
            "03/1935",
            1935,
            1,
            "dai-hoi",
            "82-83",
            82,
            "DH-I",
        ),
        fc(
            "FC18",
            "Phong trào dân chủ 1936–1939 có mục tiêu và hình thức đấu tranh đặc trưng gì?",
            "Chống bọn phản động thuộc địa và tay sai, đòi tự do, dân sinh, dân chủ, cơm áo, hòa bình; thành lập Mặt trận Dân chủ Đông Dương; kết hợp đấu tranh công khai, hợp pháp (báo chí, nghị trường) với bí mật.",
            "1936 - 1939",
            1936,
            1,
            "hoi-nghi-tw",
            "85-86",
            85,
        ),
        fc(
            "FC19",
            "Hội nghị Trung ương 8 (5/1941) do Nguyễn Ái Quốc chủ trì tại Pác Bó có quyết định bước ngoặt gì?",
            "Đặt nhiệm vụ giải phóng dân tộc lên hàng đầu ('quyền lợi của bộ phận, của giai cấp phải đặt dưới sự sinh tử, tồn vong của quốc gia, dân tộc'), tạm gác khẩu hiệu cách mạng ruộng đất, lập Mặt trận Việt Minh, bầu đồng chí Trường Chinh làm Tổng Bí thư.",
            "05/1941",
            1941,
            1,
            "hoi-nghi-tw",
            "95-96",
            95,
        ),
        fc(
            "FC20",
            "Ngày 22/12/1944 gắn với sự kiện quân sự lịch sử nào?",
            "Thành lập Đội Việt Nam tuyên truyền giải phóng quân tại Cao Bằng (theo Chỉ thị của lãnh tụ Hồ Chí Minh), ngay sau đó thắng hai trận Phai Khắt (25/12) và Nà Ngần (26/12/1944).",
            "22/12/1944",
            1944,
            1,
            "moc-thoi-gian",
            "104",
            104,
        ),
        fc(
            "FC21",
            "Chỉ thị 'Nhật - Pháp bắn nhau và hành động của chúng ta' (12/3/1945) xác định kẻ thù duy nhất trước mắt là ai?",
            "Phát xít Nhật; thay khẩu hiệu 'Đánh đuổi phát xít Nhật - Pháp' bằng 'Đánh đuổi phát xít Nhật' và phát động cao trào kháng Nhật cứu nước làm tiền đề cho Tổng khởi nghĩa.",
            "12/03/1945",
            1945,
            1,
            "van-kien",
            "106",
            106,
        ),
        fc(
            "FC22",
            "Các mốc thắng lợi quyết định của Cách mạng Tháng Tám 1945 và Quốc khánh 2/9?",
            "Hà Nội giành chính quyền (19/8), Huế (23/8), Sài Gòn (25/8), Bảo Đại thoái vị (30/8), ngày 2/9/1945 tại Quảng trường Ba Đình Chủ tịch Hồ Chí Minh đọc Tuyên ngôn Độc lập khai sinh nước Việt Nam Dân chủ Cộng hòa.",
            "02/09/1945",
            1945,
            1,
            "moc-thoi-gian",
            "114-118",
            117,
        ),
        # Chương 2 (1945 - 1975)
        fc(
            "FC23",
            "Chỉ thị 'Kháng chiến kiến quốc' (25/11/1945) xác định kẻ thù chính và nhiệm vụ cấp bách là gì?",
            "Xác định kẻ thù chính là thực dân Pháp xâm lược; khẩu hiệu 'Dân tộc trên hết, Tổ quốc trên hết'; 4 nhiệm vụ: củng cố chính quyền, chống thực dân Pháp, bài trừ nội phản, cải thiện đời sống nhân dân.",
            "25/11/1945",
            1945,
            2,
            "van-kien",
            "132",
            132,
        ),
        fc(
            "FC24",
            "Hai mốc lập pháp nền tảng của nước Việt Nam Dân chủ Cộng hòa năm 1946 là gì?",
            "Ngày 6/1/1946: Tổng tuyển cử toàn quốc bầu Quốc hội khóa I. Ngày 9/11/1946: Quốc hội thông qua bản Hiến pháp đầu tiên (Hiến pháp năm 1946).",
            "06/01/1946",
            1946,
            2,
            "moc-thoi-gian",
            "135",
            135,
        ),
        fc(
            "FC25",
            "Sách lược 'Hòa để tiến' với Pháp (Hiệp định Sơ bộ 6/3/1946 và Tạm ước 14/9/1946) nhằm mục đích gì?",
            "Phá thế gọng kìm Hiệp ước Hoa - Pháp (28/2/1946), đẩy nhanh 20 vạn quân Tưởng về nước, tiêu diệt phản động bên trong và tranh thủ thời gian quý báu chuẩn bị kháng chiến lâu dài.",
            "06/03/1946",
            1946,
            2,
            "van-kien",
            "140-142",
            141,
        ),
        fc(
            "FC26",
            "Đêm 19/12/1946 diễn ra sự kiện nào và đường lối kháng chiến chống Pháp gồm những trụ cột nào?",
            "Bùng nổ Toàn quốc kháng chiến với Lời kêu gọi của Chủ tịch Hồ Chí Minh. Đường lối kháng chiến: Toàn dân, toàn diện, lâu dài và dựa vào sức mình là chính.",
            "19/12/1946",
            1946,
            2,
            "moc-thoi-gian",
            "147-151",
            148,
        ),
        fc(
            "FC27",
            "Chiến dịch Việt Bắc Thu - Đông 1947 (7/10 – 21/12/1947) có ý nghĩa chiến lược gì?",
            "Đánh bại cuộc tiến công 15.000 quân Pháp lên căn cứ địa Việt Bắc, bảo toàn cơ quan đầu não kháng chiến và làm phá sản hoàn toàn kế hoạch 'đánh nhanh, thắng nhanh' của Pháp.",
            "10 - 12/1947",
            1947,
            2,
            "moc-thoi-gian",
            "153-154",
            154,
        ),
        fc(
            "FC28",
            "Chiến dịch Biên giới Thu - Đông 1950 (16/9 – 17/10/1950) khác Việt Bắc 1947 ở điểm nào?",
            "Là chiến dịch tiến công quy mô lớn đầu tiên do quân ta chủ động mở (Chủ tịch Hồ Chí Minh trực tiếp thị sát chỉ đạo), giải phóng biên giới Việt - Trung và 'kết thúc thời kỳ chiến đấu trong vòng vây'.",
            "09 - 10/1950",
            1950,
            2,
            "moc-thoi-gian",
            "159-160",
            160,
        ),
        fc(
            "FC29",
            "Đại hội đại biểu toàn quốc lần thứ II của Đảng (DH-II, 2/1951) có những quyết định lịch sử gì?",
            "Họp tại Chiêm Hóa (Tuyên Quang); Đảng ra hoạt động công khai với tên Đảng Lao động Việt Nam; Hồ Chí Minh làm Chủ tịch Đảng, Trường Chinh làm Tổng Bí thư; thông qua Chính cương Đảng Lao động Việt Nam.",
            "02/1951",
            1951,
            2,
            "dai-hoi",
            "160-165",
            160,
            "DH-II",
        ),
        fc(
            "FC30",
            "Chiến dịch Điện Biên Phủ diễn ra trong thời gian nào với phương châm tác chiến gì?",
            "Từ 13/3 đến 7/5/1954 (56 ngày đêm, 3 đợt tiến công) với phương châm 'đánh chắc, tiến chắc', 'đánh chắc thắng', bắt sống tướng Đờ Cátơri, giáng đòn quyết định kết thúc cuộc kháng chiến chống Pháp.",
            "07/05/1954",
            1954,
            2,
            "moc-thoi-gian",
            "170-172",
            172,
        ),
        fc(
            "FC31",
            "Hiệp định Giơnevơ được ký kết ngày nào và có giá trị pháp lý gì?",
            "Ngày 21/7/1954; là văn bản pháp lý quốc tế đầu tiên công nhận các quyền dân tộc cơ bản (độc lập, chủ quyền, thống nhất, toàn vẹn lãnh thổ) của Việt Nam, Lào, Campuchia; lấy vĩ tuyến 17 làm giới tuyến quân sự tạm thời.",
            "21/07/1954",
            1954,
            2,
            "van-kien",
            "174-175",
            174,
        ),
        fc(
            "FC32",
            "Nghị quyết Trung ương 15 khóa II (1/1959) có vai trò gì đối với cách mạng miền Nam?",
            "Quyết định sử dụng bạo lực cách mạng (kết hợp đấu tranh chính trị với vũ trang) để đánh đổ chế độ Mỹ - Diệm, mở đường cho phong trào Đồng khởi (1959–1960); thành lập tuyến chi viện Đường 559 (19/5/1959).",
            "01/1959",
            1959,
            2,
            "hoi-nghi-tw",
            "191",
            191,
        ),
        fc(
            "FC33",
            "Phong trào Đồng khởi (17/1/1960 tại Bến Tre) đánh dấu bước chuyển gì của cách mạng miền Nam?",
            "Chuyển cách mạng miền Nam từ thế giữ gìn lực lượng sang thế tiến công, từ khởi nghĩa từng phần sang chiến tranh cách mạng; dẫn tới thành lập Mặt trận Dân tộc giải phóng miền Nam VN (20/12/1960).",
            "17/01/1960",
            1960,
            2,
            "moc-thoi-gian",
            "191-192",
            192,
        ),
        fc(
            "FC34",
            "Đại hội đại biểu toàn quốc lần thứ III (DH-III, 9/1960) xác định vai trò của hai miền như thế nào?",
            "Họp tại Hà Nội (Hồ Chí Minh: Chủ tịch Đảng, Lê Duẩn: Bí thư thứ nhất); tiến hành đồng thời 2 chiến lược: Miền Bắc (XHCN) giữ vai trò QUYẾT ĐỊNH NHẤT; Miền Nam (CM DTDCND) giữ vai trò QUYẾT ĐỊNH TRỰC TIẾP.",
            "09/1960",
            1960,
            2,
            "dai-hoi",
            "193-196",
            193,
            "DH-III",
        ),
        fc(
            "FC35",
            "Chiến thắng Ấp Bắc (2/1/1963) gắn với việc đánh bại chiến lược chiến tranh nào của Mỹ?",
            "Gắn với đánh bại chiến lược 'Chiến tranh đặc biệt' (1961–1965: dùng ngụy quân + cố vấn, vũ khí Mỹ + ấp chiến lược + trực thăng vận, thiết xa vận), chứng minh khả năng đánh bại chiến thuật hiện đại của Mỹ - ngụy.",
            "02/01/1963",
            1963,
            2,
            "moc-thoi-gian",
            "201-204",
            202,
        ),
        fc(
            "FC36",
            "Chiến thắng nào mở đầu cao trào 'Tìm Mỹ mà đánh, lùng Ngụy mà diệt' (1965)?",
            "Chiến thắng Vạn Tường (8/1965, Quảng Ngãi) đánh bại quân viễn chinh Mỹ trực tiếp tham chiến trong chiến lược 'Chiến tranh cục bộ' (1965–1968).",
            "08/1965",
            1965,
            2,
            "moc-thoi-gian",
            "214",
            214,
        ),
        fc(
            "FC37",
            "Hội nghị Trung ương 11 (3/1965) và TW 12 (12/1965) đề ra quyết tâm gì trước 'Chiến tranh cục bộ' của Mỹ?",
            "Phát động cuộc kháng chiến chống Mỹ, cứu nước trong toàn quốc ('Quyết tâm đánh thắng giặc Mỹ xâm lược'); giữ vững thế tiến công ở miền Nam, vừa sản xuất vừa chống chiến tranh phá hoại ở miền Bắc.",
            "1965",
            1965,
            2,
            "hoi-nghi-tw",
            "206-209",
            206,
        ),
        fc(
            "FC38",
            "Tổng tiến công và nổi dậy Tết Mậu Thân 1968 tạo ra bước ngoặt gì?",
            "Giáng đòn bất ngờ vào hầu hết đô thị và cơ quan đầu não địch, làm phá sản hoàn toàn chiến lược 'Chiến tranh cục bộ', buộc Mỹ phải chấm dứt ném bom miền Bắc (11/1968) và ngồi vào bàn đàm phán Pari (5/1968).",
            "01/1968",
            1968,
            2,
            "moc-thoi-gian",
            "217-219",
            218,
        ),
        fc(
            "FC39",
            "Trận 'Điện Biên Phủ trên không' (18 – 30/12/1972) có kết quả và ý nghĩa ra sao?",
            "Quân dân miền Bắc bắn rơi 84 máy bay Mỹ (trong đó có 34 pháo đài bay B.52), đánh bại hoàn toàn cuộc tập kích chiến lược Linebacker II, buộc Mỹ phải ký Hiệp định Pari.",
            "12/1972",
            1972,
            2,
            "moc-thoi-gian",
            "222",
            222,
        ),
        fc(
            "FC40",
            "Hiệp định Pari (27/1/1973) và Hội nghị Trung ương 21 (7/1973) tạo cục diện gì cho cách mạng miền Nam?",
            "Hiệp định Pari buộc Mỹ chấm dứt chiến tranh, rút hết quân viễn chinh ('đánh cho Mỹ cút'). NQ TW 21 khẳng định tiếp tục con đường bạo lực cách mạng, nắm vững thời cơ tiến lên giải phóng hoàn toàn miền Nam ('đánh cho ngụy nhào').",
            "27/01/1973",
            1973,
            2,
            "van-kien",
            "227-229",
            228,
        ),
        fc(
            "FC41",
            "Cuộc Tổng tiến công và nổi dậy mùa Xuân 1975 diễn ra qua 3 chiến dịch chiến lược lớn nào?",
            "1) Chiến dịch Tây Nguyên (mở màn Buôn Ma Thuột 10/3); 2) Chiến dịch giải phóng Huế (26/3) – Đà Nẵng (29/3); 3) Chiến dịch Hồ Chí Minh (26–30/4/1975), 11h30 ngày 30/4 cắm cờ trên Dinh Độc Lập, giải phóng hoàn toàn miền Nam.",
            "30/04/1975",
            1975,
            2,
            "moc-thoi-gian",
            "231-233",
            232,
        ),
        # Chương 3 (1975 - nay)
        fc(
            "FC42",
            "Kỳ họp thứ nhất Quốc hội nước Việt Nam thống nhất (24/6 – 3/7/1976) quyết định những nội dung trọng đại gì?",
            "Đặt tên nước là Cộng hòa xã hội chủ nghĩa Việt Nam; Quốc kỳ nền đỏ sao vàng; Thủ đô Hà Nội; Quốc ca Tiến quân ca; đổi tên Sài Gòn thành Thành phố Hồ Chí Minh.",
            "06 - 07/1976",
            1976,
            3,
            "moc-thoi-gian",
            "241",
            241,
        ),
        fc(
            "FC43",
            "Đại hội đại biểu toàn quốc lần thứ IV (DH-IV, 12/1976) đề ra đường lối và hạn chế gì?",
            "Họp tại Hà Nội (Tổng Bí thư: Lê Duẩn); đổi tên Đảng thành Đảng Cộng sản Việt Nam; tiến hành đồng thời 3 cuộc CM (KH-KT là then chốt), ưu tiên công nghiệp nặng. Hạn chế: nóng vội, duy trì cơ chế tập trung quan liêu bao cấp.",
            "12/1976",
            1976,
            3,
            "dai-hoi",
            "242-246",
            242,
            "DH-IV",
        ),
        fc(
            "FC44",
            "Hội nghị Trung ương 6 khóa IV (8/1979) có ý nghĩa gì?",
            "Được coi là 'bước đột phá đầu tiên' đổi mới kinh tế của Đảng với chủ trương khắc phục khuyết điểm quản lý, mở đường cho sản xuất 'bung ra' (tiền đề Chỉ thị 100 khoán sản phẩm trong nông nghiệp).",
            "08/1979",
            1979,
            3,
            "hoi-nghi-tw",
            "246",
            246,
        ),
        fc(
            "FC45",
            "Đại hội đại biểu toàn quốc lần thứ V (DH-V, 3/1982) có bước điều chỉnh tư duy quan trọng nào?",
            "Họp tại Hà Nội (TBT: Lê Duẩn); khẳng định nước ta đang ở 'chặng đường đầu tiên' của thời kỳ quá độ; nêu 2 nhiệm vụ chiến lược (xây dựng CNXH & bảo vệ Tổ quốc); coi nông nghiệp là mặt trận hàng đầu.",
            "03/1982",
            1982,
            3,
            "dai-hoi",
            "251-254",
            251,
            "DH-V",
        ),
        fc(
            "FC46",
            "Hội nghị Trung ương 8 khóa V (6/1985) là bước đột phá thứ mấy và có chủ trương gì?",
            "Là 'bước đột phá thứ hai' trong tìm tòi đổi mới kinh tế: chủ trương xóa bỏ cơ chế tập trung quan liêu hành chính bao cấp, lấy giá - lương - tiền làm khâu đột phá chuyển sang hạch toán kinh doanh XHCN.",
            "06/1985",
            1985,
            3,
            "hoi-nghi-tw",
            "255",
            255,
        ),
        fc(
            "FC47",
            "Đại hội đại biểu toàn quốc lần thứ VI (DH-VI, 12/1986) — Đại hội khởi xướng Đổi mới có nội dung cốt lõi gì?",
            "Họp 15–18/12/1986 tại Hà Nội; bầu đồng chí Nguyễn Văn Linh làm Tổng Bí thư (lưu ý: không phải Trường Chinh); nhìn thẳng vào sự thật, xóa bỏ bao cấp, phát triển kinh tế nhiều thành phần, 3 chương trình kinh tế lớn, bài học đầu 'Lấy dân làm gốc'.",
            "12/1986",
            1986,
            3,
            "dai-hoi",
            "260-264",
            261,
            "DH-VI",
        ),
        fc(
            "FC48",
            "Chủ trương 'Khoán 10' (Nghị quyết 10 Bộ Chính trị khóa VI, 4/1988) tạo chuyển biến gì cho nông nghiệp?",
            "Giao quyền sử dụng ruộng đất ổn định lâu dài cho hộ nông dân, biến Việt Nam từ nước thiếu ăn phải nhập lương thực thành nước xuất khẩu gạo hàng đầu thế giới.",
            "04/1988",
            1988,
            3,
            "van-kien",
            "265-268",
            265,
        ),
        fc(
            "FC49",
            "Đại hội đại biểu toàn quốc lần thứ VII (DH-VII, 6/1991) thông qua văn kiện và nền tảng tư tưởng mới nào?",
            "Họp tại Hà Nội (TBT: Đỗ Mười); thông qua Cương lĩnh 1991 (6 đặc trưng, 7 phương hướng) và Chiến lược đến năm 2000; lần đầu tiên khẳng định lấy Chủ nghĩa Mác – Lênin và Tư tưởng Hồ Chí Minh làm nền tảng tư tưởng, kim chỉ nam cho hành động.",
            "06/1991",
            1991,
            3,
            "dai-hoi",
            "272-277",
            272,
            "DH-VII",
        ),
        fc(
            "FC50",
            "Đại hội đại biểu toàn quốc lần thứ VIII (DH-VIII, 6/1996) đánh dấu bước chuyển giai đoạn lịch sử nào?",
            "Họp tại Hà Nội (TBT: Đỗ Mười); khẳng định nước ta đã ra khỏi khủng hoảng KT-XH, chuyển sang thời kỳ mới: đẩy mạnh công nghiệp hóa, hiện đại hóa (CNH, HĐH); coi KH-CN là động lực, xây dựng Đảng là nhiệm vụ then chốt.",
            "06/1996",
            1996,
            3,
            "dai-hoi",
            "285-288",
            285,
            "DH-VIII",
        ),
        fc(
            "FC51",
            "Đại hội đại biểu toàn quốc lần thứ IX (DH-IX, 4/2001) xác lập mô hình kinh tế tổng quát nào?",
            "Họp tại Hà Nội (TBT: Nông Đức Mạnh); xác lập mô hình kinh tế tổng quát là 'Nền kinh tế thị trường định hướng xã hội chủ nghĩa'; định nghĩa chuẩn xác Tư tưởng Hồ Chí Minh và đường lối đối ngoại 'sẵn sàng là bạn, là đối tác tin cậy'.",
            "04/2001",
            2001,
            3,
            "dai-hoi",
            "296-301",
            296,
            "DH-IX",
        ),
        fc(
            "FC52",
            "Đại hội đại biểu toàn quốc lần thứ X (DH-X, 4/2006) có quan điểm mới nổi bật nào về đảng viên và bản chất Đảng?",
            "Họp tại Hà Nội (TBT: Nông Đức Mạnh); cho phép đảng viên làm kinh tế tư nhân (kể cả tư bản tư nhân); làm rõ bản chất Đảng là đội tiên phong của GCCN, nhân dân lao động và dân tộc VN; gắn CNH-HĐH với kinh tế tri thức.",
            "04/2006",
            2006,
            3,
            "dai-hoi",
            "310-314",
            310,
            "DH-X",
        ),
        fc(
            "FC53",
            "Hội nghị Trung ương 4 khóa X (9/2/2007) và TW 8 khóa XII (22/10/2018) ban hành nghị quyết gì về biển?",
            "NQ 09-NQ/TW (2007) về Chiến lược biển VN đến năm 2020 và NQ 36-NQ/TW (2018) về Chiến lược phát triển bền vững kinh tế biển VN đến 2030, tầm nhìn 2045 ('Việt Nam phải trở thành quốc gia mạnh về biển, giàu từ biển').",
            "2007 - 2018",
            2007,
            3,
            "hoi-nghi-tw",
            "315, 380",
            315,
        ),
        fc(
            "FC54",
            "Việt Nam chính thức ra khỏi tình trạng nước nghèo, trở thành nước thu nhập trung bình từ năm nào?",
            "Năm 2008 (GDP bình quân đầu người vượt ngưỡng nước thu nhập thấp; năm 2010 đạt 1.168 USD). Cũng trong nhiệm kỳ khóa X, Việt Nam gia nhập WTO (11/2006 - chính thức 1/2007).",
            "2008",
            2008,
            3,
            "moc-thoi-gian",
            "319, 394",
            319,
        ),
        fc(
            "FC55",
            "Đại hội đại biểu toàn quốc lần thứ XI (DH-XI, 1/2011) thông qua văn kiện và 3 đột phá chiến lược nào?",
            "Họp tại Hà Nội (TBT: Nguyễn Phú Trọng); thông qua Cương lĩnh (bổ sung, phát triển năm 2011) với 8 đặc trưng, 8 phương hướng; và Chiến lược 2011–2020 với 3 đột phá: (1) Thể chế KTTT định hướng XHCN, (2) Nhân lực chất lượng cao, (3) Kết cấu hạ tầng đồng bộ.",
            "01/2011",
            2011,
            3,
            "dai-hoi",
            "335-350",
            335,
            "DH-XI",
        ),
        fc(
            "FC56",
            "Sự thay đổi quan trọng ở bài học thứ 5 trong Cương lĩnh 2011 so với Cương lĩnh 1991 là gì?",
            "Thay hai từ 'bảo đảm' bằng từ 'quyết định': 'Sự lãnh đạo đúng đắn của Đảng là nhân tố hàng đầu QUYẾT ĐỊNH thắng lợi của cách mạng Việt Nam' (đồng thời bổ sung cảnh báo về quan liêu, tham nhũng, xa rời nhân dân ở bài học 2).",
            "01/2011",
            2011,
            3,
            "van-kien",
            "337",
            337,
        ),
        fc(
            "FC57",
            "Đại hội đại biểu toàn quốc lần thứ XII (DH-XII, 1/2016) nhấn mạnh nhiệm vụ hàng đầu nào?",
            "Họp tại Hà Nội (TBT: Nguyễn Phú Trọng); Đại hội 'Đoàn kết - Dân chủ - Kỷ cương - Đổi mới'; đặt tăng cường xây dựng, chỉnh đốn Đảng, ngăn chặn suy thoái, 'tự diễn biến', 'tự chuyển hóa' là nhiệm vụ số 1 trong 6 nhiệm vụ trọng tâm.",
            "01/2016",
            2016,
            3,
            "dai-hoi",
            "367-371",
            367,
            "DH-XII",
        ),
        fc(
            "FC58",
            "Nghị quyết Trung ương 4 khóa XII (10/2016) và khóa XI (1/2012) tập trung vào vấn đề cốt tử nào?",
            "Công tác xây dựng, chỉnh đốn Đảng: ngăn chặn, đẩy lùi suy thoái về tư tưởng chính trị, đạo đức, lối sống và những biểu hiện 'tự diễn biến', 'tự chuyển hóa' trong nội bộ, phòng chống tham nhũng, lãng phí.",
            "10/2016",
            2016,
            3,
            "hoi-nghi-tw",
            "23, 370",
            370,
        ),
        fc(
            "FC59",
            "Đại hội đại biểu toàn quốc lần thứ XIII (DH-XIII, 25/1 – 1/2/2021) xác định 3 mốc mục tiêu chiến lược nào?",
            "1) Năm 2025: nước đang phát triển có công nghiệp theo hướng hiện đại, vượt thu nhập trung bình thấp; 2) Năm 2030 (100 năm thành lập Đảng): công nghiệp hiện đại, thu nhập trung bình cao; 3) Năm 2045 (100 năm thành lập nước): trở thành nước phát triển, thu nhập cao, theo định hướng XHCN.",
            "01 - 02/2021",
            2021,
            3,
            "dai-hoi",
            "386-390",
            387,
            "DH-XIII",
        ),
        fc(
            "FC60",
            "Điểm mới nổi bật về khoa học - công nghệ và nhân lực của Đại hội XIII (2021) là gì?",
            "Khơi dậy khát vọng phát triển đất nước phồn vinh, hạnh phúc; có cơ chế đột phá thu hút, trọng dụng nhân tài; ứng dụng mạnh mẽ CMCN 4.0, phát triển hạ tầng thông tin - viễn thông, thực hiện chuyển đổi số quốc gia, kinh tế số, xã hội số.",
            "01 - 02/2021",
            2021,
            3,
            "dai-hoi",
            "388-393",
            388,
            "DH-XIII",
        ),
    ]
    return cards


def parse_pages(s: str) -> list[int]:
    nums = []
    for part in s.split(","):
        part = part.strip()
        if "-" in part:
            a, b = map(int, part.split("-"))
            nums.extend(range(a, b + 1))
        else:
            nums.append(int(part))
    return nums


def validate_all():
    with open(TEXTBOOK_PATH, encoding="utf-8") as f:
        tp = {p["printed_page"]: p["text"] for p in json.load(f)}

    valid_pages = set(tp.keys())
    errors = []

    for fn in ["essays.json", "comparisons.json", "congresses.json", "flashcards.json"]:
        raw_txt = (OUT_DIR / fn).read_text(encoding="utf-8")
        if "Photokhoahoc" in raw_txt or "0912 447" in raw_txt:
            errors.append(f"Watermark found in {fn}")

    # 1. Validate essays.json
    with open(OUT_DIR / "essays.json", encoding="utf-8") as f:
        essays = json.load(f)
    seen_e_ids = set()
    src_counts = {"at20-2025": set(), "tu-luan-29": set(), "de-cuong-cu": set(), "pdf-p216": set()}
    for e in essays:
        if e["id"] in seen_e_ids:
            errors.append(f"Duplicate essay id {e['id']}")
        seen_e_ids.add(e["id"])
        if e["chapter"] not in (0, 1, 2, 3):
            errors.append(f"Invalid chapter in {e['id']}")
        if e["category"] not in ("ly-thuyet", "so-sanh", "lien-he-thuc-tien", "dai-hoi"):
            errors.append(f"Invalid category in {e['id']}")
        if not (5 <= len(e["keywords"]) <= 10):
            errors.append(f"Keywords length out of 5..10 in {e['id']}: {len(e['keywords'])}")
        w_sum = sum(r["weight"] for r in e["rubricChecklist"])
        if w_sum != 100:
            errors.append(f"Rubric weight sum != 100 in {e['id']}: {w_sum}")
        if not (3 <= len(e["rubricChecklist"]) <= 7):
            errors.append(f"Rubric item count unusual in {e['id']}: {len(e['rubricChecklist'])}")
        pages = parse_pages(e["citation"]["printedPage"])
        if not all(11 <= x <= 439 for x in pages):
            errors.append(f"printedPage out of 11..439 in {e['id']}")
        if any(s["sourceId"] == "pdf-p216" for s in e["sources"]):
            if e["citation"]["pdfPage"] != 216 or "/textbook_pages/p216_essays.webp" not in e["citation"]["pageImages"]:
                errors.append(f"pdf-p216 citation error in {e['id']}")
        else:
            exp_pdf = page_to_pdf(pages[0])
            if e["citation"]["pdfPage"] != exp_pdf:
                errors.append(f"pdfPage mismatch in {e['id']}: {e['citation']['pdfPage']} vs {exp_pdf}")
        if not e["outline"]["introduction"] or not e["outline"]["body"] or not e["outline"]["conclusion"]:
            errors.append(f"Empty outline section in {e['id']}")
        if not e["studentReflection"].strip():
            errors.append(f"Empty studentReflection in {e['id']}")
        for s in e["sources"]:
            src_counts[s["sourceId"]].add(s.get("originalLabel", ""))
        for img in e["citation"]["pageImages"]:
            p = ROOT / "public" / img.lstrip("/")
            if not p.exists():
                errors.append(f"Missing image in {e['id']}: {p}")
            m = re.match(r"/textbook_pages/p(\d{3})\.webp$", img)
            if m and int(m.group(1)) not in valid_pages:
                errors.append(f"Image page not in textbook_pages.json for {e['id']}: {img}")

    print("Source coverage:", {k: len(v) for k, v in src_counts.items()})
    if len(src_counts["at20-2025"]) != 4:
        errors.append(f"at20-2025 count != 4: {src_counts['at20-2025']}")
    if len(src_counts["tu-luan-29"]) != 29:
        errors.append(f"tu-luan-29 count != 29: {len(src_counts['tu-luan-29'])}")
    if len(src_counts["de-cuong-cu"]) != 11:
        errors.append(f"de-cuong-cu count != 11: {len(src_counts['de-cuong-cu'])}")
    if len(src_counts["pdf-p216"]) != 6:
        errors.append(f"pdf-p216 count != 6: {len(src_counts['pdf-p216'])}")

    # 2. Validate congresses.json
    with open(OUT_DIR / "congresses.json", encoding="utf-8") as f:
        congresses = json.load(f)
    expected_dh = [f"DH-{r}" for r in ["I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X", "XI", "XII", "XIII"]]
    actual_dh = [c["id"] for c in congresses]
    if actual_dh != expected_dh:
        errors.append(f"Congresses IDs mismatch: {actual_dh}")
    for c in congresses:
        for img in c["citation"]["pageImages"]:
            if not (ROOT / "public" / img.lstrip("/")).exists():
                errors.append(f"Missing congress image {c['id']}: {img}")

    # 3. Validate comparisons.json
    with open(OUT_DIR / "comparisons.json", encoding="utf-8") as f:
        comparisons = json.load(f)
    expected_cmp = ["cmp-cuong-linh-luan-cuong", "cmp-4-chien-luoc-my", "cmp-dai-hoi-iv-xiii"]
    if [c["id"] for c in comparisons] != expected_cmp:
        errors.append(f"Comparisons IDs mismatch: {[c['id'] for c in comparisons]}")
    for c in comparisons:
        col_keys = {col["key"] for col in c["columns"]}
        for row in c["rows"]:
            if set(row["cells"].keys()) != col_keys:
                errors.append(f"Comparison {c['id']} row '{row['criterion']}' cell keys mismatch")
        for img in c["citation"]["pageImages"]:
            if not (ROOT / "public" / img.lstrip("/")).exists():
                errors.append(f"Missing comparison image {c['id']}: {img}")
    # Check DH XIII presence in cmp-dai-hoi-iv-xiii
    dh13_rows = [r for r in comparisons[2]["rows"] if "XIII" in r["criterion"]]
    if not dh13_rows:
        errors.append("cmp-dai-hoi-iv-xiii missing Dai hoi XIII row")

    # 4. Validate flashcards.json
    with open(OUT_DIR / "flashcards.json", encoding="utf-8") as f:
        flashcards = json.load(f)
    if len(flashcards) < 50:
        errors.append(f"Flashcards < 50: {len(flashcards)}")
    fc_dh = {f.get("congressTag") for f in flashcards if f.get("congressTag")}
    if fc_dh != set(expected_dh):
        errors.append(f"Flashcards missing congress tags: {set(expected_dh) - fc_dh}")
    for fcard in flashcards:
        img = fcard.get("pageImage")
        if img and not (ROOT / "public" / img.lstrip("/")).exists():
            errors.append(f"Missing flashcard image {fcard['id']}: {img}")

    if errors:
        print("VALIDATION ERRORS:")
        for err in errors:
            print("  -", err)
        sys.exit(1)
    else:
        print(
            f"ALL VALIDATIONS PASSED: essays={len(essays)}, comparisons={len(comparisons)}, "
            f"congresses={len(congresses)}, flashcards={len(flashcards)}"
        )


def main():
    essays = ESSAYS_PART_1 + ESSAYS_PART_2
    for e in essays:
        if not any(s["sourceId"] == "pdf-p216" for s in e["sources"]):
            first_page = parse_pages(e["citation"]["printedPage"])[0]
            e["citation"]["pdfPage"] = page_to_pdf(first_page)
            first_img = f"/textbook_pages/p{first_page:03d}.webp"
            if first_img not in e["citation"]["pageImages"]:
                e["citation"]["pageImages"].insert(0, first_img)

    with open(OUT_DIR / "essays.json", "w", encoding="utf-8") as f:
        json.dump(essays, f, ensure_ascii=False, indent=2)

    flashcards = build_flashcards()
    with open(OUT_DIR / "flashcards.json", "w", encoding="utf-8") as f:
        json.dump(flashcards, f, ensure_ascii=False, indent=2)

    print(f"Wrote {len(essays)} essays to public/data/essays.json")
    print(f"Wrote {len(flashcards)} flashcards to public/data/flashcards.json")
    validate_all()


if __name__ == "__main__":
    main()
