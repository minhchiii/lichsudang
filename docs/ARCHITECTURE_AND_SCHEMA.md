# Kiến Trúc Hệ Thống & Data Contract — Web Ôn Thi Lịch Sử ĐCSVN (KMA)

> **Phiên bản:** `1.0.0` (Locked Data Contract cho Frontend, Content Verification & QA Audit)  
> **Nguồn chân lý duy nhất (Single Source of Truth):** *Giáo trình Lịch sử Đảng Cộng sản Việt Nam* (Bộ GD&ĐT, NXB Chính trị quốc gia Sự thật, 2021).

---

## 1. Tech Stack & Cấu Trúc Thư Mục Dự Án

### 1.1. Tech Stack
- **Build & Runtime:** Vite + React 18 + TypeScript (`strict: true`).
- **Styling & Icons:** Tailwind CSS (hỗ trợ Light / Dark mode học thuật) + `lucide-react`.
- **Kiến trúc triển khai:** **100% Static SPA** — không cần backend server. Toàn bộ dữ liệu học tập được fetch tĩnh từ `/data/*.json` (`public/data/*.json`) và ảnh trang sách gốc từ `/textbook_pages/*.webp` (`public/textbook_pages/*.webp`), tiến độ học lưu trên trình duyệt qua `localStorage` kèm tính năng Export/Import JSON.

### 1.2. Cấu Trúc Thư Mục & Phân Quyền Sở Hữu
```text
on-thi-lich-su-dang/
├── docs/
│   └── ARCHITECTURE_AND_SCHEMA.md      # [senior-architect] Kiến trúc & Data Contract chuẩn
├── scripts/                            # [worker-textbook, worker-exams-raw, QA] Scripts xử lý & kiểm định
├── data/
│   └── raw/                            # Dữ liệu thô trung gian (OCR sách, raw XML/PDF/ảnh đề thi)
├── public/
│   ├── textbook_pages/                 # [worker-textbook] 429 ảnh trang sách WebP + tờ tự luận p.216
│   │   ├── p011.webp ... p439.webp     # Zero-padded 3 chữ số theo số trang sách in (tr. 11 -> 439)
│   │   └── p216_essays.webp            # Trang PDF 216 (6 câu tự luận liên hệ thực tiễn + gợi ý)
│   └── data/                           # [Content Verification] 6 file JSON chuẩn hóa phục vụ Web App
│       ├── questions.json              # Ngân hàng câu hỏi trắc nghiệm đã đối chiếu Giáo trình 2021
│       ├── exam_sets.json              # Cấu hình 6 bộ đề gốc KMA map sang questionIds
│       ├── essays.json                 # Ngân hàng tự luận hợp nhất từ 4 nguồn + rubric + liên hệ KMA
│       ├── comparisons.json            # 3 bảng so sánh cốt lõi (đã cập nhật Đại hội XIII)
│       ├── congresses.json             # Hệ thống hóa 13 kỳ Đại hội Đảng (I -> XIII)
│       └── flashcards.json             # Flashcard & Timeline sự kiện / văn kiện trọng tâm
└── src/                                # [worker-frontend] Mã nguồn giao diện React + TypeScript
    ├── types/
    │   └── schema.ts                   # Khai báo TypeScript interfaces khớp 100% mục 2 bên dưới
    ├── utils/
    │   ├── shuffle.ts                  # Thuật toán Fisher-Yates shuffle bắt buộc
    │   ├── storage.ts                  # Quản lý localStorage & Export/Import backup JSON
    │   └── textbookPages.ts            # Helper chuẩn hóa URL ảnh trang sách & dải trang
    ├── components/
    └── pages/
```

---

## 2. Data Contract Chi Tiết (`src/types/schema.ts` & `public/data/*.json`)

`worker-frontend` định nghĩa `src/types/schema.ts` **khớp chính xác 100%** với các kiểu dưới đây, và nhóm **Content Verification** xuất 6 file JSON tại `public/data/*.json` tuân thủ tuyệt đối tên trường, kiểu dữ liệu và giá trị enum.

