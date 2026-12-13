# Báo Cáo Kiểm Định Chất Lượng & Nghiệm Thu Cuối (Quality Gate Audit Report)

- **Dự án:** Hệ thống Ôn thi Lịch sử Đảng Cộng sản Việt Nam — KMA (`on-thi-lich-su-dang`)
- **Người thực hiện:** `senior-auditor` (Quality Gate)
- **Nguồn chân lý đối chiếu:** *Giáo trình Lịch sử Đảng Cộng sản Việt Nam* (Bộ GD&ĐT, NXB Chính trị quốc gia Sự thật, 2021) — bản scan `data/raw/textbook_pages.json` (tr. 11–439) và ảnh WebP tại `public/textbook_pages/`.
- **Kết luận chung:** **ĐẠT CHUẨN NGHIỆM THU (`APPROVED`)** — 0 lỗi nghiêm trọng về dữ liệu lịch sử, trích dẫn trang sách, mã nguồn Frontend và build production.

---

## 1. Kết Quả Kiểm Thử Tự Động & Build Thực Tế

| Hạng mục kiểm thử | Lệnh thực thi | Kết quả quan sát |
| :--- | :--- | :--- |
| Kiểm định toàn vẹn dữ liệu & trích dẫn | `python tests/validate_data.py` | **PASS (0 errors)** — `questions.json` (335 câu: `verified=308`, `needs_verification=27`), `exam_sets.json` (6 bộ đề), `essays.json` (43 câu tự luận), `comparisons.json` (3 bảng), `congresses.json` (13 kỳ Đại hội), `flashcards.json` (60 thẻ). |
| Kiểm thử thuật toán xáo trộn & chấm điểm | `node tests/test_shuffle_and_scoring.mjs` | **PASS** (200 lượt × 335 câu = 67.000 mẫu): Phân bố gốc `A=74.93% \| B=8.96% \| C=7.46% \| D=8.66%` → Sau Fisher-Yates: `A=25.29% \| B=25.04% \| C=24.90% \| D=24.77%`; `149/200` câu khác nhau ở vị trí #1; `Q001` phân bố `A=42 \| B=51 \| C=51 \| D=56`; chấm điểm chính xác 100% theo `correctOptionId`. |
| Biên dịch TypeScript & Build Production | `npm.cmd run build` (`tsc -b && vite build`) | **PASS (0 errors)** — 1597 modules transformed; tạo `dist/index.html` (1.00 kB), `dist/assets/index-DHbdr8GX.css` (46.87 kB), `dist/assets/index-DaIeMiYb.js` (287.36 kB). |

---

## 2. Kiểm Định Lịch Sử & Đối Chiếu Trích Dẫn Giáo Trình 2021

### 2.1. Kiểm tra chéo đề `at20-2025` (40/40 câu) & `thay-cuong` (40/40 câu) + 60 câu ngẫu nhiên
- **Đề Cuối kỳ AT20 2025 (`at20-2025`, 40 câu):** Đã kiểm tra toàn bộ 40/40 câu (`Q097`, `Q187`, `Q005`, ... `Q020`). Khớp 100% với đáp án trong `data/raw/at20_2025.json` (0 sai lệch đáp án). Có 3 câu gắn `needs_verification` minh bạch (`Q187` mốc 2020 của ĐH VIII nhắc lại ở tr. 297; `Q103` phương châm ban đầu ĐBP; `Q010` cụm từ nguyên văn về truyền thống Nghệ An - Hà Tĩnh; `Q018` ngày 19/5/1941) kèm `note` giải trình rõ phần không in nguyên văn trong Giáo trình 2021 (thực tế 4 câu `Q010`, `Q018`, `Q103`, `Q187` đều thuộc nhóm minh bạch đúng quy tắc Zero-Hallucination). Các câu ĐH XIII (`Q191` tr. 402, `Q195` tr. 387) chính xác tuyệt đối.
- **Đề Giữa kỳ Thầy Cường (`thay-cuong`, 40 câu):** Đã kiểm tra toàn bộ 40/40 câu. Phát hiện và xác nhận 2 câu bản chép gốc tích sai đáp án đã được đính chính chuẩn xác kèm `correctionNote`:
  - **Câu 12 (`Q206`):** Bản chép gốc chọn nhầm C (`HNTW 8 khóa VII`), đã sửa đúng thành **`Hội nghị Trung ương 7 khóa X (7/2008)`** theo tr. 326.
  - **Câu 15 (`Q209`):** Bản chép gốc đánh dấu nhầm B, đã sửa đúng thành **`Bảo vệ vững chắc độc lập, chủ quyền, thống nhất, toàn vẹn lãnh thổ...`** (mục tiêu quốc phòng, an ninh ĐH XI) theo tr. 345.
  - **Câu 6 (`Q201`):** *“Việt Nam sẵn sàng là bạn, là đối tác tin cậy...”* → **Đại hội IX**, đối chiếu khớp tr. 300–301.
