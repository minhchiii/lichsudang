// ============================================================================
// SHARED ENUMS & PRIMITIVES (Khớp 100% docs/ARCHITECTURE_AND_SCHEMA.md)
// ============================================================================

/**
 * Mã chương theo Giáo trình Lịch sử ĐCSVN 2021:
 * - 0: Chương nhập môn (tr. 11 - 34)
 * - 1: Chương 1 (1930 - 1945) (tr. 35 - 126)
 * - 2: Chương 2 (1945 - 1975) (tr. 127 - 236)
 * - 3: Chương 3 (1975 - nay) (tr. 237 - 408) & Kết luận (tr. 409 - 434)
 */
export type ChapterId = 0 | 1 | 2 | 3;

export type CongressTag =
  | 'DH-I'
  | 'DH-II'
  | 'DH-III'
  | 'DH-IV'
  | 'DH-V'
  | 'DH-VI'
  | 'DH-VII'
  | 'DH-VIII'
  | 'DH-IX'
  | 'DH-X'
  | 'DH-XI'
  | 'DH-XII'
  | 'DH-XIII';

export type ExamSourceId =
  | 'at20-2025'
  | 'thay-cuong'
  | 'at17'
  | 'ct8'
  | 'kthp-2020-2021'
  | 'bank-238';

export type EssaySourceId =
  | 'at20-2025'
  | 'tu-luan-29'
  | 'de-cuong-cu'
  | 'pdf-p216';

export type EssayCategory =
  | 'ly-thuyet'
  | 'so-sanh'
  | 'lien-he-thuc-tien'
  | 'dai-hoi';

export type CitationStatus = 'verified' | 'needs_verification';

// ============================================================================
// 1. public/data/questions.json -> Question[]
// ============================================================================

export interface QuestionOption {
  id: string;
  text: string;
}

export interface ExamQuestionSource {
  examId: ExamSourceId;
  examName: string;
  originalNumber: number;
}

export interface QuestionCitation {
  chapterSection: string;
  printedPage: string;
  pdfPage: number | null;
  pageImages: string[];
  verbatimQuote: string;
  status: CitationStatus;
  note?: string;
}

export interface Question {
  id: string;
  question: string;
  options: QuestionOption[];
  correctOptionId: string;
  chapter: ChapterId;
  chapterTitle: string;
  congressTags: CongressTag[];
  examSources: ExamQuestionSource[];
  explanation: string;
  citation: QuestionCitation;
  correctionNote?: string;
}

// ============================================================================
// 2. public/data/exam_sets.json -> ExamSet[]
// ============================================================================

export interface ExamSet {
  id: ExamSourceId;
  title: string;
  shortName: string;
  description: string;
  durationMinutes: number;
  examType: 'cuoi-ky' | 'giua-ky' | 'ngan-hang';
  year?: string;
  badge?: string;
  questionIds: string[];
}

// ============================================================================
// 3. public/data/essays.json -> EssayQuestion[]
// ============================================================================

export interface EssaySourceRef {
  sourceId: EssaySourceId;
  sourceName: string;
  originalLabel?: string;
}

export interface EssayOutlineSubSection {
  subHeading: string;
  points: string[];
}

export interface EssayOutlineNode {
  heading: string;
  points: string[];
  subSections?: EssayOutlineSubSection[];
}

export interface EssayOutline {
  introduction: string[];
  body: EssayOutlineNode[];
  conclusion: string[];
}

export interface EssayRubricItem {
  id: string;
  label: string;
  weight: number;
}

export interface EssayCitation {
  chapterSection: string;
  printedPage: string;
  pdfPage: number | null;
  pageImages: string[];
  keyQuote: string;
  status: CitationStatus;
  note?: string;
}

export interface EssayQuestion {
  id: string;
  title: string;
  chapter: ChapterId;
  chapterTitle: string;
  category: EssayCategory;
  congressTags?: CongressTag[];
  sources: EssaySourceRef[];
  outline: EssayOutline;
  keywords: string[];
  rubricChecklist: EssayRubricItem[];
  studentReflection: string;
  citation: EssayCitation;
}

