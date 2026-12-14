import React, { useCallback, useEffect, useMemo, useRef, useState } from 'react';
import {
  AlertCircle,
  ArrowLeft,
  ArrowRight,
  CheckCircle2,
  Clock,
  Flag,
  Keyboard,
  RotateCcw,
  Send,
  Shuffle,
  Star,
  XCircle,
} from 'lucide-react';
import type {
  ExamSessionRecord,
  Question,
  QuestionOption,
  SavedQuizSession,
} from '../types/schema';
import { OPTION_DISPLAY_LABELS } from '../utils/constants';
import { fisherYatesShuffle } from '../utils/shuffle';
import { CitationBox } from './CitationBox';

export type QuizSessionMode = 'practice' | 'exam';

export interface QuizSessionConfig {
  sessionKey: string;
  title: string;
  mode: QuizSessionMode;
  historyMode: ExamSessionRecord['mode'];
  durationMinutes?: number;
  questions: Question[];
  allowOriginalOrderToggle?: boolean;
}

interface ShuffledQuestionItem {
  question: Question;
  shuffledOptions: QuestionOption[];
}

interface QuizEngineProps {
  config: QuizSessionConfig;
  savedSession?: SavedQuizSession | null;
  starredIds: string[];
  onToggleStar: (questionId: string) => void;
  onAnswerAttempt: (questionId: string, selectedOptionId: string, isCorrect: boolean) => void;
  onCompleteExam: (record: ExamSessionRecord) => void;
  onSaveSession: (session: SavedQuizSession) => void;
  onClearSavedSession: (sessionKey: string) => void;
  onExit: () => void;
  onOpenTextbook: (payload: {
    chapterSection: string;
    printedPage: string;
    pageImages: string[];
    quote: string;
  }) => void;
}

function formatTime(seconds: number): string {
  const m = Math.floor(seconds / 60);
  const s = seconds % 60;
  return `${String(m).padStart(2, '0')}:${String(s).padStart(2, '0')}`;
}

function buildFreshItems(
  questions: Question[],
  shuffleOrder: boolean
): ShuffledQuestionItem[] {
  const orderedQuestions = shuffleOrder
    ? fisherYatesShuffle(questions)
    : [...questions];

  return orderedQuestions.map((q) => ({
    question: q,
    shuffledOptions: fisherYatesShuffle(q.options),
  }));
}

function restoreItemsFromSaved(
  questions: Question[],
  saved: SavedQuizSession
): ShuffledQuestionItem[] | null {
  const qMap = new Map(questions.map((q) => [q.id, q]));
  const restored: ShuffledQuestionItem[] = [];
  const seen = new Set<string>();

  for (const qId of saved.questionIds) {
    const q = qMap.get(qId);
    if (!q || seen.has(qId)) continue;
    seen.add(qId);

    const optOrder = saved.optionOrders[qId];
    let shuffledOptions: QuestionOption[];
    if (optOrder && optOrder.length === q.options.length) {
      const optMap = new Map(q.options.map((o) => [o.id, o]));
      const mapped = optOrder
        .map((id) => optMap.get(id))
        .filter((o): o is QuestionOption => Boolean(o));
      shuffledOptions =
        mapped.length === q.options.length ? mapped : fisherYatesShuffle(q.options);
    } else {
      shuffledOptions = fisherYatesShuffle(q.options);
    }

    restored.push({ question: q, shuffledOptions });
  }

  if (restored.length === 0) return null;

  // Với chế độ luyện tập, bổ sung câu mới (nếu có) vào cuối để không sót
  if (saved.mode === 'practice' && restored.length < questions.length) {
    const extra = questions.filter((q) => !seen.has(q.id));
    for (const q of extra) {
      restored.push({
        question: q,
        shuffledOptions: fisherYatesShuffle(q.options),
      });
    }
  }

  return restored;
}

