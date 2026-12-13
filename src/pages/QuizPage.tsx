import React, { useEffect, useMemo, useState } from 'react';
import {
  AlertCircle,
  BookOpen,
  Clock,
  FileCheck2,
  Flame,
  Play,
  RotateCcw,
  Star,
  Timer,
} from 'lucide-react';
import type {
  ChapterId,
  CongressTag,
  ExamSessionRecord,
  ExamSet,
  Question,
  UserStudyProgress,
} from '../types/schema';
import { ALL_CONGRESS_TAGS, CHAPTER_META } from '../utils/constants';
import { fisherYatesShuffle } from '../utils/shuffle';
import { QuizEngine, type QuizSessionConfig } from '../components/QuizEngine';

export interface QuizPresetLaunch {
  type: 'exam-sim-40' | 'congress-all' | 'congress-single' | 'exam-set' | 'wrong' | 'question-id';
  congressTag?: CongressTag;
  examSetId?: string;
  questionId?: string;
}

interface QuizPageProps {
  questions: Question[];
  examSets: ExamSet[];
  progress: UserStudyProgress;
  presetLaunch: QuizPresetLaunch | null;
  onClearPreset: () => void;
  onToggleStar: (questionId: string) => void;
  onAnswerAttempt: (questionId: string, selectedOptionId: string, isCorrect: boolean) => void;
  onCompleteExam: (record: ExamSessionRecord) => void;
  onOpenTextbook: (payload: {
    chapterSection: string;
    printedPage: string;
    pageImages: string[];
    quote: string;
  }) => void;
}