```typescript
// ============================================================================
// SHARED ENUMS & PRIMITIVES
// ============================================================================

/**
 * Mã chương theo Giáo trình Lịch sử ĐCSVN 2021:
 * - 0: Chương nhập môn (tr. 11 - 34)
 * - 1: Chương 1 (1930 - 1945) (tr. 35 - 126)
 * - 2: Chương 2 (1945 - 1975) (tr. 127 - 236)
 * - 3: Chương 3 (1975 - nay) (tr. 237 - 408) & Kết luận (tr. 409 - 434)
 */
export type ChapterId = 0 | 1 | 2 | 3;

/**
 * Mã định danh chuẩn cho 13 kỳ Đại hội Đảng (dùng chung để join giữa
 * questions.json, congresses.json, essays.json và flashcards.json).
 */
export type CongressTag =
  | "DH-I"
  | "DH-II"
  | "DH-III"
  | "DH-IV"
  | "DH-V"
  | "DH-VI"
  | "DH-VII"
  | "DH-VIII"
  | "DH-IX"
  | "DH-X"
  | "DH-XI"
  | "DH-XII"
  | "DH-XIII";

/** Mã định danh 6 bộ đề / ngân hàng trắc nghiệm KMA */
export type ExamSourceId =
  | "at20-2025"
  | "thay-cuong"
  | "at17"
  | "ct8"
  | "kthp-2020-2021"
  | "bank-238";

/** Mã định danh 4 nguồn tài liệu tự luận gốc */
export type EssaySourceId =
  | "at20-2025"
  | "tu-luan-29"
  | "de-cuong-cu"
  | "pdf-p216";

/** Phân loại câu hỏi tự luận */
export type EssayCategory =
  | "ly-thuyet"
  | "so-sanh"
  | "lien-he-thuc-tien"
  | "dai-hoi";

/** Trạng thái xác thực trích dẫn chống ảo giác */
export type CitationStatus = "verified" | "needs_verification";

// ============================================================================
// 2.1. public/data/questions.json -> Question[]
// ============================================================================

export interface QuestionOption {
  /**
   * ID nội bộ của phương án, duy nhất trong phạm vi 1 câu hỏi (VD: "a", "b", "c", "d").
   * Dùng để đối chiếu với `correctOptionId` sau khi shuffle vị trí hiển thị.
   */
  id: string;
  /**
   * Nội dung phương án ĐÃ LÀM SẠCH.
   * BẮT BUỘC: KHÔNG gắn cứng tiền tố "A.", "B.", "C.", "D." hay dấu "*" vào đầu chuỗi.
   */
  text: string;
}

export interface ExamQuestionSource {
  examId: ExamSourceId;
  /** Tên hiển thị nguồn đề (VD: "Cuối kỳ AT20 (2025)", "Giữa kỳ thầy Cường") */
  examName: string;
  /** Số thứ tự câu gốc trong đề đó (VD: 1..40 hoặc 1..238) */
  originalNumber: number;
}

export interface QuestionCitation {
  /** Chương và mục cụ thể trong Giáo trình 2021 (VD: "Chương 3, Mục I.2") */
  chapterSection: string;
  /**
   * Số trang sách in Giáo trình 2021 (VD: "256" hoặc "256-257").
   * Không ghi tiền tố "tr." trong giá trị này (UI tự hiển thị `tr. ${printedPage}`).
   * Nếu thuộc Lời giới thiệu thiếu trong bản scan (tr. 7-10), ghi rõ "7-10".
   */
  printedPage: string;
  /** Số trang PDF gốc (1..215) theo công thức ánh xạ, hoặc null nếu ngoài vùng scan */
  pdfPage: number | null;
  /**
   * Danh sách đường dẫn ảnh trang sách tương ứng để mở Modal xem trực tiếp.
   * Định dạng chuẩn: ["/textbook_pages/p256.webp"] (zero-pad 3 chữ số).
   */
  pageImages: string[];
  /** Đoạn trích ngắn NGUYÊN VĂN (1-3 câu) từ Giáo trình 2021 (đã lọc bỏ watermark) */
  verbatimQuote: string;
  /** Chỉ gắn "verified" khi đã đối chiếu khớp thực tế với văn bản trang sách in */
  status: CitationStatus;
  /** Ghi chú minh bạch nếu status === "needs_verification" */
  note?: string;
}

export interface Question {
  /** Mã câu hỏi duy nhất toàn hệ thống (VD: "Q001" .. "Q380") */
  id: string;
  /** Nội dung câu hỏi đã làm sạch OCR, không chứa tiền tố "Câu 1." */
  question: string;
  /** Đủ 4 phương án lựa chọn (không chứa nhãn cứng A/B/C/D trong text) */
  options: QuestionOption[];
  /** Khớp chính xác với 1 `option.id` trong mảng `options` */
  correctOptionId: string;
  /** Mã chương (0 | 1 | 2 | 3) */
  chapter: ChapterId;
  /** Tên chương hiển thị (VD: "Chương nhập môn", "Chương 1 (1930 - 1945)") */
  chapterTitle: string;
  /**
   * Mảng tag các kỳ Đại hội liên quan (VD: ["DH-VI"], ["DH-VI", "DH-XIII"], hoặc []).
   * Phục vụ bộ lọc Chuyên đề Đại hội (~70% trọng tâm đề thi KMA).
   */
  congressTags: CongressTag[];
  /** Truy vết câu hỏi xuất hiện ở những đề thi nào */
  examSources: ExamQuestionSource[];
  /**
   * Giải thích chi tiết:
   * (1) Vì sao đáp án đúng chính xác theo Giáo trình 2021.
   * (2) Vì sao các phương án nhiễu sai / phân biệt các mốc hoặc kỳ Đại hội dễ nhầm.
   */
  explanation: string;
  /** Thông tin trích dẫn chuẩn xác từ Giáo trình 2021 */
  citation: QuestionCitation;
  /**
   * Ghi chú đính chính nếu tài liệu gốc / cộng đồng / ảnh bài làm sinh viên đánh sai đáp án
   * (VD: Câu 88 Trắc nghiệm_.docx đánh *C sửa thành A theo tr. 256; Câu 6 bản chép đề thầy Cường...).
   */
  correctionNote?: string;
}

// ============================================================================
// 2.2. public/data/exam_sets.json -> ExamSet[]
// ============================================================================

export interface ExamSet {
  id: ExamSourceId;
  /** Tên đầy đủ bộ đề (VD: "Đề thi Cuối kỳ 2025 - KMA (Khóa AT20)") */
  title: string;
  /** Nhãn ngắn gọn trên tab/badge (VD: "AT20 2025", "Thầy Cường") */
  shortName: string;
  /** Mô tả nguồn gốc, phạm vi kiến thức và lưu ý của bộ đề */
  description: string;
  /** Thời gian làm bài chuẩn tính bằng phút (VD: 45, 30, 60) */
  durationMinutes: number;
  /** Loại đề để phân nhóm hiển thị */
  examType: "cuoi-ky" | "giua-ky" | "ngan-hang";
  /** Năm của đề thi nếu xác định (VD: "2025", "2021") */
  year?: string;
  /** Nhãn nổi bật trên UI (VD: "Đề mới nhất - Có ĐH XIII") */
  badge?: string;
  /** Danh sách `Question.id` thuộc bộ đề này */
  questionIds: string[];
}

// ============================================================================
// 2.3. public/data/essays.json -> EssayQuestion[]
// ============================================================================

export interface EssaySourceRef {
  sourceId: EssaySourceId;
  /** Tên nguồn hiển thị (VD: "Đề tự luận Cuối kỳ 2025 AT20", "Trang PDF 216 Giáo trình") */
  sourceName: string;
  /** Vị trí gốc trong nguồn (VD: "Đề 1 - Câu 1", "Câu 5") */
  originalLabel?: string;
}

export interface EssayOutlineSubSection {
  subHeading: string;
  points: string[];
}

export interface EssayOutlineNode {
  /** Luận điểm lớn trong phần Thân bài */
  heading: string;
  /** Các ý triển khai trực tiếp */
  points: string[];
  /** Các tiểu mục con (nếu luận điểm chia nhiều tầng) */
  subSections?: EssayOutlineSubSection[];
}

export interface EssayOutline {
  /** Mở bài / Bối cảnh lịch sử dẫn nhập */
  introduction: string[];
  /** Hệ thống luận điểm chính dạng cây */
  body: EssayOutlineNode[];
  /** Kết luận / Ý nghĩa lịch sử / Bài học kinh nghiệm */
  conclusion: string[];
}

export interface EssayRubricItem {
  /** ID mục chấm trong phạm vi câu tự luận (VD: "r1", "r2"...) */
  id: string;
  /** Nội dung tiêu chí cần nhớ / viết đủ để đạt điểm */
  label: string;
  /** Trọng số phần trăm (Tổng `weight` của tất cả item trong 1 câu = 100) */
  weight: number;
}

export interface EssayCitation {
  chapterSection: string;
  printedPage: string;
  pdfPage: number | null;
  pageImages: string[];
  /** Luận điểm gốc hoặc câu trích dẫn chìa khóa từ Giáo trình 2021 */
  keyQuote: string;
  status: CitationStatus;
  note?: string;
}

export interface EssayQuestion {
  /** Mã câu tự luận duy nhất (VD: "E01" .. "E35") */
  id: string;
  /** Đề bài tự luận chuẩn hóa */
  title: string;
  chapter: ChapterId;
  chapterTitle: string;
  category: EssayCategory;
  /** Gắn tag Đại hội nếu câu tự luận hỏi về kỳ Đại hội cụ thể */
  congressTags?: CongressTag[];
  /** Hợp nhất từ những nguồn nào trong 4 nguồn tự luận */
  sources: EssaySourceRef[];
  /** Dàn ý chuẩn chấm điểm (Mở bài - Thân bài dạng cây - Kết luận) */
  outline: EssayOutline;
  /** Danh sách từ khóa "ăn điểm" phục vụ chế độ Highlight Keywords trên UI */
  keywords: string[];
  /** Checklist tự chấm mức độ thuộc bài (tổng weight = 100) */
  rubricChecklist: EssayRubricItem[];
  /** Gợi ý liên hệ thực tiễn sát với sinh viên kỹ thuật / An toàn thông tin KMA */
  studentReflection: string;
  /** Trích dẫn Giáo trình 2021 */
  citation: EssayCitation;
}

// ============================================================================
// 2.4. public/data/comparisons.json -> ComparisonTable[]
// ============================================================================

export interface ComparisonColumn {
  /** Khóa cột dùng trong `row.cells[column.key]` (VD: "cuong_linh_2_1930") */
  key: string;
  /** Tiêu đề cột (VD: "Cương lĩnh chính trị đầu tiên (2/1930)") */
  label: string;
  /** Phụ đề cột (VD: "Nguyễn Ái Quốc soạn thảo") */
  subLabel?: string;
}

export interface ComparisonRow {
  /** Tiêu chí so sánh (cột đầu tiên bên trái, VD: "Nhiệm vụ cốt lõi", "Lực lượng cách mạng") */
  criterion: string;
  /** Nội dung ứng với từng `ComparisonColumn.key` */
  cells: Record<string, string>;
  /** Các từ khóa quan trọng trong hàng để highlight nhanh */
  highlightKeywords?: string[];
}

export interface ComparisonTable {
  /**
   * 3 ID chuẩn bắt buộc có:
   * - "cmp-cuong-linh-luan-cuong": Cương lĩnh 2/1930 vs Luận cương 10/1930
   * - "cmp-4-chien-luoc-my": 4 chiến lược chiến tranh của Mỹ (1954 - 1973)
   * - "cmp-dai-hoi-iv-xiii": Quan điểm chỉ đạo các Đại hội IV -> XIII (đã cập nhật ĐH XIII)
   */
  id: string;
  title: string;
  subtitle: string;
  chapter: ChapterId;
  columns: ComparisonColumn[];
  rows: ComparisonRow[];
  /** Nhận định tổng kết / Điểm giống & khác nhau cốt lõi rút ra khi làm bài thi */
  keyTakeaway: string;
  citation: {
    chapterSection: string;
    printedPage: string;
    pageImages: string[];
  };
}

// ============================================================================
// 2.5. public/data/congresses.json -> CongressSummary[]
// ============================================================================

export interface CongressSummary {
  /** Mã chuẩn "DH-I" .. "DH-XIII" (dùng để nhảy thẳng sang lọc câu hỏi trắc nghiệm) */
  id: CongressTag;
  /** Số La Mã hiển thị: "I" .. "XIII" */
  romanNumeral: string;
  /** Thứ tự số nguyên 1 .. 13 để sort chuẩn */
  order: number;
  /** Tên đầy đủ kỳ Đại hội */
  name: string;
  /** Tên chính thức của Đảng tại kỳ Đại hội đó */
  partyNameAtTime: string;
  /** Thời gian diễn ra (VD: "15 - 18/12/1986") */
  time: string;
  /** Năm diễn ra (VD: 1986) */
  year: number;
  /** Địa điểm tổ chức (VD: "Ma Cao (Trung Quốc)", "Chiêm Hóa, Tuyên Quang", "Hà Nội") */
  location: string;
  /** Tổng Bí thư (kèm chú thích Chủ tịch Đảng nếu có như ở ĐH II, ĐH III) */
  generalSecretary: string;
  chapter: ChapterId;
  era:
    | "truoc-1945"
    | "khang-chien-1945-1975"
    | "ca-nuoc-xhcn-1975-1985"
    | "doi-moi-1986-nay";
  /** Bối cảnh lịch sử chủ yếu */
  context: string;
  /** Nội dung / Đường lối / Chủ trương cốt lõi */
  corePolicies: string[];
  /** Điểm đột phá / Từ khóa nhận diện nhanh hay hỏi trong trắc nghiệm KMA */
  breakthroughs: string[];
  citation: {
    chapterSection: string;
    printedPage: string;
    pdfPage: number | null;
    pageImages: string[];
  };
}

// ============================================================================
// 2.6. public/data/flashcards.json -> FlashcardItem[]
// ============================================================================

export type FlashcardType =
  | "moc-thoi-gian"
  | "van-kien"
  | "dai-hoi"
  | "hoi-nghi-tw"
  | "nhan-vat-khai-niem";

export interface FlashcardItem {
  id: string;
  /** Mặt trước thẻ (Câu hỏi gợi nhớ / Mốc thời gian / Tên văn kiện) */
  front: string;
  /** Mặt sau thẻ (Đáp án ngắn gọn / Nội dung cốt lõi / Ý nghĩa) */
  back: string;
  /** Nhãn thời gian hiển thị trên trục Timeline (VD: "03/02/1930", "12/1986") */
  dateLabel: string;
  /** Năm số nguyên để sắp xếp Timeline (VD: 1930) */
  sortYear: number;
  chapter: ChapterId;
  type: FlashcardType;
  congressTag?: CongressTag;
  printedPage?: string;
  pageImage?: string;
}
```

