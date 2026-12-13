import type {
  EssayUserProgress,
  ExamSessionRecord,
  UserStudyProgress,
} from '../types/schema';

export const STORAGE_KEY = 'kma_lsd_study_progress_v1';
const MAX_EXAM_HISTORY = 50;

export function createDefaultProgress(): UserStudyProgress {
  const prefersDark =
    typeof window !== 'undefined' &&
    window.matchMedia?.('(prefers-color-scheme: dark)').matches;

  return {
    version: 1,
    updatedAt: new Date().toISOString(),
    theme: prefersDark ? 'dark' : 'light',
    questionStats: {},
    starredQuestionIds: [],
    examHistory: [],
    essayProgress: {},
    flashcardKnownIds: [],
  };
}

export function normalizeProgress(raw: unknown): UserStudyProgress {
  const fallback = createDefaultProgress();
  if (!raw || typeof raw !== 'object') {
    return fallback;
  }
  const obj = raw as Record<string, unknown>;
  if (obj.version !== 1) {
    return fallback;
  }

  return {
    version: 1,
    updatedAt: typeof obj.updatedAt === 'string' ? obj.updatedAt : fallback.updatedAt,
    theme: obj.theme === 'dark' ? 'dark' : 'light',
    questionStats:
      obj.questionStats && typeof obj.questionStats === 'object' && !Array.isArray(obj.questionStats)
        ? (obj.questionStats as UserStudyProgress['questionStats'])
        : {},
    starredQuestionIds: Array.isArray(obj.starredQuestionIds)
      ? obj.starredQuestionIds.filter((id): id is string => typeof id === 'string')
      : [],
    examHistory: Array.isArray(obj.examHistory)
      ? (obj.examHistory as ExamSessionRecord[]).slice(0, MAX_EXAM_HISTORY)
      : [],
    essayProgress:
      obj.essayProgress && typeof obj.essayProgress === 'object' && !Array.isArray(obj.essayProgress)
        ? (obj.essayProgress as Record<string, EssayUserProgress>)
        : {},
    flashcardKnownIds: Array.isArray(obj.flashcardKnownIds)
      ? obj.flashcardKnownIds.filter((id): id is string => typeof id === 'string')
      : [],
  };
}

export function loadStudyProgress(): UserStudyProgress {
  try {
    const raw = window.localStorage.getItem(STORAGE_KEY);
    if (!raw) return createDefaultProgress();
    const parsed: unknown = JSON.parse(raw);
    return normalizeProgress(parsed);
  } catch {
    return createDefaultProgress();
  }
}

export function saveStudyProgress(progress: UserStudyProgress): void {
  try {
    const next: UserStudyProgress = {
      ...progress,
      updatedAt: new Date().toISOString(),
    };
    window.localStorage.setItem(STORAGE_KEY, JSON.stringify(next));
  } catch {
    // Bỏ qua lỗi quota localStorage trong chế độ private
  }
}

export function recordQuestionAttempt(
  prev: UserStudyProgress,
  questionId: string,
  selectedOptionId: string,
  isCorrect: boolean
): UserStudyProgress {
  const existing = prev.questionStats[questionId];
  const now = new Date().toISOString();
  return {
    ...prev,
    updatedAt: now,
    questionStats: {
      ...prev.questionStats,
      [questionId]: {
        attempts: (existing?.attempts ?? 0) + 1,
        correct: (existing?.correct ?? 0) + (isCorrect ? 1 : 0),
        wrong: (existing?.wrong ?? 0) + (isCorrect ? 0 : 1),
        lastSelectedOptionId: selectedOptionId,
        lastIsCorrect: isCorrect,
        lastAnsweredAt: now,
      },
    },
  };
}

export function toggleStarredQuestion(
  prev: UserStudyProgress,
  questionId: string
): UserStudyProgress {
  const exists = prev.starredQuestionIds.includes(questionId);
  const starredQuestionIds = exists
    ? prev.starredQuestionIds.filter((id) => id !== questionId)
    : [...prev.starredQuestionIds, questionId];

  return {
    ...prev,
    updatedAt: new Date().toISOString(),
    starredQuestionIds,
  };
}

export function appendExamHistory(
  prev: UserStudyProgress,
  record: ExamSessionRecord
): UserStudyProgress {
  const nextHistory = [record, ...prev.examHistory].slice(0, MAX_EXAM_HISTORY);
  return {
    ...prev,
    updatedAt: new Date().toISOString(),
    examHistory: nextHistory,
  };
}

export function updateEssayUserProgress(
  prev: UserStudyProgress,
  essayId: string,
  patch: Partial<EssayUserProgress>
): UserStudyProgress {
  const current = prev.essayProgress[essayId] ?? {
    draftText: '',
    checkedRubricIds: [],
    masteryPercent: 0,
    updatedAt: new Date().toISOString(),
  };
  const now = new Date().toISOString();
  return {
    ...prev,
    updatedAt: now,
    essayProgress: {
      ...prev.essayProgress,
      [essayId]: {
        ...current,
        ...patch,
        updatedAt: now,
      },
    },
  };
}

export function toggleFlashcardKnown(
  prev: UserStudyProgress,
  flashcardId: string
): UserStudyProgress {
  const exists = prev.flashcardKnownIds.includes(flashcardId);
  const flashcardKnownIds = exists
    ? prev.flashcardKnownIds.filter((id) => id !== flashcardId)
    : [...prev.flashcardKnownIds, flashcardId];

  return {
    ...prev,
    updatedAt: new Date().toISOString(),
    flashcardKnownIds,
  };
}

export function exportProgressAsJson(progress: UserStudyProgress): void {
  const dateStr = new Date().toISOString().slice(0, 10);
  const fileName = `on-thi-lsd-kma-backup-${dateStr}.json`;
  const blob = new Blob([JSON.stringify(progress, null, 2)], {
    type: 'application/json;charset=utf-8',
  });
  const url = URL.createObjectURL(blob);
  const anchor = document.createElement('a');
  anchor.href = url;
  anchor.download = fileName;
  document.body.appendChild(anchor);
  anchor.click();
  document.body.removeChild(anchor);
  URL.revokeObjectURL(url);
}

export function parseImportedProgress(jsonText: string): {
  ok: boolean;
  progress?: UserStudyProgress;
  error?: string;
} {
  try {
    const parsed: unknown = JSON.parse(jsonText);
    if (!parsed || typeof parsed !== 'object') {
      return { ok: false, error: 'File JSON không đúng định dạng đối tượng.' };
    }
    const obj = parsed as Record<string, unknown>;
    if (obj.version !== 1 || typeof obj.questionStats !== 'object') {
      return {
        ok: false,
        error: 'File backup không đúng phiên bản schema (cần version: 1 và questionStats).',
      };
    }
    return {
      ok: true,
      progress: normalizeProgress(parsed),
    };
  } catch {
    return { ok: false, error: 'Không thể phân tích cú pháp file JSON.' };
  }
}