- **60 câu ngẫu nhiên từ phần còn lại & toàn bộ 8 câu có `correctionNote`:** Kiểm tra 60 câu ngẫu nhiên (`Q286`, `Q247`, `Q305`, ..., `Q118`) cùng toàn bộ 8 câu có `correctionNote` (`Q057`, `Q088`, `Q139`, `Q206`, `Q209`, `Q283`, `Q317`, `Q332`) và 27 câu `needs_verification`:
  - **Câu 88 (`bank-238#88` → `Q283`):** Bản gốc `Trắc nghiệm_.docx` đánh `*C` (*xóa bỏ bao cấp*), đã đính chính đúng thành **`Thừa nhận sản xuất hàng hóa và những quy luật sản xuất hàng hóa trong nền kinh tế quốc dân`** (tương ứng phương án A cũ) theo đúng nguyên văn tr. 256.
  - **Kiểm tra logic chéo toàn cục 335 câu & 43 tự luận:** 0 lỗi lệch khoảng trang `printedPage` ↔ `pageImages`, 0 lỗi lệch chương (`chapter` ↔ dải trang sách), 0 lỗi thiếu `examSources`, 100% câu `verified` khớp văn bản `data/raw/textbook_pages.json`.

### 2.2. Kiểm chứng trực tiếp bằng mắt trên 11 ảnh trang sách thực tế (`public/textbook_pages/*.webp`)
Đã mở xem trực tiếp và đối chiếu từng chữ trên 11 tệp ảnh gốc:
1. `p011.webp` (tr. 11): Đầu Chương nhập môn — xác nhận điểm bắt đầu vùng scan PDF (tr. 11, PDF tr. 1).
2. `p059.webp` & `p060.webp` (tr. 59–60): Sự ra đời 3 tổ chức cộng sản năm 1929 (`Đông Dương Cộng sản Đảng` 17/6/1929, `An Nam Cộng sản Đảng` 11/1929, `Đông Dương Cộng sản Liên đoàn` 9/1929) — khớp `Q016`, `Q025`, `FC12`, `E05`.
3. `p065.webp` (tr. 65): Cương lĩnh chính trị đầu tiên (*“Đánh đổ đế quốc chủ nghĩa Pháp và bọn phong kiến, làm cho nước Nam được hoàn toàn độc lập”*) — khớp `Q072`, `E08`.
4. `p256.webp` (tr. 256): Khẳng định nguyên văn dòng 10–13: *“Thực chất, các chủ trương của Hội nghị Trung ương 8 đã thừa nhận sản xuất hàng hoá và những quy luật sản xuất hàng hoá trong nền kinh tế quốc dân.”* — xác thực 100% đính chính Câu 88 (`Q283`).
5. `p298.webp`, `p299.webp`, `p300.webp`, `p301.webp` (tr. 298–301, Đại hội IX): Xác thực định nghĩa Tư tưởng Hồ Chí Minh (tr. 298), nội hàm “bỏ qua chế độ TBCN” (tr. 298–299), mô hình KTTT định hướng XHCN (tr. 300), và phương châm đối ngoại *“Việt Nam sẵn sàng là bạn, là đối tác tin cậy của các nước trong cộng đồng quốc tế, phấn đấu vì hoà bình, độc lập và phát triển”* vắt qua cuối tr. 300 – đầu tr. 301 — xác thực Câu 6 thầy Cường (`Q201`), `Q259`, `DH-IX`.
6. `p387.webp`, `p388.webp`, `p402.webp` (tr. 387–388, 402, Đại hội XIII): Xác thực 3 dấu mốc 2025–2030–2045, 5 quan điểm chỉ đạo, CMCN lần thứ tư (tr. 387–388), và nhận định tổng kết 35 năm đổi mới *“Đất nước ta chưa bao giờ có được cơ đồ, tiềm lực, vị thế và uy tín quốc tế như ngày nay”* (tr. 402) — xác thực `Q191`, `Q195`, `DH-XIII`, bảng so sánh 3.
7. `p216_essays.webp` (PDF tr. 216): Xác thực đủ 6 câu tự luận liên hệ thực tiễn (biển đảo, thanh niên CNH-HĐH, thu hút nhân tài, phòng chống tham nhũng, nguyên nhân sinh viên chưa hứng thú môn LLCT, giải pháp giảng dạy học tập Lịch sử Đảng) tương ứng `E38`–`E43` trong `essays.json`.