---

## 3. Đặc Tả Kỹ Thuật Frontend & Anti-Hallucination

### 3.1. Công Thức Ánh Xạ Trang Sách Bất Biến & Quy Chuẩn Đường Dẫn Ảnh
Giáo trình 2021 (`216 trang PDF`) là bản scan khổ ngang 2 trang sách in trên 1 trang PDF (`2-up`), thiếu *Lời giới thiệu* (`tr. 7–10`):
- **`PDF trang 1`**: Nửa trái = Bìa sách; Nửa phải = **`tr. 11`** → `/textbook_pages/p011.webp`.
- **`PDF trang p` (`2 <= p <= 215`)**:
  - Trang sách in bên trái: `printed_page = 2 * p + 8` (`tr. 12, 14, ..., 438`).
  - Trang sách in bên phải: `printed_page = 2 * p + 9` (`tr. 13, 15, ..., 439`).
  - Công thức suy ngược từ `printed_page` (`12 <= tr <= 439`) sang `pdfPage`: `pdfPage = Math.floor((tr - 8) / 2)`.
- **`PDF trang 216`**: Tờ 6 câu tự luận liên hệ thực tiễn + gợi ý trả lời → `/textbook_pages/p216_essays.webp`.
- **Định dạng tên file ảnh bắt buộc**: `p` + số trang in **zero-padded 3 chữ số** + `.webp` (VD: `tr. 11` → `/textbook_pages/p011.webp`, `tr. 256` → `/textbook_pages/p256.webp`).
- **Quy tắc cho Frontend (`src/utils/textbookPages.ts`)**:
  - Luôn chuẩn hóa đường dẫn qua `import.meta.env.BASE_URL` để chạy ổn định ở cả `npm run dev` lẫn build tĩnh.
  - Nếu `citation.pageImages` rỗng nhưng `citation.printedPage` có dạng `"256"` hoặc `"256-258"`, tự động parse thành mảng `["/textbook_pages/p256.webp", ...]` trong miền hợp lệ `11..439`.