export const QuizPage: React.FC<QuizPageProps> = ({
  questions,
  examSets,
  progress,
  presetLaunch,
  onClearPreset,
  onToggleStar,
  onAnswerAttempt,
  onCompleteExam,
  onOpenTextbook,
}) => {
  const [activeSession, setActiveSession] = useState<QuizSessionConfig | null>(null);
  const [selectedCongressTags, setSelectedCongressTags] = useState<CongressTag[]>([]);
  const [examCount, setExamCount] = useState<40 | 50>(40);
  const [examMinutes, setExamMinutes] = useState<number>(45);

  const wrongQuestions = useMemo(
    () =>
      questions.filter((q) => {
        const st = progress.questionStats[q.id];
        return st && !st.lastIsCorrect;
      }),
    [questions, progress.questionStats]
  );

  const starredQuestions = useMemo(
    () => questions.filter((q) => progress.starredQuestionIds.includes(q.id)),
    [questions, progress.starredQuestionIds]
  );

  const congressQuestions = useMemo(
    () => questions.filter((q) => q.congressTags.length > 0),
    [questions]
  );

  const startExamSimulator = (count: 40 | 50, minutes: number) => {
    const picked = fisherYatesShuffle(questions).slice(0, Math.min(count, questions.length));
    setActiveSession({
      title: `Phòng thi thử KMA (${picked.length} câu - ${minutes} phút)`,
      mode: 'exam',
      historyMode: 'thi-thu-kma',
      durationMinutes: minutes,
      questions: picked,
      allowOriginalOrderToggle: false,
    });
  };

  // Xử lý khi nhảy thẳng từ Dashboard / Congresses / GlobalSearch
  useEffect(() => {
    if (!presetLaunch || questions.length === 0) return;

    if (presetLaunch.type === 'exam-sim-40') {
      startExamSimulator(40, 45);
    } else if (presetLaunch.type === 'congress-all') {
      setActiveSession({
        title: 'Chuyên đề 13 kỳ Đại hội Đảng (~70% trọng tâm thi)',
        mode: 'practice',
        historyMode: 'chuyen-de-dai-hoi',
        questions: congressQuestions,
        allowOriginalOrderToggle: false,
      });
    } else if (presetLaunch.type === 'congress-single' && presetLaunch.congressTag) {
      const tag = presetLaunch.congressTag;
      const filtered = questions.filter((q) => q.congressTags.includes(tag));
      setActiveSession({
        title: `Luyện trắc nghiệm chuyên đề ${tag}`,
        mode: 'practice',
        historyMode: 'chuyen-de-dai-hoi',
        questions: filtered,
        allowOriginalOrderToggle: false,
      });
    } else if (presetLaunch.type === 'exam-set' && presetLaunch.examSetId) {
      const found = examSets.find((s) => s.id === presetLaunch.examSetId);
      if (found) {
        const qMap = new Map(questions.map((q) => [q.id, q]));
        const list = found.questionIds
          .map((id) => qMap.get(id))
          .filter((q): q is Question => Boolean(q));
        setActiveSession({
          title: found.title,
          mode: 'practice',
          historyMode: 'de-goc',
          questions: list,
          allowOriginalOrderToggle: true,
        });
      }
    } else if (presetLaunch.type === 'wrong') {
      setActiveSession({
        title: 'Ôn lại các câu từng làm sai',
        mode: 'practice',
        historyMode: 'chuong',
        questions: wrongQuestions,
        allowOriginalOrderToggle: false,
      });
    } else if (presetLaunch.type === 'question-id' && presetLaunch.questionId) {
      const target = questions.find((q) => q.id === presetLaunch.questionId);
      if (target) {
        setActiveSession({
          title: `Tra cứu câu ${target.id}`,
          mode: 'practice',
          historyMode: 'chuong',
          questions: [target],
          allowOriginalOrderToggle: false,
        });
      }
    }
    onClearPreset();
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [presetLaunch, questions]);

  if (activeSession) {
    return (
      <QuizEngine
        config={activeSession}
        starredIds={progress.starredQuestionIds}
        onToggleStar={onToggleStar}
        onAnswerAttempt={onAnswerAttempt}
        onCompleteExam={onCompleteExam}
        onExit={() => setActiveSession(null)}
        onOpenTextbook={onOpenTextbook}
      />
    );
  }

  const toggleCongressFilter = (tag: CongressTag) => {
    setSelectedCongressTags((prev) =>
      prev.includes(tag) ? prev.filter((t) => t !== tag) : [...prev, tag]
    );
  };

  const selectedCongressQuestions =
    selectedCongressTags.length === 0
      ? congressQuestions
      : questions.filter((q) => q.congressTags.some((t) => selectedCongressTags.includes(t)));

  return (
    <div className="space-y-6">
      {/* Banner Thi thử KMA */}
      <section className="rounded-2xl border border-crimson-200 bg-gradient-to-br from-crimson-800 via-crimson-900 to-stone-900 p-6 text-white shadow-md">
        <div className="flex flex-col gap-5 lg:flex-row lg:items-center lg:justify-between">
          <div className="max-w-2xl">
            <div className="inline-flex items-center gap-1.5 rounded-full bg-amber-400/20 px-3 py-1 text-xs font-semibold text-amber-300">
              <Timer className="h-3.5 w-3.5" />
              Mô phỏng phần mềm thi máy KMA
            </div>
            <h1 className="mt-2.5 text-xl sm:text-2xl font-bold">
              Phòng Thi Thử Trắc Nghiệm Chuẩn KMA
            </h1>
            <p className="mt-1.5 text-sm text-crimson-100/90">
              Tự động rút ngẫu nhiên bộ câu hỏi bằng thuật toán Fisher-Yates, xáo trộn 100% vị trí A/B/C/D, có bảng số câu, gắn cờ xem lại, đồng hồ đếm ngược và giải thích kèm trang Giáo trình 2021 sau khi nộp.
            </p>
          </div>

          <div className="flex flex-col gap-3 rounded-xl bg-white/10 p-4 backdrop-blur-sm sm:min-w-[320px]">
            <div className="grid grid-cols-2 gap-2 text-xs">
              <button
                type="button"
                onClick={() => {
                  setExamCount(40);
                  if (examMinutes === 60) setExamMinutes(45);
                }}
                className={`rounded-lg px-3 py-2 font-semibold transition ${
                  examCount === 40
                    ? 'bg-amber-400 text-stone-950'
                    : 'bg-white/10 text-white hover:bg-white/20'
                }`}
              >
                40 câu (chuẩn KMA)
              </button>
              <button
                type="button"
                onClick={() => {
                  setExamCount(50);
                  if (examMinutes === 30) setExamMinutes(45);
                }}
                className={`rounded-lg px-3 py-2 font-semibold transition ${
                  examCount === 50
                    ? 'bg-amber-400 text-stone-950'
                    : 'bg-white/10 text-white hover:bg-white/20'
                }`}
              >
                50 câu (mở rộng)
              </button>
            </div>

            <div className="flex items-center gap-2 text-xs">
              <Clock className="h-4 w-4 text-amber-300 shrink-0" />
              <span>Thời gian:</span>
              <div className="flex flex-1 gap-1.5">
                {(examCount === 40 ? [30, 45] : [45, 60]).map((mins) => (
                  <button
                    key={mins}
                    type="button"
                    onClick={() => setExamMinutes(mins)}
                    className={`flex-1 rounded-lg py-1.5 font-semibold transition ${
                      examMinutes === mins
                        ? 'bg-white text-crimson-900'
                        : 'bg-white/10 text-white hover:bg-white/20'
                    }`}
                  >
                    {mins} phút
                  </button>
                ))}
              </div>
            </div>

            <button
              type="button"
              disabled={questions.length === 0}
              onClick={() => startExamSimulator(examCount, examMinutes)}
              className="flex w-full items-center justify-center gap-2 rounded-xl bg-amber-400 px-4 py-2.5 text-sm font-bold text-stone-950 shadow transition hover:bg-amber-300 disabled:opacity-50"
            >
              <Play className="h-4 w-4 fill-current" />
              Bắt đầu thi thử ngay
            </button>
          </div>
        </div>
      </section>

      {/* Ôn câu sai & Câu đánh dấu sao */}
      <section className="grid grid-cols-1 gap-4 sm:grid-cols-3">
        <button
          type="button"
          disabled={questions.length === 0}
          onClick={() =>
            setActiveSession({
              title: `Luyện toàn bộ ngân hàng (${questions.length} câu)`,
              mode: 'practice',
              historyMode: 'chuong',
              questions,
              allowOriginalOrderToggle: false,
            })
          }
          className="flex items-center justify-between rounded-2xl border border-stone-200 bg-white p-4 text-left shadow-sm transition hover:border-crimson-300 dark:border-stone-800 dark:bg-stone-900 dark:hover:border-crimson-700 disabled:opacity-50"
        >
          <div>
            <div className="text-sm font-bold text-stone-900 dark:text-stone-100">
              Tất cả ngân hàng câu hỏi
            </div>
            <div className="mt-0.5 text-xs text-stone-500 dark:text-stone-400">
              {questions.length} câu đã chuẩn hóa & trích dẫn
            </div>
          </div>
          <BookOpen className="h-6 w-6 text-crimson-600 dark:text-crimson-400" />
        </button>

        <button
          type="button"
          disabled={wrongQuestions.length === 0}
          onClick={() =>
            setActiveSession({
              title: `Làm lại câu sai (${wrongQuestions.length} câu)`,
              mode: 'practice',
              historyMode: 'chuong',
              questions: wrongQuestions,
              allowOriginalOrderToggle: false,
            })
          }
          className="flex items-center justify-between rounded-2xl border border-stone-200 bg-white p-4 text-left shadow-sm transition hover:border-red-300 dark:border-stone-800 dark:bg-stone-900 dark:hover:border-red-700 disabled:opacity-50"
        >
          <div>
            <div className="text-sm font-bold text-stone-900 dark:text-stone-100">
              Làm lại câu sai
            </div>
            <div className="mt-0.5 text-xs text-red-600 dark:text-red-400 font-medium">
              {wrongQuestions.length} câu cần củng cố ngay
            </div>
          </div>
          <RotateCcw className="h-6 w-6 text-red-600 dark:text-red-400" />
        </button>

        <button
          type="button"
          disabled={starredQuestions.length === 0}
          onClick={() =>
            setActiveSession({
              title: `Câu đã đánh dấu sao (${starredQuestions.length} câu)`,
              mode: 'practice',
              historyMode: 'chuong',
              questions: starredQuestions,
              allowOriginalOrderToggle: false,
            })
          }
          className="flex items-center justify-between rounded-2xl border border-stone-200 bg-white p-4 text-left shadow-sm transition hover:border-amber-300 dark:border-stone-800 dark:bg-stone-900 dark:hover:border-amber-700 disabled:opacity-50"
        >
          <div>
            <div className="text-sm font-bold text-stone-900 dark:text-stone-100">
              Câu đánh dấu sao
            </div>
            <div className="mt-0.5 text-xs text-amber-600 dark:text-amber-400 font-medium">
              {starredQuestions.length} câu đã lưu
            </div>
          </div>
          <Star className="h-6 w-6 text-amber-500" />
        </button>
      </section>

      {/* Luyện theo Chương */}
      <section className="space-y-3">
        <h2 className="text-base font-bold text-stone-900 dark:text-stone-100">
          1. Luyện tập theo Chương (Giáo trình 2021)
        </h2>
        <div className="grid grid-cols-1 gap-3 sm:grid-cols-2 lg:grid-cols-4">
          {([0, 1, 2, 3] as ChapterId[]).map((chId) => {
            const meta = CHAPTER_META[chId];
            const chQuestions = questions.filter((q) => q.chapter === chId);
            const doneCount = chQuestions.filter((q) => progress.questionStats[q.id]).length;

            return (
              <div
                key={chId}
                className="flex flex-col justify-between rounded-2xl border border-stone-200 bg-white p-4 shadow-sm dark:border-stone-800 dark:bg-stone-900"
              >
                <div>
                  <div className="flex items-center justify-between text-xs font-semibold text-crimson-700 dark:text-crimson-400">
                    <span>{meta.shortTitle}</span>
                    <span>{meta.range}</span>
                  </div>
                  <h3 className="mt-1 text-sm font-bold text-stone-900 dark:text-stone-100">
                    {meta.title}
                  </h3>
                  <p className="mt-1 text-xs text-stone-500 dark:text-stone-400 line-clamp-2">
                    {meta.description}
                  </p>
                </div>

                <div className="mt-4 space-y-2">
                  <div className="flex items-center justify-between text-xs text-stone-600 dark:text-stone-300">
                    <span>{chQuestions.length} câu</span>
                    <span>Đã làm {doneCount}/{chQuestions.length}</span>
                  </div>
                  <button
                    type="button"
                    disabled={chQuestions.length === 0}
                    onClick={() =>
                      setActiveSession({
                        title: `Luyện ${meta.title}`,
                        mode: 'practice',
                        historyMode: 'chuong',
                        questions: chQuestions,
                        allowOriginalOrderToggle: false,
                      })
                    }
                    className="w-full rounded-xl bg-crimson-50 py-2 text-xs font-bold text-crimson-800 transition hover:bg-crimson-700 hover:text-white disabled:opacity-40 dark:bg-crimson-950/60 dark:text-crimson-200 dark:hover:bg-crimson-700"
                  >
                    Luyện chương này
                  </button>
                </div>
              </div>
            );
          })}
        </div>
      </section>

      {/* Chuyên đề 13 kỳ Đại hội (~70%) */}
      <section className="rounded-2xl border border-amber-200 bg-amber-50/40 p-5 dark:border-amber-900/50 dark:bg-amber-950/15">
        <div className="flex flex-wrap items-center justify-between gap-3">
          <div>
            <div className="inline-flex items-center gap-1.5 text-xs font-bold uppercase tracking-wider text-amber-700 dark:text-amber-400">
              <Flame className="h-4 w-4" />
              Trọng tâm ~70% đề thi KMA
            </div>
            <h2 className="mt-0.5 text-base font-bold text-stone-900 dark:text-stone-100">
              2. Luyện theo Chuyên đề 13 kỳ Đại hội Đảng (I → XIII)
            </h2>
          </div>

          <div className="flex items-center gap-2">
            {selectedCongressTags.length > 0 && (
              <button
                type="button"
                onClick={() => setSelectedCongressTags([])}
                className="rounded-lg px-2.5 py-1.5 text-xs font-medium text-stone-600 hover:bg-white dark:text-stone-300 dark:hover:bg-stone-800"
              >
                Bỏ chọn lọc ({selectedCongressTags.length})
              </button>
            )}
            <button
              type="button"
              disabled={selectedCongressQuestions.length === 0}
              onClick={() =>
                setActiveSession({
                  title:
                    selectedCongressTags.length === 0
                      ? `Chuyên đề Đại hội (Tất cả ${selectedCongressQuestions.length} câu)`
                      : `Chuyên đề Đại hội: ${selectedCongressTags.join(', ')}`,
                  mode: 'practice',
                  historyMode: 'chuyen-de-dai-hoi',
                  questions: selectedCongressQuestions,
                  allowOriginalOrderToggle: false,
                })
              }
              className="inline-flex items-center gap-1.5 rounded-xl bg-amber-500 px-4 py-2 text-xs sm:text-sm font-bold text-stone-950 shadow-sm hover:bg-amber-400 disabled:opacity-40"
            >
              <Play className="h-3.5 w-3.5 fill-current" />
              Luyện {selectedCongressQuestions.length} câu Đại hội
            </button>
          </div>
        </div>

        <div className="mt-4 flex flex-wrap gap-2">
          {ALL_CONGRESS_TAGS.map(({ tag, label, year }) => {
            const count = questions.filter((q) => q.congressTags.includes(tag)).length;
            const selected = selectedCongressTags.includes(tag);
            return (
              <button
                key={tag}
                type="button"
                onClick={() => toggleCongressFilter(tag)}
                className={`rounded-xl border px-3 py-1.5 text-xs font-semibold transition ${
                  selected
                    ? 'border-crimson-600 bg-crimson-700 text-white'
                    : 'border-stone-200 bg-white text-stone-700 hover:border-amber-400 dark:border-stone-700 dark:bg-stone-900 dark:text-stone-200'
                }`}
              >
                {label} ({year}) • <span className="opacity-80">{count}</span>
              </button>
            );
          })}
        </div>
      </section>

      {/* Bộ đề gốc KMA */}
      <section className="space-y-3">
        <h2 className="text-base font-bold text-stone-900 dark:text-stone-100">
          3. Luyện theo Đề thi gốc & Ngân hàng KMA
        </h2>

        {examSets.length === 0 ? (
          <div className="flex items-center gap-2 rounded-2xl border border-stone-200 bg-white p-5 text-sm text-stone-500 dark:border-stone-800 dark:bg-stone-900 dark:text-stone-400">
            <AlertCircle className="h-5 w-5 text-amber-500" />
            <span>Dữ liệu <code>exam_sets.json</code> chưa sẵn sàng.</span>
          </div>
        ) : (
          <div className="grid grid-cols-1 gap-3 md:grid-cols-2 lg:grid-cols-3">
            {examSets.map((set) => {
              const qMap = new Map(questions.map((q) => [q.id, q]));
              const setQuestions = set.questionIds
                .map((id) => qMap.get(id))
                .filter((q): q is Question => Boolean(q));

              return (
                <div
                  key={set.id}
                  className="flex flex-col justify-between rounded-2xl border border-stone-200 bg-white p-4 shadow-sm dark:border-stone-800 dark:bg-stone-900"
                >
                  <div>
                    <div className="flex flex-wrap items-center justify-between gap-2">
                      <span className="inline-flex items-center gap-1 rounded-lg bg-stone-100 px-2.5 py-0.5 text-xs font-bold text-stone-700 dark:bg-stone-800 dark:text-stone-200">
                        <FileCheck2 className="h-3.5 w-3.5 text-crimson-600" />
                        {set.shortName}
                      </span>
                      {set.badge && (
                        <span className="rounded-full bg-crimson-100 px-2.5 py-0.5 text-[11px] font-semibold text-crimson-800 dark:bg-crimson-950 dark:text-crimson-300">
                          {set.badge}
                        </span>
                      )}
                    </div>
                    <h3 className="mt-2 text-sm font-bold text-stone-900 dark:text-stone-100">
                      {set.title}
                    </h3>
                    <p className="mt-1 text-xs text-stone-500 dark:text-stone-400">
                      {set.description}
                    </p>
                  </div>

                  <div className="mt-4 flex items-center justify-between gap-2 border-t border-stone-100 pt-3 dark:border-stone-800">
                    <span className="text-xs font-medium text-stone-600 dark:text-stone-300">
                      {setQuestions.length} câu • {set.durationMinutes} phút
                    </span>
                    <div className="flex gap-1.5">
                      <button
                        type="button"
                        disabled={setQuestions.length === 0}
                        onClick={() =>
                          setActiveSession({
                            title: `${set.shortName} (Luyện tập)`,
                            mode: 'practice',
                            historyMode: 'de-goc',
                            questions: setQuestions,
                            allowOriginalOrderToggle: true,
                          })
                        }
                        className="rounded-lg border border-crimson-300 px-3 py-1.5 text-xs font-semibold text-crimson-700 hover:bg-crimson-50 disabled:opacity-40 dark:border-crimson-800 dark:text-crimson-300 dark:hover:bg-crimson-950/60"
                      >
                        Luyện tập
                      </button>
                      <button
                        type="button"
                        disabled={setQuestions.length === 0}
                        onClick={() =>
                          setActiveSession({
                            title: `${set.shortName} (Thi bấm giờ)`,
                            mode: 'exam',
                            historyMode: 'de-goc',
                            durationMinutes: set.durationMinutes,
                            questions: setQuestions,
                            allowOriginalOrderToggle: false,
                          })
                        }
                        className="rounded-lg bg-crimson-700 px-3 py-1.5 text-xs font-semibold text-white hover:bg-crimson-800 disabled:opacity-40"
                      >
                        Thi thử
                      </button>
                    </div>
                  </div>
                </div>
              );
            })}
          </div>
        )}
      </section>
    </div>
  );
};