### 2.3. Kiểm tra `comparisons.json`, `congresses.json`, `essays.json` & `flashcards.json`
- **`comparisons.json` (3 bảng):** Đủ 3 bảng bắt buộc (`cmp-cuong-linh-luan-cuong`, `cmp-4-chien-luoc-my`, `cmp-dai-hoi-iv-xiii`), bảng 3 đã cập nhật đầy đủ **Đại hội XIII (2021)** với các mốc `2025 – 2030 – 2045`, CMCN 4.0 và chuyển đổi số quốc gia.
- **`congresses.json` (13 kỳ Đại hội `DH-I` → `DH-XIII`):** Chuẩn xác thời gian, địa điểm, Tổng Bí thư (kèm Chủ tịch Đảng Hồ Chí Minh ở `DH-II`, `DH-III`), tên Đảng từng thời kỳ và trích dẫn trang sách in (`printedPage` + `pdfPage` khớp công thức `floor((tr - 8) / 2)`).
- **`essays.json` (43 câu `E01`–`E43`):** Hợp nhất đủ 4 nguồn (`at20-2025`, `tu-luan-29`, `de-cuong-cu`, `pdf-p216`), 100% câu có `rubricChecklist` tổng trọng số `= 100`, `studentReflection` bám sát chuyên ngành Kỹ thuật Mật mã / ATTT KMA, và mọi `keyQuote` có độ khớp cao với văn bản sách gốc.
- **`flashcards.json` (60 thẻ `FC01`–`FC60`):** Phủ đủ Chương nhập môn (2), Chương 1 (20), Chương 2 (19), Chương 3 (19), 100% `pageImage` tồn tại trong `public/textbook_pages/`.

---

## 3. Review Mã Nguồn Frontend (`src/`)

- **`src/utils/shuffle.ts`**: Cài đặt thuật toán `fisherYatesShuffle<T>` chuẩn O(n), sao chép mảng mới `[...items]` không làm đột biến dữ liệu gốc.
- **`src/components/QuizEngine.tsx`**:
  - Xáo trộn 2 tầng (thứ tự câu hỏi mặc định `shuffleQuestionOrder = true`, thứ tự 4 đáp án A/B/C/D luôn bật bắt buộc).
  - Nhãn `A/B/C/D` gán theo vị trí sau shuffle; chấm điểm tuyệt đối qua `selectedId === q.correctOptionId`.
  - Hỗ trợ đầy đủ đồng hồ đếm ngược, gắn cờ, lưu sao, lọc câu sai/gắn cờ sau nộp bài, phím tắt `1–4`, `Enter` / `←` / `→`.
- **`src/components/CitationBox.tsx` & `src/components/TextbookPageModal.tsx`**:
  - Hiển thị trạng thái `verified` / `needs_verification`, `correctionNote`, `verbatimQuote`, hỗ trợ Zoom `75%–200%`, chuyển trang liền kề `11..439`, thông báo an toàn nếu thuộc Lời giới thiệu (`tr. 7–10`) hoặc lỗi tải ảnh (`onError`).
  - *Ghi chú UX nhỏ (không chặn nghiệm thu):* Với 6 câu tự luận `E38`–`E43` có `p216_essays.webp` đi kèm các trang sách in (`tr. 315, 380...`), `TextbookPageModal` ưu tiên mở thẳng ảnh `p216_essays.webp` (tờ tự luận PDF tr. 216) nên không chuyển qua các trang sách in khác trong cùng modal đó. Không ảnh hưởng đến tính đúng đắn hay chức năng cốt lõi.
- **`src/pages/EssaysPage.tsx`**: Cho phép lọc theo Chương, Dạng bài, Nguồn, tìm kiếm, gõ nháp tự động lưu `localStorage`, tự chấm Rubric Checklist (tổng 100%), Highlight từ khóa ăn điểm, liên hệ sinh viên KMA và tab 3 Bảng so sánh cốt lõi.
- **`src/utils/storage.ts`, `src/utils/dataLoader.ts`, `src/utils/textbookPages.ts`, `src/types/schema.ts`**: Tuân thủ chính xác `docs/ARCHITECTURE_AND_SCHEMA.md`.

---

## 4. Kết Luận Nghiệm Thu

Toàn bộ dữ liệu nội dung, đối chiếu lịch sử Giáo trình 2021, ảnh scan trang sách, mã nguồn Frontend và các kịch bản kiểm thử tự động đều đạt 100% tiêu chí Definition of Done. Dự án **đủ điều kiện bàn giao cho người dùng**.
