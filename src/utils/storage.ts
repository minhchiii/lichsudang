import type {
  AppTabId,
  EssayUserProgress,
  ExamSessionRecord,
  SavedQuizSession,
  UiResumeState,
  UserStudyProgress,
} from '../types/schema';

export const STORAGE_KEY = 'kma_lsd_study_progress_v1';
const MAX_EXAM_HISTORY = 50;
const MAX_SAVED_SESSIONS = 30;
const VALID_TABS: ReadonlySet<AppTabId> = new Set([
  'dashboard',
  'quiz',
  'congresses',
  'flashcards',
  'essays',
]);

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
    activeQuizSessionKey: null,
    savedQuizSessions: {},
    uiState: { activeTab: 'dashboard' },
  };
}

function normalizeSavedQuizSessions(raw: unknown): Record<string, SavedQuizSession> {
  if (!raw || typeof raw !== 'object' || Array.isArray(raw)) return {};
  const result: Record<string, SavedQuizSession> = {};
  const entries = Object.entries(raw as Record<string, unknown>).slice(0, MAX_SAVED_SESSIONS);

  for (const [key, val] of entries) {
    if (!val || typeof val !== 'object' || Array.isArray(val)) continue;
    const s = val as Record<string, unknown>;
    if (!Array.isArray(s.questionIds) || typeof s.title !== 'string') continue;

    const questionIds = s.questionIds.filter((id): id is string => typeof id === 'string');
    if (questionIds.length === 0) continue;

    const optionOrders: Record<string, string[]> = {};
    if (s.optionOrders && typeof s.optionOrders === 'object' && !Array.isArray(s.optionOrders)) {
      for (const [qId, opts] of Object.entries(s.optionOrders as Record<string, unknown>)) {
        if (Array.isArray(opts)) {
          optionOrders[qId] = opts.filter((o): o is string => typeof o === 'string');
        }
      }
    }

    const answers: Record<string, string> = {};
    if (s.answers && typeof s.answers === 'object' && !Array.isArray(s.answers)) {
      for (const [qId, optId] of Object.entries(s.answers as Record<string, unknown>)) {
        if (typeof optId === 'string') {
          answers[qId] = optId;
        }
      }
    }

    result[key] = {
      sessionKey: typeof s.sessionKey === 'string' ? s.sessionKey : key,
      title: s.title,
      mode: s.mode === 'exam' ? 'exam' : 'practice',
      historyMode:
        s.historyMode === 'thi-thu-kma' ||
        s.historyMode === 'de-goc' ||
        s.historyMode === 'chuyen-de-dai-hoi' ||
        s.historyMode === 'chuong'
          ? s.historyMode
          : 'chuong',
      durationMinutes: typeof s.durationMinutes === 'number' ? s.durationMinutes : undefined,
      allowOriginalOrderToggle: Boolean(s.allowOriginalOrderToggle),
      shuffleQuestionOrder: s.shuffleQuestionOrder !== false,
      questionIds,
      optionOrders,
      currentIndex:
        typeof s.currentIndex === 'number' && s.currentIndex >= 0
          ? Math.min(s.currentIndex, questionIds.length - 1)
          : 0,
      answers,
      flaggedIds: Array.isArray(s.flaggedIds)
        ? s.flaggedIds.filter((id): id is string => typeof id === 'string')
        : [],
      isSubmitted: Boolean(s.isSubmitted),
      remainingSeconds:
        typeof s.remainingSeconds === 'number' && s.remainingSeconds >= 0
          ? s.remainingSeconds
          : (typeof s.durationMinutes === 'number' ? s.durationMinutes : 45) * 60,
      updatedAt: typeof s.updatedAt === 'string' ? s.updatedAt : new Date().toISOString(),
    };
  }
  return result;
}

function normalizeUiState(raw: unknown): UiResumeState {
  if (!raw || typeof raw !== 'object' || Array.isArray(raw)) {
    return { activeTab: 'dashboard' };
  }
  const u = raw as Record<string, unknown>;
  const activeTab =
    typeof u.activeTab === 'string' && VALID_TABS.has(u.activeTab as AppTabId)
      ? (u.activeTab as AppTabId)
      : 'dashboard';
  return {
    activeTab,
    essaySubTab: u.essaySubTab === 'comparisons' ? 'comparisons' : 'essays',
    selectedEssayId: typeof u.selectedEssayId === 'string' ? u.selectedEssayId : null,
    flashcardMode: u.flashcardMode === 'timeline' ? 'timeline' : 'deck',
    flashcardIdx: typeof u.flashcardIdx === 'number' && u.flashcardIdx >= 0 ? u.flashcardIdx : 0,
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

  const savedQuizSessions = normalizeSavedQuizSessions(obj.savedQuizSessions);
  const rawActiveKey =
    typeof obj.activeQuizSessionKey === 'string' ? obj.activeQuizSessionKey : null;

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
    activeQuizSessionKey:
      rawActiveKey && savedQuizSessions[rawActiveKey] ? rawActiveKey : null,
    savedQuizSessions,
    uiState: normalizeUiState(obj.uiState),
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

export function upsertSavedQuizSession(
  prev: UserStudyProgress,
  session: SavedQuizSession,
  setAsActive = true
): UserStudyProgress {
  const existing = prev.savedQuizSessions ?? {};
  const nextMap: Record<string, SavedQuizSession> = {
    ...existing,
    [session.sessionKey]: session,
  };

  // Giới hạn số phiên lưu tối đa để giữ gọn localStorage
  const keys = Object.keys(nextMap);
  if (keys.length > MAX_SAVED_SESSIONS) {
    keys.sort((a, b) => nextMap[a].updatedAt.localeCompare(nextMap[b].updatedAt));
    for (let i = 0; i < keys.length - MAX_SAVED_SESSIONS; i += 1) {
      if (keys[i] !== session.sessionKey) {
        delete nextMap[keys[i]];
      }
    }
  }

  return {
    ...prev,
    updatedAt: new Date().toISOString(),
    activeQuizSessionKey: setAsActive ? session.sessionKey : prev.activeQuizSessionKey,
    savedQuizSessions: nextMap,
  };
}

export function deleteSavedQuizSession(
  prev: UserStudyProgress,
  sessionKey: string
): UserStudyProgress {
  const existing = prev.savedQuizSessions ?? {};
  if (!existing[sessionKey] && prev.activeQuizSessionKey !== sessionKey) {
    return prev;
  }
  const nextMap = { ...existing };
  delete nextMap[sessionKey];
  return {
    ...prev,
    updatedAt: new Date().toISOString(),
    activeQuizSessionKey:
      prev.activeQuizSessionKey === sessionKey ? null : prev.activeQuizSessionKey,
    savedQuizSessions: nextMap,
  };
}

export function setActiveQuizSessionKey(
  prev: UserStudyProgress,
  sessionKey: string | null
): UserStudyProgress {
  if ((prev.activeQuizSessionKey ?? null) === sessionKey) return prev;
  return {
    ...prev,
    updatedAt: new Date().toISOString(),
    activeQuizSessionKey: sessionKey,
  };
}

export function updateUiResumeState(
  prev: UserStudyProgress,
  patch: Partial<UiResumeState>
): UserStudyProgress {
  return {
    ...prev,
    updatedAt: new Date().toISOString(),
    uiState: {
      ...(prev.uiState ?? {}),
      ...patch,
    },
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