### 3.2. Thuật Toán Fisher-Yates Shuffle Bắt Buộc (`src/utils/shuffle.ts`)
> **Lý do sống còn:** Trong file gốc `Trắc nghiệm_.docx`, `235/238` câu có đáp án đúng nằm ở vị trí `A`. Nếu không shuffle, người học sẽ nhớ vị trí `A` thay vì nhớ kiến thức.

1. **Hàm chuẩn `fisherYatesShuffle<T>(items: readonly T[]): T[]`**:
   - Tạo bản sao mảng mới (không mutate dữ liệu gốc trong store).
   - Duyệt ngược `for (let i = copy.length - 1; i > 0; i--)` với `const j = Math.floor(Math.random() * (i + 1))` và hoán đổi `[copy[i], copy[j]] = [copy[j], copy[i]]`.
2. **Áp dụng hai tầng trong MỌI phiên Luyện tập & Thi thử KMA**:
   - **Tầng 1:** Xáo trộn thứ tự danh sách câu hỏi (`fisherYatesShuffle(selectedQuestions)`). *(Cho phép tùy chọn giữ thứ tự câu gốc duy nhất khi người dùng bật công tắc "Xem theo thứ tự đề gốc" ở chế độ tra cứu, nhưng mặc định khi vào làm bài là `true`).*
   - **Tầng 2 (BẮT BUỘC 100%, không bao giờ tắt):** Xáo trộn mảng 4 phương án `options` của từng câu hỏi (`fisherYatesShuffle(q.options)`).