// ============================================================================
// 4. public/data/comparisons.json -> ComparisonTable[]
// ============================================================================

export interface ComparisonColumn {
  key: string;
  label: string;
  subLabel?: string;
}

export interface ComparisonRow {
  criterion: string;
  cells: Record<string, string>;
  highlightKeywords?: string[];
}

export interface ComparisonTable {
  id: string;
  title: string;
  subtitle: string;
  chapter: ChapterId;
  columns: ComparisonColumn[];
  rows: ComparisonRow[];
  keyTakeaway: string;
  citation: {
    chapterSection: string;
    printedPage: string;
    pageImages: string[];
  };
}

// ============================================================================
// 5. public/data/congresses.json -> CongressSummary[]
// ============================================================================

export interface CongressSummary {
  id: CongressTag;
  romanNumeral: string;
  order: number;
  name: string;
  partyNameAtTime: string;
  time: string;
  year: number;
  location: string;
  generalSecretary: string;
  chapter: ChapterId;
  era:
    | 'truoc-1945'
    | 'khang-chien-1945-1975'
    | 'ca-nuoc-xhcn-1975-1985'
    | 'doi-moi-1986-nay';
  context: string;
  corePolicies: string[];
  breakthroughs: string[];
  citation: {
    chapterSection: string;
    printedPage: string;
    pdfPage: number | null;
    pageImages: string[];
  };
}

// ============================================================================
// 6. public/data/flashcards.json -> FlashcardItem[]
// ============================================================================

export type FlashcardType =
  | 'moc-thoi-gian'
  | 'van-kien'
  | 'dai-hoi'
  | 'hoi-nghi-tw'
  | 'nhan-vat-khai-niem';

export interface FlashcardItem {
  id: string;
  front: string;
  back: string;
  dateLabel: string;
  sortYear: number;
  chapter: ChapterId;
  type: FlashcardType;
  congressTag?: CongressTag;
  printedPage?: string;
  pageImage?: string;
}

// ============================================================================
// 7. localStorage UserStudyProgress
// ============================================================================

export interface QuestionAttemptStat {
  attempts: number;
  correct: number;
  wrong: number;
  lastSelectedOptionId: string;
  lastIsCorrect: boolean;
  lastAnsweredAt: string;
}

export interface ExamSessionRecord {
  id: string;
  mode: 'thi-thu-kma' | 'de-goc' | 'chuyen-de-dai-hoi' | 'chuong';
  title: string;
  totalQuestions: number;
  correctCount: number;
  scoreScale10: number;
  durationSeconds: number;
  completedAt: string;
}

export interface EssayUserProgress {
  draftText: string;
  checkedRubricIds: string[];
  masteryPercent: number;
  updatedAt: string;
}

export type AppTabId = 'dashboard' | 'quiz' | 'congresses' | 'flashcards' | 'essays';

export interface SavedQuizSession {
  sessionKey: string;
  title: string;
  mode: 'practice' | 'exam';
  historyMode: ExamSessionRecord['mode'];
  durationMinutes?: number;
  allowOriginalOrderToggle?: boolean;
  shuffleQuestionOrder: boolean;
  questionIds: string[];
  optionOrders: Record<string, string[]>;
  currentIndex: number;
  answers: Record<string, string>;
  flaggedIds: string[];
  isSubmitted: boolean;
  remainingSeconds: number;
  updatedAt: string;
}

export interface UiResumeState {
  activeTab?: AppTabId;
  essaySubTab?: 'essays' | 'comparisons';
  selectedEssayId?: string | null;
  flashcardMode?: 'deck' | 'timeline';
  flashcardIdx?: number;
}

export interface UserStudyProgress {
  version: 1;
  updatedAt: string;
  theme: 'light' | 'dark';
  questionStats: Record<string, QuestionAttemptStat>;
  starredQuestionIds: string[];
  examHistory: ExamSessionRecord[];
  essayProgress: Record<string, EssayUserProgress>;
  flashcardKnownIds: string[];
  activeQuizSessionKey?: string | null;
  savedQuizSessions?: Record<string, SavedQuizSession>;
  uiState?: UiResumeState;
}