export const QuizEngine: React.FC<QuizEngineProps> = ({
  config,
  savedSession,
  starredIds,
  onToggleStar,
  onAnswerAttempt,
  onCompleteExam,
  onSaveSession,
  onClearSavedSession,
  onExit,
  onOpenTextbook,
}) => {
  const initialSeconds = (config.durationMinutes ?? 45) * 60;

  const [initialBundle] = useState(() => {
    if (savedSession && savedSession.sessionKey === config.sessionKey) {
      const restoredItems = restoreItemsFromSaved(config.questions, savedSession);
      if (restoredItems) {
        return {
          items: restoredItems,
          shuffleQuestionOrder: savedSession.shuffleQuestionOrder,
          currentIndex: Math.min(savedSession.currentIndex, restoredItems.length - 1),
          answers: savedSession.answers,
          flaggedIds: savedSession.flaggedIds,
          isSubmitted: savedSession.isSubmitted,
          remainingSeconds: savedSession.remainingSeconds,
          resumed: Object.keys(savedSession.answers).length > 0 || savedSession.currentIndex > 0,
        };
      }
    }
    return {
      items: buildFreshItems(config.questions, true),
      shuffleQuestionOrder: true,
      currentIndex: 0,
      answers: {} as Record<string, string>,
      flaggedIds: [] as string[],
      isSubmitted: false,
      remainingSeconds: initialSeconds,
      resumed: false,
    };
  });

  const [items, setItems] = useState<ShuffledQuestionItem[]>(initialBundle.items);
  const [shuffleQuestionOrder, setShuffleQuestionOrder] = useState(
    initialBundle.shuffleQuestionOrder
  );
  const [currentIndex, setCurrentIndex] = useState(initialBundle.currentIndex);
  const [answers, setAnswers] = useState<Record<string, string>>(initialBundle.answers);
  const [flaggedIds, setFlaggedIds] = useState<string[]>(initialBundle.flaggedIds);
  const [isSubmitted, setIsSubmitted] = useState(initialBundle.isSubmitted);
  const [showSubmitConfirm, setShowSubmitConfirm] = useState(false);
  const [reviewFilter, setReviewFilter] = useState<'all' | 'wrong' | 'flagged'>('all');
  const [remainingSeconds, setRemainingSeconds] = useState(initialBundle.remainingSeconds);

  const buildSnapshot = useCallback(
    (overrideRemaining?: number): SavedQuizSession => {
      const optionOrders: Record<string, string[]> = {};
      for (const it of items) {
        optionOrders[it.question.id] = it.shuffledOptions.map((o) => o.id);
      }
      return {
        sessionKey: config.sessionKey,
        title: config.title,
        mode: config.mode,
        historyMode: config.historyMode,
        durationMinutes: config.durationMinutes,
        allowOriginalOrderToggle: config.allowOriginalOrderToggle,
        shuffleQuestionOrder,
        questionIds: items.map((it) => it.question.id),
        optionOrders,
        currentIndex,
        answers,
        flaggedIds,
        isSubmitted,
        remainingSeconds: overrideRemaining ?? remainingSeconds,
        updatedAt: new Date().toISOString(),
      };
    },
    [
      items,
      config.sessionKey,
      config.title,
      config.mode,
      config.historyMode,
      config.durationMinutes,
      config.allowOriginalOrderToggle,
      shuffleQuestionOrder,
      currentIndex,
      answers,
      flaggedIds,
      isSubmitted,
      remainingSeconds,
    ]
  );

  const latestSnapshotRef = useRef<SavedQuizSession>(buildSnapshot());
  latestSnapshotRef.current = buildSnapshot();

  // Tự động lưu tiến độ phiên làm bài mỗi khi trả lời, chuyển câu, gắn cờ hoặc nộp bài
  useEffect(() => {
    if (items.length === 0) return;
    onSaveSession(buildSnapshot());
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [items, shuffleQuestionOrder, currentIndex, answers, flaggedIds, isSubmitted]);

  // Lưu định kỳ bộ đếm giờ thi thử & lưu ngay khi đóng/ẩn tab
  useEffect(() => {
    if (config.mode === 'exam' && !isSubmitted && remainingSeconds % 3 === 0) {
      onSaveSession(latestSnapshotRef.current);
    }
  }, [config.mode, isSubmitted, remainingSeconds, onSaveSession]);

  useEffect(() => {
    const flush = () => {
      if (items.length > 0) {
        onSaveSession(latestSnapshotRef.current);
      }
    };
    const onVisibility = () => {
      if (document.visibilityState === 'hidden') flush();
    };
    window.addEventListener('pagehide', flush);
    document.addEventListener('visibilitychange', onVisibility);
    return () => {
      window.removeEventListener('pagehide', flush);
      document.removeEventListener('visibilitychange', onVisibility);
    };
  }, [items.length, onSaveSession]);

  const handleRestartSession = useCallback(
    (nextShuffleOrder = shuffleQuestionOrder) => {
      const freshItems = buildFreshItems(config.questions, nextShuffleOrder);
      setShuffleQuestionOrder(nextShuffleOrder);
      setItems(freshItems);
      setCurrentIndex(0);
      setAnswers({});
      setFlaggedIds([]);
      setIsSubmitted(false);
      setShowSubmitConfirm(false);
      setReviewFilter('all');
      setRemainingSeconds(initialSeconds);

      const optionOrders: Record<string, string[]> = {};
      for (const it of freshItems) {
        optionOrders[it.question.id] = it.shuffledOptions.map((o) => o.id);
      }
      onSaveSession({
        sessionKey: config.sessionKey,
        title: config.title,
        mode: config.mode,
        historyMode: config.historyMode,
        durationMinutes: config.durationMinutes,
        allowOriginalOrderToggle: config.allowOriginalOrderToggle,
        shuffleQuestionOrder: nextShuffleOrder,
        questionIds: freshItems.map((it) => it.question.id),
        optionOrders,
        currentIndex: 0,
        answers: {},
        flaggedIds: [],
        isSubmitted: false,
        remainingSeconds: initialSeconds,
        updatedAt: new Date().toISOString(),
      });
    },
    [
      shuffleQuestionOrder,
      config,
      initialSeconds,
      onSaveSession,
    ]
  );

  const handleExitClick = useCallback(() => {
    if (config.mode === 'exam' && isSubmitted) {
      onClearSavedSession(config.sessionKey);
    } else if (items.length > 0) {
      onSaveSession(latestSnapshotRef.current);
    }
    onExit();
  }, [
    config.mode,
    config.sessionKey,
    isSubmitted,
    items.length,
    onClearSavedSession,
    onSaveSession,
    onExit,
  ]);

  const handleFinalizeExam = useCallback(() => {
    if (isSubmitted) return;
    setIsSubmitted(true);
    setShowSubmitConfirm(false);

    let correctCount = 0;
    for (const item of items) {
      const chosenId = answers[item.question.id];
      const isCorrect = chosenId === item.question.correctOptionId;
      if (isCorrect) correctCount += 1;
      if (chosenId) {
        onAnswerAttempt(item.question.id, chosenId, isCorrect);
      }
    }

    const total = items.length;
    const scoreScale10 =
      total > 0 ? Math.round((correctCount / total) * 1000) / 100 : 0;
    const spent = Math.max(1, initialSeconds - remainingSeconds);

    onCompleteExam({
      id: `exam_${Date.now()}`,
      mode: config.historyMode,
      title: config.title,
      totalQuestions: total,
      correctCount,
      scoreScale10,
      durationSeconds: spent,
      completedAt: new Date().toISOString(),
    });
  }, [
    isSubmitted,
    items,
    answers,
    initialSeconds,
    remainingSeconds,
    config.historyMode,
    config.title,
    onAnswerAttempt,
    onCompleteExam,
  ]);

  // Đồng hồ đếm ngược cho chế độ Thi thử KMA
  useEffect(() => {
    if (config.mode !== 'exam' || isSubmitted) return;
    const timer = window.setInterval(() => {
      setRemainingSeconds((prev) => {
        if (prev <= 1) {
          window.clearInterval(timer);
          return 0;
        }
        return prev - 1;
      });
    }, 1000);
    return () => window.clearInterval(timer);
  }, [config.mode, isSubmitted]);

  useEffect(() => {
    if (config.mode === 'exam' && !isSubmitted && remainingSeconds === 0) {
      handleFinalizeExam();
    }
  }, [config.mode, isSubmitted, remainingSeconds, handleFinalizeExam]);

  const activeItem = items[currentIndex];

  const handleSelectOption = useCallback(
    (optionId: string) => {
      if (!activeItem) return;
      const q = activeItem.question;

      if (config.mode === 'practice') {
        // Trong luyện tập, đã trả lời câu này rồi thì giữ nguyên để đọc giải thích
        if (answers[q.id]) return;
        setAnswers((prev) => ({ ...prev, [q.id]: optionId }));
        onAnswerAttempt(q.id, optionId, optionId === q.correctOptionId);
      } else if (!isSubmitted) {
        setAnswers((prev) => ({ ...prev, [q.id]: optionId }));
      }
    },
    [activeItem, config.mode, answers, isSubmitted, onAnswerAttempt]
  );

  const toggleFlag = useCallback((questionId: string) => {
    setFlaggedIds((prev) =>
      prev.includes(questionId)
        ? prev.filter((id) => id !== questionId)
        : [...prev, questionId]
    );
  }, []);

  // Phím tắt 1-4 chọn đáp án, Enter / -> câu sau, <- câu trước
  useEffect(() => {
    const onKeyDown = (e: KeyboardEvent) => {
      if (showSubmitConfirm) return;
      const target = e.target as HTMLElement | null;
      if (
        target &&
        (target.tagName === 'INPUT' ||
          target.tagName === 'TEXTAREA' ||
          target.isContentEditable)
      ) {
        return;
      }

      if (e.key >= '1' && e.key <= '4' && activeItem) {
        const idx = Number.parseInt(e.key, 10) - 1;
        const opt = activeItem.shuffledOptions[idx];
        if (opt) {
          e.preventDefault();
          handleSelectOption(opt.id);
        }
      } else if (e.key === 'ArrowRight' || e.key === 'Enter') {
        if (currentIndex < items.length - 1) {
          e.preventDefault();
          setCurrentIndex((i) => i + 1);
        }
      } else if (e.key === 'ArrowLeft') {
        if (currentIndex > 0) {
          e.preventDefault();
          setCurrentIndex((i) => i - 1);
        }
      }
    };
    window.addEventListener('keydown', onKeyDown);
    return () => window.removeEventListener('keydown', onKeyDown);
  }, [activeItem, currentIndex, items.length, handleSelectOption, showSubmitConfirm]);

  const summaryStats = useMemo(() => {
    let answered = 0;
    let correct = 0;
    let wrong = 0;
    for (const item of items) {
      const chosen = answers[item.question.id];
      if (chosen) {
        answered += 1;
        if (chosen === item.question.correctOptionId) {
          correct += 1;
        } else {
          wrong += 1;
        }
      }
    }
    const total = items.length;
    const scoreScale10 =
      total > 0 ? Math.round((correct / total) * 1000) / 100 : 0;
    return { answered, correct, wrong, total, scoreScale10 };
  }, [items, answers]);

  if (items.length === 0 || !activeItem) {
    return (
      <div className="mx-auto max-w-2xl rounded-2xl border border-stone-200 bg-white p-8 text-center shadow-sm dark:border-stone-800 dark:bg-stone-900">
        <AlertCircle className="mx-auto mb-3 h-10 w-10 text-amber-500" />
        <h3 className="text-lg font-bold text-stone-900 dark:text-stone-100">
          Không có câu hỏi phù hợp trong bộ lọc này
        </h3>
        <p className="mt-1.5 text-sm text-stone-500 dark:text-stone-400">
          Hãy chọn chương khác, bộ đề khác hoặc chờ dữ liệu câu hỏi được cập nhật.
        </p>
        <button
          type="button"
          onClick={onExit}
          className="mt-5 inline-flex items-center gap-2 rounded-xl bg-crimson-700 px-4 py-2 text-sm font-semibold text-white hover:bg-crimson-800"
        >
          <ArrowLeft className="h-4 w-4" />
          Quay lại chọn chế độ
        </button>
      </div>
    );
  }

  const q = activeItem.question;
  const selectedId = answers[q.id];
  const isRevealed = config.mode === 'practice' ? Boolean(selectedId) : isSubmitted;
  const isStarred = starredIds.includes(q.id);
  const isFlagged = flaggedIds.includes(q.id);

  const visibleReviewItems = items
    .map((item, idx) => ({ item, idx }))
    .filter(({ item }) => {
      if (!isSubmitted || reviewFilter === 'all') return true;
      if (reviewFilter === 'flagged') return flaggedIds.includes(item.question.id);
      if (reviewFilter === 'wrong') {
        const chosen = answers[item.question.id];
        return chosen !== item.question.correctOptionId;
      }
      return true;
    });

  return (
    <div className="space-y-4">
      {/* Top Bar */}
      <div className="flex flex-wrap items-center justify-between gap-3 rounded-2xl border border-stone-200 bg-white px-4 py-3 shadow-sm dark:border-stone-800 dark:bg-stone-900">
        <div className="flex items-center gap-3 min-w-0">
          <button
            type="button"
            onClick={handleExitClick}
            className="inline-flex items-center gap-1.5 rounded-lg border border-stone-200 px-2.5 py-1.5 text-xs font-semibold text-stone-700 hover:bg-stone-100 dark:border-stone-700 dark:text-stone-200 dark:hover:bg-stone-800"
          >
            <ArrowLeft className="h-4 w-4" />
            Thoát
          </button>
          <div className="min-w-0">
            <h2 className="truncate text-sm sm:text-base font-bold text-stone-900 dark:text-stone-100">
              {config.title}
            </h2>
            <div className="flex flex-wrap items-center gap-2 text-xs text-stone-500 dark:text-stone-400">
              <span>
                Câu <strong>{currentIndex + 1}</strong>/{items.length}
              </span>
              <span>•</span>
              <span>
                Đã làm: <strong>{summaryStats.answered}</strong>/{items.length}
              </span>
              {config.mode === 'practice' && summaryStats.answered > 0 && (
                <>
                  <span>•</span>
                  <span className="text-emerald-600 dark:text-emerald-400 font-medium">
                    Đúng {summaryStats.correct}/{summaryStats.answered}
                  </span>
                </>
              )}
              <span className="hidden md:inline text-stone-400 dark:text-stone-500">
                • Tự động lưu tiến độ
              </span>
            </div>
          </div>
        </div>

        <div className="flex flex-wrap items-center gap-2">
          {config.allowOriginalOrderToggle && !isSubmitted && (
            <button
              type="button"
              onClick={() => handleRestartSession(!shuffleQuestionOrder)}
              className={`inline-flex items-center gap-1.5 rounded-lg border px-2.5 py-1.5 text-xs font-medium transition ${
                shuffleQuestionOrder
                  ? 'border-crimson-200 bg-crimson-50 text-crimson-700 dark:border-crimson-800 dark:bg-crimson-950/50 dark:text-crimson-300'
                  : 'border-stone-200 bg-white text-stone-600 dark:border-stone-700 dark:bg-stone-800 dark:text-stone-300'
              }`}
              title="Đảo thứ tự câu hỏi (4 đáp án A/B/C/D luôn được xáo trộn)"
            >
              <Shuffle className="h-3.5 w-3.5" />
              {shuffleQuestionOrder ? 'Đang xáo câu' : 'Thứ tự đề gốc'}
            </button>
          )}

          <button
            type="button"
            onClick={() => handleRestartSession()}
            className="inline-flex items-center gap-1.5 rounded-lg border border-stone-200 bg-white px-2.5 py-1.5 text-xs font-medium text-stone-700 hover:bg-stone-50 dark:border-stone-700 dark:bg-stone-800 dark:text-stone-200 dark:hover:bg-stone-700"
            title="Làm lượt mới & xáo lại toàn bộ câu và đáp án"
          >
            <RotateCcw className="h-3.5 w-3.5" />
            <span className="hidden sm:inline">Xáo & làm lại</span>
          </button>

          {config.mode === 'exam' && !isSubmitted && (
            <>
              <div
                className={`inline-flex items-center gap-1.5 rounded-lg px-3 py-1.5 font-mono text-sm font-bold ${
                  remainingSeconds <= 300
                    ? 'bg-red-100 text-red-700 animate-pulse dark:bg-red-950 dark:text-red-300'
                    : 'bg-paper-100 text-stone-800 dark:bg-stone-800 dark:text-stone-100'
                }`}
              >
                <Clock className="h-4 w-4" />
                {formatTime(remainingSeconds)}
              </div>
              <button
                type="button"
                onClick={() => setShowSubmitConfirm(true)}
                className="inline-flex items-center gap-1.5 rounded-lg bg-crimson-700 px-3.5 py-1.5 text-xs sm:text-sm font-semibold text-white shadow-sm hover:bg-crimson-800"
              >
                <Send className="h-3.5 w-3.5" />
                Nộp bài
              </button>
            </>
          )}
        </div>
      </div>

      {/* Kết quả Thi thử sau khi nộp bài */}
      {config.mode === 'exam' && isSubmitted && (
        <div className="rounded-2xl border border-crimson-200 bg-gradient-to-r from-crimson-50 via-paper-50 to-amber-50 p-5 shadow-sm dark:border-crimson-900/60 dark:from-crimson-950/40 dark:via-stone-900 dark:to-stone-900">
          <div className="flex flex-wrap items-center justify-between gap-4">
            <div>
              <div className="text-xs font-semibold uppercase tracking-wider text-crimson-700 dark:text-crimson-400">
                Kết quả phòng thi thử KMA
              </div>
              <div className="mt-1 flex items-baseline gap-3">
                <span className="text-3xl font-extrabold text-crimson-800 dark:text-crimson-200">
                  {summaryStats.scoreScale10.toFixed(2)} / 10
                </span>
                <span className="text-sm font-medium text-stone-700 dark:text-stone-300">
                  Đúng <strong>{summaryStats.correct}</strong>/{summaryStats.total} câu (
                  {summaryStats.total > 0
                    ? Math.round((summaryStats.correct / summaryStats.total) * 100)
                    : 0}
                  %)
                </span>
              </div>
            </div>

            <div className="flex flex-wrap items-center gap-2">
              {(['all', 'wrong', 'flagged'] as const).map((f) => (
                <button
                  key={f}
                  type="button"
                  onClick={() => {
                    setReviewFilter(f);
                    const firstMatch = items.findIndex((it) => {
                      if (f === 'all') return true;
                      if (f === 'flagged') return flaggedIds.includes(it.question.id);
                      return answers[it.question.id] !== it.question.correctOptionId;
                    });
                    if (firstMatch >= 0) setCurrentIndex(firstMatch);
                  }}
                  className={`rounded-lg px-3 py-1.5 text-xs font-semibold transition ${
                    reviewFilter === f
                      ? 'bg-crimson-700 text-white'
                      : 'bg-white text-stone-700 border border-stone-200 hover:bg-stone-50 dark:bg-stone-800 dark:text-stone-200 dark:border-stone-700'
                  }`}
                >
                  {f === 'all'
                    ? `Tất cả (${items.length})`
                    : f === 'wrong'
                      ? `Câu sai / bỏ trống (${items.length - summaryStats.correct})`
                      : `Đã gắn cờ (${flaggedIds.length})`}
                </button>
              ))}
            </div>
          </div>
        </div>
      )}

      {/* Main Split Layout: Question Card + KMA Question Palette */}
      <div className="grid grid-cols-1 gap-4 lg:grid-cols-12">
        {/* Question Card */}
        <div className="lg:col-span-8 xl:col-span-9 space-y-4">
          <div className="rounded-2xl border border-stone-200 bg-white p-5 sm:p-6 shadow-sm dark:border-stone-800 dark:bg-stone-900">
            {/* Meta row */}
            <div className="mb-4 flex flex-wrap items-center justify-between gap-2">
              <div className="flex flex-wrap items-center gap-1.5">
                <span className="rounded-lg bg-crimson-100 px-2.5 py-1 text-xs font-bold text-crimson-800 dark:bg-crimson-950 dark:text-crimson-300">
                  Câu {currentIndex + 1}
                </span>
                <span className="rounded-lg bg-stone-100 px-2.5 py-1 text-xs font-medium text-stone-700 dark:bg-stone-800 dark:text-stone-300">
                  {q.chapterTitle}
                </span>
                {q.congressTags.map((tag) => (
                  <span
                    key={tag}
                    className="rounded-lg bg-amber-100 px-2 py-0.5 text-xs font-semibold text-amber-800 dark:bg-amber-950/60 dark:text-amber-300"
                  >
                    {tag}
                  </span>
                ))}
                {q.examSources.slice(0, 2).map((src) => (
                  <span
                    key={`${src.examId}-${src.originalNumber}`}
                    className="rounded-lg border border-stone-200 px-2 py-0.5 text-[11px] text-stone-500 dark:border-stone-700 dark:text-stone-400"
                  >
                    {src.examName} #{src.originalNumber}
                  </span>
                ))}
              </div>

              <div className="flex items-center gap-1.5">
                <button
                  type="button"
                  onClick={() => toggleFlag(q.id)}
                  className={`inline-flex items-center gap-1 rounded-lg border px-2.5 py-1 text-xs font-medium transition ${
                    isFlagged
                      ? 'border-amber-400 bg-amber-50 text-amber-700 dark:border-amber-700 dark:bg-amber-950/50 dark:text-amber-300'
                      : 'border-stone-200 text-stone-600 hover:bg-stone-50 dark:border-stone-700 dark:text-stone-300 dark:hover:bg-stone-800'
                  }`}
                  title="Gắn cờ xem lại"
                >
                  <Flag className="h-3.5 w-3.5" />
                  <span className="hidden sm:inline">{isFlagged ? 'Đã gắn cờ' : 'Gắn cờ'}</span>
                </button>

                <button
                  type="button"
                  onClick={() => onToggleStar(q.id)}
                  className={`inline-flex items-center gap-1 rounded-lg border px-2.5 py-1 text-xs font-medium transition ${
                    isStarred
                      ? 'border-yellow-400 bg-yellow-50 text-yellow-700 dark:border-yellow-700 dark:bg-yellow-950/50 dark:text-yellow-300'
                      : 'border-stone-200 text-stone-600 hover:bg-stone-50 dark:border-stone-700 dark:text-stone-300 dark:hover:bg-stone-800'
                  }`}
                  title="Đánh dấu sao để ôn lại"
                >
                  <Star className={`h-3.5 w-3.5 ${isStarred ? 'fill-current' : ''}`} />
                  <span className="hidden sm:inline">{isStarred ? 'Đã lưu sao' : 'Lưu sao'}</span>
                </button>
              </div>
            </div>

            {/* Question text */}
            <h3 className="text-base sm:text-lg font-semibold leading-relaxed text-stone-900 dark:text-stone-100">
              {q.question}
            </h3>

            {/* 4 Shuffled Options */}
            <div className="mt-5 space-y-2.5">
              {activeItem.shuffledOptions.map((opt, idx) => {
                const label = OPTION_DISPLAY_LABELS[idx] ?? String(idx + 1);
                const isSelected = selectedId === opt.id;
                const isCorrectOption = opt.id === q.correctOptionId;

                let cardClass =
                  'border-stone-200 bg-paper-50/60 hover:border-crimson-300 hover:bg-crimson-50/40 dark:border-stone-700 dark:bg-stone-800/40 dark:hover:border-crimson-700';
                let badgeClass =
                  'bg-white text-stone-700 border-stone-300 dark:bg-stone-800 dark:text-stone-200 dark:border-stone-600';

                if (isRevealed) {
                  if (isCorrectOption) {
                    cardClass =
                      'border-emerald-500 bg-emerald-50 dark:border-emerald-600 dark:bg-emerald-950/40';
                    badgeClass = 'bg-emerald-600 text-white border-emerald-600';
                  } else if (isSelected && !isCorrectOption) {
                    cardClass =
                      'border-red-500 bg-red-50 dark:border-red-600 dark:bg-red-950/40';
                    badgeClass = 'bg-red-600 text-white border-red-600';
                  } else {
                    cardClass =
                      'border-stone-200 bg-stone-50/50 opacity-75 dark:border-stone-800 dark:bg-stone-900/40';
                  }
                } else if (isSelected) {
                  cardClass =
                    'border-crimson-600 bg-crimson-50/70 ring-1 ring-crimson-500 dark:border-crimson-500 dark:bg-crimson-950/40';
                  badgeClass = 'bg-crimson-700 text-white border-crimson-700';
                }

                return (
                  <button
                    key={opt.id}
                    type="button"
                    disabled={config.mode === 'practice' ? Boolean(selectedId) : isSubmitted}
                    onClick={() => handleSelectOption(opt.id)}
                    className={`flex w-full items-start gap-3 rounded-xl border p-3.5 text-left transition ${cardClass}`}
                  >
                    <span
                      className={`mt-0.5 flex h-7 w-7 shrink-0 items-center justify-center rounded-lg border text-xs font-bold ${badgeClass}`}
                    >
                      {label}
                    </span>
                    <span className="flex-1 text-sm sm:text-base leading-relaxed text-stone-900 dark:text-stone-100">
                      {opt.text}
                    </span>
                    {isRevealed && isCorrectOption && (
                      <CheckCircle2 className="mt-1 h-5 w-5 shrink-0 text-emerald-600 dark:text-emerald-400" />
                    )}
                    {isRevealed && isSelected && !isCorrectOption && (
                      <XCircle className="mt-1 h-5 w-5 shrink-0 text-red-600 dark:text-red-400" />
                    )}
                  </button>
                );
              })}
            </div>

            {/* Explanation + Citation Box */}
            {isRevealed && (
              <CitationBox
                explanation={q.explanation}
                correctionNote={q.correctionNote}
                chapterSection={q.citation.chapterSection}
                printedPage={q.citation.printedPage}
                pageImages={q.citation.pageImages}
                quote={q.citation.verbatimQuote}
                status={q.citation.status}
                note={q.citation.note}
                onOpenTextbook={onOpenTextbook}
              />
            )}

            {/* Navigation Footer */}
            <div className="mt-6 flex flex-wrap items-center justify-between gap-3 border-t border-stone-200 pt-4 dark:border-stone-800">
              <div className="hidden sm:flex items-center gap-1.5 text-xs text-stone-400 dark:text-stone-500">
                <Keyboard className="h-3.5 w-3.5" />
                <span>Phím 1–4 chọn đáp án • Enter / → câu tiếp • ← câu trước</span>
              </div>
              <div className="flex w-full sm:w-auto items-center justify-between sm:justify-end gap-2">
                <button
                  type="button"
                  disabled={currentIndex === 0}
                  onClick={() => setCurrentIndex((i) => Math.max(0, i - 1))}
                  className="inline-flex items-center gap-1.5 rounded-xl border border-stone-200 bg-white px-4 py-2 text-sm font-medium text-stone-700 hover:bg-stone-50 disabled:opacity-40 dark:border-stone-700 dark:bg-stone-800 dark:text-stone-200 dark:hover:bg-stone-700"
                >
                  <ArrowLeft className="h-4 w-4" />
                  Câu trước
                </button>
                <button
                  type="button"
                  disabled={currentIndex >= items.length - 1}
                  onClick={() => setCurrentIndex((i) => Math.min(items.length - 1, i + 1))}
                  className="inline-flex items-center gap-1.5 rounded-xl bg-crimson-700 px-4 py-2 text-sm font-semibold text-white hover:bg-crimson-800 disabled:opacity-40"
                >
                  Câu tiếp
                  <ArrowRight className="h-4 w-4" />
                </button>
              </div>
            </div>
          </div>
        </div>

        {/* KMA Question Grid Palette */}
        <aside className="lg:col-span-4 xl:col-span-3">
          <div className="sticky top-20 rounded-2xl border border-stone-200 bg-white p-4 shadow-sm dark:border-stone-800 dark:bg-stone-900">
            <div className="mb-3 flex items-center justify-between">
              <h4 className="text-xs font-bold uppercase tracking-wider text-stone-600 dark:text-stone-300">
                Bảng câu hỏi ({items.length})
              </h4>
              <span className="text-xs text-stone-500 dark:text-stone-400">
                {summaryStats.answered}/{items.length} đã chọn
              </span>
            </div>

            <div className="grid max-h-[54vh] grid-cols-5 sm:grid-cols-8 lg:grid-cols-5 gap-1.5 overflow-y-auto pr-1">
              {visibleReviewItems.map(({ item, idx }) => {
                const chosen = answers[item.question.id];
                const isCurrent = idx === currentIndex;
                const flagged = flaggedIds.includes(item.question.id);
                const revealed = config.mode === 'practice' ? Boolean(chosen) : isSubmitted;

                let btnStyle =
                  'border-stone-200 bg-paper-50 text-stone-700 hover:border-crimson-400 dark:border-stone-700 dark:bg-stone-800 dark:text-stone-300';

                if (revealed) {
                  if (chosen === item.question.correctOptionId) {
                    btnStyle =
                      'border-emerald-500 bg-emerald-100 text-emerald-900 dark:border-emerald-700 dark:bg-emerald-950/70 dark:text-emerald-200';
                  } else if (chosen) {
                    btnStyle =
                      'border-red-500 bg-red-100 text-red-900 dark:border-red-700 dark:bg-red-950/70 dark:text-red-200';
                  }
                } else if (chosen) {
                  btnStyle =
                    'border-crimson-600 bg-crimson-700 text-white dark:border-crimson-500 dark:bg-crimson-700';
                }

                return (
                  <button
                    key={item.question.id}
                    type="button"
                    onClick={() => setCurrentIndex(idx)}
                    className={`relative flex h-9 items-center justify-center rounded-lg border text-xs font-bold transition ${btnStyle} ${
                      isCurrent ? 'ring-2 ring-amber-400 ring-offset-1 dark:ring-offset-stone-900' : ''
                    }`}
                  >
                    {idx + 1}
                    {flagged && (
                      <span className="absolute -right-0.5 -top-0.5 h-2.5 w-2.5 rounded-full bg-amber-500 ring-2 ring-white dark:ring-stone-900" />
                    )}
                  </button>
                );
              })}
            </div>

            <div className="mt-4 flex flex-wrap gap-3 border-t border-stone-200 pt-3 text-[11px] text-stone-500 dark:border-stone-800 dark:text-stone-400">
              <span className="inline-flex items-center gap-1">
                <span className="h-2.5 w-2.5 rounded-sm bg-crimson-700" /> Đã chọn
              </span>
              <span className="inline-flex items-center gap-1">
                <span className="h-2.5 w-2.5 rounded-full bg-amber-500" /> Gắn cờ
              </span>
              <span className="inline-flex items-center gap-1">
                <span className="h-2.5 w-2.5 rounded-sm bg-emerald-500" /> Đúng
              </span>
              <span className="inline-flex items-center gap-1">
                <span className="h-2.5 w-2.5 rounded-sm bg-red-500" /> Sai
              </span>
            </div>
          </div>
        </aside>
      </div>

      {/* Confirm Submit Modal */}
      {showSubmitConfirm && (
        <div
          className="fixed inset-0 z-50 flex items-center justify-center bg-stone-950/70 p-4 backdrop-blur-sm"
          role="dialog"
          aria-modal="true"
        >
          <div className="w-full max-w-md rounded-2xl border border-stone-200 bg-white p-6 shadow-2xl dark:border-stone-700 dark:bg-stone-900">
            <h3 className="text-lg font-bold text-stone-900 dark:text-stone-100">
              Xác nhận nộp bài thi thử?
            </h3>
            <div className="mt-3 space-y-1.5 text-sm text-stone-600 dark:text-stone-300">
              <p>
                • Đã trả lời: <strong>{summaryStats.answered}</strong> / {items.length} câu
              </p>
              <p>
                • Chưa trả lời: <strong>{items.length - summaryStats.answered}</strong> câu
              </p>
              <p>
                • Đang gắn cờ xem lại: <strong>{flaggedIds.length}</strong> câu
              </p>
            </div>
            <div className="mt-5 flex justify-end gap-2">
              <button
                type="button"
                onClick={() => setShowSubmitConfirm(false)}
                className="rounded-xl border border-stone-200 px-4 py-2 text-sm font-medium text-stone-700 hover:bg-stone-50 dark:border-stone-700 dark:text-stone-200 dark:hover:bg-stone-800"
              >
                Làm tiếp
              </button>
              <button
                type="button"
                onClick={handleFinalizeExam}
                className="rounded-xl bg-crimson-700 px-4 py-2 text-sm font-semibold text-white hover:bg-crimson-800"
              >
                Chấm điểm ngay
              </button>
            </div>
          </div>
        </div>
      )}
    </div>
  );
};