3. **Hiển thị nhãn & Chấm điểm**:
   - Nhãn `A`, `B`, `C`, `D` trên UI được gán động theo vị trí sau khi shuffle (`const DISPLAY_LABELS = ["A", "B", "C", "D"]`). Phím tắt `1..4` chọn phương án theo vị trí hiển thị `0..3` hiện tại.
   - **Chấm điểm duy nhất bằng:** `selectedOptionId === question.correctOptionId`. Tuyệt đối không chấm theo index hay ký tự nhãn hiển thị.

### 3.3. Kiến Trúc Modal Xem Trang Sách Gốc (`TextbookPageModal`)
- **Kích hoạt:** Khi bấm nút **"Xem trang sách gốc (tr. X)"** từ hộp trích dẫn Trắc nghiệm, Tự luận, Bảng so sánh hoặc Chuyên đề Đại hội.
- **Tính năng bắt buộc:**
  1. Hiển thị ảnh `/textbook_pages/pXXX.webp` sắc nét, kèm tiêu đề `Giáo trình Lịch sử ĐCSVN (2021) — Trang in ${currentPage} (PDF tr. ${pdfPage})`.
  2. Điều khiển **Zoom In / Zoom Out / Reset** (`75%`, `100%`, `125%`, `150%`, `200%`) và cuộn mượt trên cả Desktop lẫn Mobile.
  3. **Điều hướng trang liền kề (`← Trang trước` / `Trang sau →`)**: Nếu trích dẫn nằm vắt qua 2 trang (`printedPage: "256-257"`) hoặc sinh viên muốn đọc rộng hơn ngữ cảnh đoạn trước/sau, cho phép lật trực tiếp `p{N-1}.webp` / `p{N+1}.webp` trong biên `11..439`.
  4. Hiển thị khung **`verbatimQuote` / `keyQuote`** ngay phía trên hoặc cạnh ảnh để sinh viên đối chiếu nhanh mắt nhìn với chữ trong sách.
  5. **Fallback an toàn (`onError`)**: Nếu ảnh chưa sinh kịp hoặc câu hỏi thuộc *Lời giới thiệu* (`tr. 7–10` không có trong bản PDF scan), hiển thị thông báo rõ ràng thay vì biểu tượng ảnh vỡ.

