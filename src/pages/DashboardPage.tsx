import React, { useMemo } from 'react';
import {
  AlertTriangle,
  Award,
  BookOpenCheck,
  CheckCircle2,
  FileText,
  Flame,
  Layers,
  Play,
  RotateCcw,
  Star,
  Timer,
  TrendingUp,
} from 'lucide-react';
import type {
  ChapterId,
  EssayQuestion,
  ExamSet,
  FlashcardItem,
  Question,
  UserStudyProgress,
} from '../types/schema';
import { CHAPTER_META } from '../utils/constants';
import type { AppTab } from '../components/GlobalSearchModal';
import type { QuizPresetLaunch } from './QuizPage';

interface DashboardPageProps {
  questions: Question[];
  examSets: ExamSet[];
  essays: EssayQuestion[];
  flashcards: FlashcardItem[];
  progress: UserStudyProgress;
  missingFiles: string[];
  onSelectTab: (tab: AppTab) => void;
  onLaunchQuizPreset: (preset: QuizPresetLaunch) => void;
}

export const DashboardPage: React.FC<DashboardPageProps> = ({
  questions,
  examSets,
  essays,
  flashcards,
  progress,
  missingFiles,
  onSelectTab,
  onLaunchQuizPreset,
}) => {
  const stats = useMemo(() => {
    const statEntries = Object.entries(progress.questionStats);
    const attemptedCount = statEntries.length;
    let totalAttempts = 0;
    let totalCorrect = 0;
    let wrongCount = 0;

    for (const [, st] of statEntries) {
      totalAttempts += st.attempts;
      totalCorrect += st.correct;
      if (!st.lastIsCorrect) wrongCount += 1;
    }

    const accuracy =
      totalAttempts > 0 ? Math.round((totalCorrect / totalAttempts) * 100) : 0;

    const congressQuestions = questions.filter((q) => q.congressTags.length > 0);
    const congressDone = congressQuestions.filter(
      (q) => progress.questionStats[q.id]
    ).length;

    const essaysStudied = essays.filter((e) => {
      const ep = progress.essayProgress[e.id];
      return ep && (ep.masteryPercent > 0 || ep.draftText.trim().length > 0);
    }).length;

    return {
      attemptedCount,
      accuracy,
      wrongCount,
      starredCount: progress.starredQuestionIds.length,
      congressTotal: congressQuestions.length,
      congressDone,
      essaysStudied,
      flashcardsKnown: progress.flashcardKnownIds.length,
    };
  }, [questions, essays, progress]);

  const at20Set = examSets.find((s) => s.id === 'at20-2025');

  return (
    <div className="space-y-6">
      {/* Hero Banner */}
      <section className="relative overflow-hidden rounded-2xl border border-crimson-200 bg-gradient-to-br from-crimson-900 via-crimson-800 to-stone-900 p-6 sm:p-8 text-white shadow-lg">
        <div className="relative z-10 max-w-3xl">
          <div className="inline-flex items-center gap-2 rounded-full bg-amber-400/20 px-3 py-1 text-xs font-semibold text-amber-300">
            <Award className="h-3.5 w-3.5" />
            Hệ thống ôn thi Học viện Kỹ thuật Mật mã (KMA)
          </div>
          <h1 className="mt-3 font-serif text-2xl sm:text-3xl font-bold tracking-tight">
            Ôn Thi Lịch Sử Đảng Cộng Sản Việt Nam
          </h1>
          <p className="mt-2 text-sm sm:text-base text-crimson-100/90 leading-relaxed">
            Tổng hợp ngân hàng trắc nghiệm &amp; tự luận KMA (AT20, AT17, CT8, Thầy Cường, KTHP), đối chiếu chuẩn xác 100% với <strong>Giáo trình Lịch sử ĐCSVN (2021)</strong> kèm trích dẫn và xem trực tiếp ảnh trang sách gốc.
          </p>

          <div className="mt-5 flex flex-wrap gap-2.5">
            <button
              type="button"
              onClick={() => onLaunchQuizPreset({ type: 'exam-sim-40' })}
              className="inline-flex items-center gap-2 rounded-xl bg-amber-400 px-4 py-2.5 text-sm font-bold text-stone-950 shadow transition hover:bg-amber-300"
            >
              <Timer className="h-4 w-4" />
              Thi thử KMA 40 câu
            </button>
            <button
              type="button"
              onClick={() => onLaunchQuizPreset({ type: 'congress-all' })}
              className="inline-flex items-center gap-2 rounded-xl bg-white/15 px-4 py-2.5 text-sm font-semibold text-white backdrop-blur-sm transition hover:bg-white/25"
            >
              <Flame className="h-4 w-4 text-amber-300" />
              Chuyên đề Đại hội (~70% đề)
            </button>
            <button
              type="button"
              onClick={() => onSelectTab('essays')}
              className="inline-flex items-center gap-2 rounded-xl border border-white/25 px-4 py-2.5 text-sm font-semibold text-white transition hover:bg-white/10"
            >
              <FileText className="h-4 w-4" />
              Ôn Tự luận &amp; So sánh
            </button>
          </div>
        </div>
      </section>

      {missingFiles.length > 0 && (
        <div className="flex items-start gap-2.5 rounded-xl border border-amber-300 bg-amber-50 p-4 text-sm text-amber-900 dark:border-amber-800 dark:bg-amber-950/40 dark:text-amber-200">
          <AlertTriangle className="mt-0.5 h-4 w-4 shrink-0 text-amber-600" />
          <div>
            <span className="font-semibold">Một số tệp dữ liệu chưa được xuất vào <code>public/data/</code>: </span>
            <span>{missingFiles.join(', ')}. Giao diện vẫn hoạt động bình thường với các phần dữ liệu đã sẵn sàng.</span>
          </div>
        </div>
      )}

      {/* 4 KPI Cards */}
      <section className="grid grid-cols-2 gap-3 sm:gap-4 lg:grid-cols-4">
        <div className="rounded-2xl border border-stone-200 bg-white p-4 shadow-sm dark:border-stone-800 dark:bg-stone-900">
          <div className="flex items-center justify-between text-xs font-medium text-stone-500 dark:text-stone-400">
            <span>Câu đã luyện</span>
            <BookOpenCheck className="h-4 w-4 text-crimson-600" />
          </div>
          <div className="mt-2 flex items-baseline gap-1.5">
            <span className="text-2xl font-extrabold text-stone-900 dark:text-stone-100">
              {stats.attemptedCount}
            </span>
            <span className="text-xs text-stone-500">/ {questions.length}</span>
          </div>
          <div className="mt-2 h-1.5 w-full overflow-hidden rounded-full bg-stone-100 dark:bg-stone-800">
            <div
              className="h-full rounded-full bg-crimson-600 transition-all"
              style={{
                width: `${
                  questions.length > 0
                    ? Math.min(100, Math.round((stats.attemptedCount / questions.length) * 100))
                    : 0
                }%`,
              }}
            />
          </div>
        </div>

        <div className="rounded-2xl border border-stone-200 bg-white p-4 shadow-sm dark:border-stone-800 dark:bg-stone-900">
          <div className="flex items-center justify-between text-xs font-medium text-stone-500 dark:text-stone-400">
            <span>Tỷ lệ trả lời đúng</span>
            <TrendingUp className="h-4 w-4 text-emerald-600" />
          </div>
          <div className="mt-2 text-2xl font-extrabold text-emerald-600 dark:text-emerald-400">
            {stats.accuracy}%
          </div>
          <p className="mt-1 text-xs text-stone-500 dark:text-stone-400">
            {stats.starredCount} câu đang đánh dấu sao <Star className="inline h-3 w-3 text-amber-500" />
          </p>
        </div>

        <div className="rounded-2xl border border-stone-200 bg-white p-4 shadow-sm dark:border-stone-800 dark:bg-stone-900">
          <div className="flex items-center justify-between text-xs font-medium text-stone-500 dark:text-stone-400">
            <span>Câu sai cần ôn lại</span>
            <RotateCcw className="h-4 w-4 text-red-600" />
          </div>
          <div className="mt-2 text-2xl font-extrabold text-red-600 dark:text-red-400">
            {stats.wrongCount}
          </div>
          <button
            type="button"
            disabled={stats.wrongCount === 0}
            onClick={() => onLaunchQuizPreset({ type: 'wrong' })}
            className="mt-1 text-xs font-semibold text-crimson-700 hover:underline disabled:opacity-40 dark:text-crimson-400"
          >
            {stats.wrongCount > 0 ? 'Làm lại ngay →' : 'Chưa có câu sai'}
          </button>
        </div>

        <div className="rounded-2xl border border-stone-200 bg-white p-4 shadow-sm dark:border-stone-800 dark:bg-stone-900">
          <div className="flex items-center justify-between text-xs font-medium text-stone-500 dark:text-stone-400">
            <span>Tự luận &amp; Flashcard</span>
            <Layers className="h-4 w-4 text-amber-600" />
          </div>
          <div className="mt-2 text-2xl font-extrabold text-stone-900 dark:text-stone-100">
            {stats.essaysStudied} <span className="text-sm font-normal text-stone-500">/ {essays.length} bài</span>
          </div>
          <p className="mt-1 text-xs text-stone-500 dark:text-stone-400">
            Đã thuộc {stats.flashcardsKnown}/{flashcards.length} flashcard
          </p>
        </div>
      </section>

      {/* Quick Access Hot Modes */}
      <section className="space-y-3">
        <h2 className="text-base font-bold text-stone-900 dark:text-stone-100">
          Truy cập nhanh chế độ ôn trọng tâm
        </h2>
        <div className="grid grid-cols-1 gap-3 sm:grid-cols-2 lg:grid-cols-4">
          <button
            type="button"
            onClick={() => onLaunchQuizPreset({ type: 'exam-sim-40' })}
            className="group flex flex-col justify-between rounded-2xl border border-stone-200 bg-white p-4 text-left shadow-sm transition hover:border-crimson-400 dark:border-stone-800 dark:bg-stone-900 dark:hover:border-crimson-700"
          >
            <div>
              <div className="flex h-10 w-10 items-center justify-center rounded-xl bg-crimson-100 text-crimson-700 dark:bg-crimson-950 dark:text-crimson-300">
                <Timer className="h-5 w-5" />
              </div>
              <h3 className="mt-3 text-sm font-bold text-stone-900 dark:text-stone-100">
                Thi thử KMA 40 câu
              </h3>
              <p className="mt-1 text-xs text-stone-500 dark:text-stone-400">
                Phòng thi đếm ngược 45 phút, gắn cờ và bảng lưới câu hỏi giống phòng máy KMA.
              </p>
            </div>
            <span className="mt-3 inline-flex items-center gap-1 text-xs font-semibold text-crimson-700 group-hover:translate-x-0.5 transition dark:text-crimson-400">
              Vào thi ngay <Play className="h-3 w-3 fill-current" />
            </span>
          </button>

          <button
            type="button"
            onClick={() => onLaunchQuizPreset({ type: 'congress-all' })}
            className="group flex flex-col justify-between rounded-2xl border border-stone-200 bg-white p-4 text-left shadow-sm transition hover:border-amber-400 dark:border-stone-800 dark:bg-stone-900 dark:hover:border-amber-700"
          >
            <div>
              <div className="flex h-10 w-10 items-center justify-center rounded-xl bg-amber-100 text-amber-700 dark:bg-amber-950 dark:text-amber-300">
                <Flame className="h-5 w-5" />
              </div>
              <h3 className="mt-3 text-sm font-bold text-stone-900 dark:text-stone-100">
                Chuyên đề Đại hội (~70%)
              </h3>
              <p className="mt-1 text-xs text-stone-500 dark:text-stone-400">
                Luyện {stats.congressTotal} câu hỏi xoay quanh 13 kỳ Đại hội Đảng I → XIII.
              </p>
            </div>
            <span className="mt-3 inline-flex items-center gap-1 text-xs font-semibold text-amber-700 group-hover:translate-x-0.5 transition dark:text-amber-400">
              Luyện chuyên đề <Play className="h-3 w-3 fill-current" />
            </span>
          </button>

          <button
            type="button"
            onClick={() =>
              at20Set
                ? onLaunchQuizPreset({ type: 'exam-set', examSetId: at20Set.id })
                : onSelectTab('quiz')
            }
            className="group flex flex-col justify-between rounded-2xl border border-stone-200 bg-white p-4 text-left shadow-sm transition hover:border-crimson-400 dark:border-stone-800 dark:bg-stone-900 dark:hover:border-crimson-700"
          >
            <div>
              <div className="flex h-10 w-10 items-center justify-center rounded-xl bg-emerald-100 text-emerald-700 dark:bg-emerald-950 dark:text-emerald-300">
                <CheckCircle2 className="h-5 w-5" />
              </div>
              <h3 className="mt-3 text-sm font-bold text-stone-900 dark:text-stone-100">
                Ôn đề AT20 (2025)
              </h3>
              <p className="mt-1 text-xs text-stone-500 dark:text-stone-400">
                Bộ đề cuối kỳ mới nhất KMA (có Đại hội XIII), đã đính chính các câu tích sai.
              </p>
            </div>
            <span className="mt-3 inline-flex items-center gap-1 text-xs font-semibold text-emerald-700 group-hover:translate-x-0.5 transition dark:text-emerald-400">
              Luyện đề AT20 <Play className="h-3 w-3 fill-current" />
            </span>
          </button>

          <button
            type="button"
            onClick={() => onSelectTab('essays')}
            className="group flex flex-col justify-between rounded-2xl border border-stone-200 bg-white p-4 text-left shadow-sm transition hover:border-crimson-400 dark:border-stone-800 dark:bg-stone-900 dark:hover:border-crimson-700"
          >
            <div>
              <div className="flex h-10 w-10 items-center justify-center rounded-xl bg-indigo-100 text-indigo-700 dark:bg-indigo-950 dark:text-indigo-300">
                <FileText className="h-5 w-5" />
              </div>
              <h3 className="mt-3 text-sm font-bold text-stone-900 dark:text-stone-100">
                Ôn Tự luận &amp; 3 Bảng So sánh
              </h3>
              <p className="mt-1 text-xs text-stone-500 dark:text-stone-400">
                Gõ dàn ý nháp, highlight từ khóa ăn điểm, checklist tự chấm &amp; liên hệ KMA.
              </p>
            </div>
            <span className="mt-3 inline-flex items-center gap-1 text-xs font-semibold text-indigo-700 group-hover:translate-x-0.5 transition dark:text-indigo-400">
              Mở phân hệ tự luận <Play className="h-3 w-3 fill-current" />
            </span>
          </button>
        </div>
      </section>

      {/* Progress by Chapter + Recent Exam History */}
      <section className="grid grid-cols-1 gap-4 lg:grid-cols-12">
        <div className="lg:col-span-7 rounded-2xl border border-stone-200 bg-white p-5 shadow-sm dark:border-stone-800 dark:bg-stone-900">
          <h2 className="text-base font-bold text-stone-900 dark:text-stone-100">
            Tiến độ theo Chương &amp; Chuyên đề Đại hội
          </h2>
          <div className="mt-4 space-y-4">
            {([0, 1, 2, 3] as ChapterId[]).map((chId) => {
              const meta = CHAPTER_META[chId];
              const total = questions.filter((q) => q.chapter === chId).length;
              const done = questions.filter(
                (q) => q.chapter === chId && progress.questionStats[q.id]
              ).length;
              const pct = total > 0 ? Math.round((done / total) * 100) : 0;

              return (
                <div key={chId}>
                  <div className="flex items-center justify-between text-xs sm:text-sm">
                    <span className="font-semibold text-stone-800 dark:text-stone-200">
                      {meta.title}{' '}
                      <span className="font-normal text-stone-400">({meta.range})</span>
                    </span>
                    <span className="font-medium text-stone-600 dark:text-stone-300">
                      {done}/{total} ({pct}%)
                    </span>
                  </div>
                  <div className="mt-1.5 h-2 w-full overflow-hidden rounded-full bg-stone-100 dark:bg-stone-800">
                    <div
                      className="h-full rounded-full bg-crimson-600 transition-all"
                      style={{ width: `${pct}%` }}
                    />
                  </div>
                </div>
              );
            })}

            <div className="border-t border-stone-100 pt-3 dark:border-stone-800">
              <div className="flex items-center justify-between text-xs sm:text-sm">
                <span className="font-semibold text-amber-800 dark:text-amber-300">
                  Chuyên đề 13 kỳ Đại hội (I → XIII)
                </span>
                <span className="font-medium text-stone-600 dark:text-stone-300">
                  {stats.congressDone}/{stats.congressTotal} (
                  {stats.congressTotal > 0
                    ? Math.round((stats.congressDone / stats.congressTotal) * 100)
                    : 0}
                  %)
                </span>
              </div>
              <div className="mt-1.5 h-2 w-full overflow-hidden rounded-full bg-amber-100 dark:bg-amber-950/50">
                <div
                  className="h-full rounded-full bg-amber-500 transition-all"
                  style={{
                    width: `${
                      stats.congressTotal > 0
                        ? Math.round((stats.congressDone / stats.congressTotal) * 100)
                        : 0
                    }%`,
                  }}
                />
              </div>
            </div>
          </div>
        </div>

        <div className="lg:col-span-5 rounded-2xl border border-stone-200 bg-white p-5 shadow-sm dark:border-stone-800 dark:bg-stone-900">
          <h2 className="text-base font-bold text-stone-900 dark:text-stone-100">
            Lịch sử phòng thi thử gần đây
          </h2>
          {progress.examHistory.length === 0 ? (
            <div className="mt-6 rounded-xl border border-dashed border-stone-200 p-6 text-center text-xs text-stone-500 dark:border-stone-700 dark:text-stone-400">
              Bạn chưa nộp bài thi thử nào. Hãy vào <strong>Thi thử KMA 40 câu</strong> để lưu lịch sử điểm số tại đây.
            </div>
          ) : (
            <div className="mt-3 max-h-72 space-y-2.5 overflow-y-auto pr-1">
              {progress.examHistory.slice(0, 10).map((item) => (
                <div
                  key={item.id}
                  className="flex items-center justify-between rounded-xl border border-stone-100 bg-paper-50 p-3 dark:border-stone-800 dark:bg-stone-800/50"
                >
                  <div className="min-w-0 pr-2">
                    <div className="truncate text-xs sm:text-sm font-semibold text-stone-900 dark:text-stone-100">
                      {item.title}
                    </div>
                    <div className="mt-0.5 text-[11px] text-stone-500 dark:text-stone-400">
                      {new Date(item.completedAt).toLocaleString('vi-VN')} •{' '}
                      {Math.floor(item.durationSeconds / 60)}p{item.durationSeconds % 60}s
                    </div>
                  </div>
                  <div className="shrink-0 text-right">
                    <div className="text-sm font-extrabold text-crimson-700 dark:text-crimson-300">
                      {item.scoreScale10.toFixed(2)} đ
                    </div>
                    <div className="text-[11px] text-stone-500">
                      {item.correctCount}/{item.totalQuestions} câu
                    </div>
                  </div>
                </div>
              ))}
            </div>
          )}
        </div>
      </section>
    </div>
  );
};
