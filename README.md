# Ôn thi Lịch sử Đảng Cộng sản Việt Nam (KMA)

Ứng dụng web ôn tập **Lịch sử Đảng Cộng sản Việt Nam** dành cho sinh viên Học viện Kỹ thuật Mật mã (KMA), xây dựng trên nền tảng **React + TypeScript + Vite + Tailwind CSS**. Toàn bộ câu hỏi trắc nghiệm, tự luận và bảng hệ thống kiến thức đều được đối chiếu, trích dẫn nguyên văn và liên kết trực tiếp tới từng trang ảnh chụp **Giáo trình Lịch sử Đảng Cộng sản Việt Nam (NXB Chính trị quốc gia Sự thật, 2021)**.

## Tính năng chính

- **Phòng thi thử & Luyện trắc nghiệm (2 tầng Fisher-Yates)**:
  - Xáo trộn ngẫu nhiên cả thứ tự câu hỏi và 4 phương án A/B/C/D theo thuật toán Fisher-Yates, triệt tiêu hoàn toàn độ lệch đáp án A (~75–99%) của tài liệu gốc.
  - Chế độ **Thi thử KMA** (đếm ngược thời gian, bảng điều hướng câu hỏi, đánh dấu phân vân, chấm điểm thang 10) và **Luyện tập** (xem giải thích + trích dẫn ngay sau khi chọn).
  - Ôn tập theo **6 bộ đề gốc KMA**, **4 chương giáo trình**, **13 kỳ Đại hội Đảng**, câu trả lời sai hoặc câu gắn sao.
- **Trích dẫn & Xem trang Giáo trình 2021 trực tiếp**:
  - Mỗi câu hỏi đều kèm số chương/mục, số trang sách in, trích dẫn nguyên văn (`verbatimQuote`) và nút mở ảnh scan trang giáo trình độ nét cao ngay trong modal.
- **Tự luận trọng tâm & Rubric chấm điểm**:
  - Gợi ý dàn ý chi tiết (Mở bài, Thân bài theo ý lớn/nhỏ, Kết luận), từ khóa bắt buộc, phần **Liên hệ sinh viên KMA**, và checklist **Rubric tự chấm 100 điểm** lưu tiến độ vào `localStorage`.
- **Hệ thống hóa 13 kỳ Đại hội & Bảng so sánh chuyên đề**:
  - Timeline **13 kỳ Đại hội (ĐH I – ĐH XIII)** cùng **3 bảng so sánh** (Cương lĩnh 2/1930 vs Luận cương 10/1930; 4 chiến lược chiến tranh của Mỹ 1954–1973; Quan điểm chỉ đạo ĐH IV – ĐH XIII).
- **Flashcards & Tìm kiếm toàn cục (`Ctrl + K`)**:
  - Thẻ ghi nhớ theo mốc thời gian, văn kiện, kỳ đại hội, hội nghị Trung ương; hỗ trợ sao lưu/khôi phục tiến độ học tập dạng JSON.

## Thống kê dữ liệu

| Tập dữ liệu | Số lượng | Chi tiết |
| :--- | :--- | :--- |
| **Trắc nghiệm** (`public/data/questions.json`) | **335 câu** (`Q001`–`Q335`) | Đã chuẩn hóa 4 phương án phân biệt, giải thích chi tiết (`308` câu đối chiếu nguyên văn giáo trình, `27` câu gắn cờ tham khảo bổ sung). |
| **Bộ đề KMA** (`public/data/exam_sets.json`) | **6 bộ đề** | `at20-2025` (40 câu), `thay-cuong` (40 câu), `at17` (50 câu), `ct8` (61 câu), `kthp-2020-2021` (15 câu), `bank-238` (229 câu khử trùng lặp). |
| **Tự luận** (`public/data/essays.json`) | **43 câu** | Tổng hợp từ 4 nguồn (`at20-2025`, `tu-luan-29`, `de-cuong-cu`, `pdf-p216`), mỗi câu có rubric đủ 100 điểm. |
| **Bảng so sánh** (`public/data/comparisons.json`) | **3 bảng** | Đối chiếu Cương lĩnh/Luận cương 1930, 4 chiến lược chiến tranh của Mỹ, và các kỳ Đại hội IV–XIII. |
| **Đại hội Đảng** (`public/data/congresses.json`) | **13 kỳ** | Đầy đủ từ Đại hội I (1935) đến Đại hội XIII (2021). |
| **Flashcards** (`public/data/flashcards.json`) | **60 thẻ** | Mốc thời gian, văn kiện, đại hội, hội nghị TW, nhân vật & khái niệm. |
| **Trang giáo trình** (`public/textbook_pages/`) | **430 ảnh `.webp`** | Trang `p011.webp`–`p439.webp` (429 trang sách in) và `p216_essays.webp`. |

## Khởi chạy trên máy cục bộ

Yêu cầu **Node.js >= 18** và **npm**:

```bash
npm install
npm run dev
```

Mở trình duyệt tại địa chỉ hiển thị trên terminal (mặc định `http://localhost:5173`).

## Kiểm thử & Build sản phẩm

```bash
# Kiểm tra TypeScript và đóng gói production
npx tsc --noEmit
npm run build

# Kiểm định toàn bộ schema, trích dẫn và ảnh giáo trình (yêu cầu Python 3)
python tests/validate_data.py

# Kiểm thử phân bố Fisher-Yates (200 lượt x 335 câu) và logic chấm điểm
node tests/test_shuffle_and_scoring.mjs
```