### 3.4. Thiết Kế `localStorage` Persistence & Backup JSON (`src/utils/storage.ts`)
- **Storage Key:** `"kma_lsd_study_progress_v1"`
- **Cấu trúc State lưu trữ (`UserStudyProgress`)**:

```typescript
export interface QuestionAttemptStat {
  attempts: number;
  correct: number;
  wrong: number;
  lastSelectedOptionId: string;
  lastIsCorrect: boolean;
  lastAnsweredAt: string; // ISO 8601
}

export interface ExamSessionRecord {
  id: string;
  mode: "thi-thu-kma" | "de-goc" | "chuyen-de-dai-hoi" | "chuong";
  title: string;
  totalQuestions: number;
  correctCount: number;
  scoreScale10: number; // Làm tròn 2 chữ số thập phân: Math.round((correct / total) * 1000) / 100
  durationSeconds: number;
  completedAt: string; // ISO 8601
}

export interface EssayUserProgress {
  draftText: string;
  checkedRubricIds: string[];
  masteryPercent: number; // 0..100 tính theo tổng weight các rubric đã tích
  updatedAt: string;
}

export interface UserStudyProgress {
  version: 1;
  updatedAt: string;
  theme: "light" | "dark";
  /** Thống kê đúng/sai từng câu -> nguồn dữ liệu cho chế độ "Làm lại câu sai" */
  questionStats: Record<string, QuestionAttemptStat>;
  /** Danh sách Question.id được đánh dấu sao */
  starredQuestionIds: string[];
  /** Lịch sử các lần nộp bài phòng thi thử (giữ tối đa 50 phiên gần nhất) */
  examHistory: ExamSessionRecord[];
  /** Bản nháp dàn ý & checklist tự chấm của từng câu tự luận (key = EssayQuestion.id) */
  essayProgress: Record<string, EssayUserProgress>;
  /** Danh sách FlashcardItem.id đã thuộc */
  flashcardKnownIds: string[];
}
```

- **Cơ chế Export / Import Backup**:
  - **Export:** Xuất toàn bộ object `UserStudyProgress` ra file tải về `on-thi-lsd-kma-backup-YYYY-MM-DD.json`.
  - **Import:** Đọc file `.json`, kiểm tra `data && data.version === 1 && typeof data.questionStats === "object"`, chuẩn hóa các trường thiếu về giá trị mặc định an toàn rồi lưu lại vào `localStorage` và cập nhật React state ngay lập tức (không làm crash ứng dụng nếu người dùng chọn nhầm file JSON khác).

### 3.5. Quy Tắc Chống Ảo Giác (Zero-Hallucination Quality Gate) Cho Content & QA
1. **Đối chiếu đáp án 100% với Giáo trình 2021:** Không tin mù quáng dấu `*` trong `Trắc nghiệm_.docx`, màu tô xanh trong `.docx` chép tay, hay nút radio thí sinh tích trên ảnh `AT20 2025` / `AT17` / `CT8` / `KTHP`. Mọi câu phát hiện bản gốc sai đáp án đều phải sửa lại cho đúng và ghi rõ vào `correctionNote`.
2. **Trích dẫn thật 100%:**
   - Mọi bản ghi có `citation.status === "verified"` bắt buộc phải có `printedPage` khớp đúng trang sách chứa thông tin và `verbatimQuote` trích nguyên văn từ văn bản OCR/ảnh trang sách đó (đã xóa watermark `"Photokhoahoc@gmail.com - Zalo: 0912 447 854"`).
   - Nghiêm cấm tự suy diễn số trang từ trí nhớ. Trường hợp sách diễn đạt rải rác nhiều trang hoặc thuộc phần thiếu scan (`tr. 7–10`), phải đặt `status: "needs_verification"` kèm `note` giải thích rõ phạm vi mục liên quan.
3. **Ràng buộc toàn vẹn dữ liệu (QA Script kiểm tra tự động):**
   - Mọi `Question` có đúng `4` phần tử trong `options`, không phần tử nào rỗng hoặc còn sót tiền tố `^[A-D][\.\)]\s*` hay `^\*`.
   - `options.some(o => o.id === correctOptionId)` phải bằng `true` cho 100% câu hỏi.
   - Mọi `questionId` trong `exam_sets.json` phải tồn tại trong `questions.json`.
   - Tổng `rubricChecklist.reduce((s, r) => s + r.weight, 0)` của mỗi câu trong `essays.json` bằng `100`.
   - Đủ 13 kỳ Đại hội (`DH-I` → `DH-XIII`) trong `congresses.json` và đủ 3 bảng so sánh cốt lõi (đã cập nhật Đại hội XIII) trong `comparisons.json`.
