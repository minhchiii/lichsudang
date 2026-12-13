import React, { useMemo, useState } from 'react';
import { BookOpen, CheckCircle2, FileText, Flag, Search, X } from 'lucide-react';
import type { CongressSummary, EssayQuestion, Question } from '../types/schema';

export type AppTab = 'dashboard' | 'quiz' | 'congresses' | 'flashcards' | 'essays';

interface GlobalSearchModalProps {
  isOpen: boolean;
  onClose: () => void;
  questions: Question[];
  essays: EssayQuestion[];
  congresses: CongressSummary[];
  onNavigateToQuestion: (questionId: string) => void;
  onNavigateToEssay: (essayId: string) => void;
  onNavigateToCongress: (congressId: string) => void;
}

export const GlobalSearchModal: React.FC<GlobalSearchModalProps> = ({
  isOpen,
  onClose,
  questions,
  essays,
  congresses,
  onNavigateToQuestion,
  onNavigateToEssay,
  onNavigateToCongress,
}) => {
  const [query, setQuery] = useState('');

  const results = useMemo(() => {
    const q = query.trim().toLowerCase();
    if (!q) {
      return { questions: [], essays: [], congresses: [] };
    }

    const matchedQuestions = questions
      .filter(
        (item) =>
          item.question.toLowerCase().includes(q) ||
          item.options.some((opt) => opt.text.toLowerCase().includes(q)) ||
          item.citation.printedPage.toLowerCase().includes(q) ||
          item.congressTags.some((t) => t.toLowerCase().includes(q))
      )
      .slice(0, 15);

    const matchedEssays = essays
      .filter(
        (item) =>
          item.title.toLowerCase().includes(q) ||
          item.keywords.some((k) => k.toLowerCase().includes(q))
      )
      .slice(0, 8);

    const matchedCongresses = congresses
      .filter(
        (item) =>
          item.name.toLowerCase().includes(q) ||
          item.generalSecretary.toLowerCase().includes(q) ||
          item.location.toLowerCase().includes(q) ||
          item.breakthroughs.some((b) => b.toLowerCase().includes(q))
      )
      .slice(0, 6);

    return {
      questions: matchedQuestions,
      essays: matchedEssays,
      congresses: matchedCongresses,
    };
  }, [query, questions, essays, congresses]);

  if (!isOpen) return null;

  const hasResults =
    results.questions.length > 0 ||
    results.essays.length > 0 ||
    results.congresses.length > 0;

  return (
    <div
      className="fixed inset-0 z-50 flex items-start justify-center bg-stone-950/70 p-3 pt-12 sm:pt-20 backdrop-blur-sm"
      role="dialog"
      aria-modal="true"
      aria-label="Tìm kiếm toàn văn"
      onClick={onClose}
    >
      <div
        className="flex max-h-[78vh] w-full max-w-3xl flex-col overflow-hidden rounded-2xl border border-stone-200 bg-white shadow-2xl dark:border-stone-700 dark:bg-stone-900"
        onClick={(e) => e.stopPropagation()}
      >
        <div className="flex items-center gap-3 border-b border-stone-200 px-4 py-3 dark:border-stone-800">
          <Search className="h-5 w-5 text-crimson-600 dark:text-crimson-400" />
          <input
            type="text"
            autoFocus
            value={query}
            onChange={(e) => setQuery(e.target.value)}
            placeholder="Tìm câu hỏi trắc nghiệm, tự luận, kỳ Đại hội, số trang sách (VD: Đổi mới, 256, AT20)..."
            className="flex-1 bg-transparent text-sm sm:text-base text-stone-900 placeholder:text-stone-400 focus:outline-none dark:text-stone-100"
          />
          {query && (
            <button
              type="button"
              onClick={() => setQuery('')}
              className="rounded px-2 py-0.5 text-xs text-stone-500 hover:bg-stone-100 dark:hover:bg-stone-800"
            >
              Xóa
            </button>
          )}
          <button
            type="button"
            onClick={onClose}
            className="rounded-lg p-1 text-stone-400 hover:bg-stone-100 hover:text-stone-700 dark:hover:bg-stone-800"
          >
            <X className="h-5 w-5" />
          </button>
        </div>

        <div className="flex-1 overflow-y-auto p-4 space-y-5">
          {!query.trim() ? (
            <div className="py-10 text-center text-sm text-stone-500 dark:text-stone-400">
              Nhập từ khóa bất kỳ để tra cứu nhanh trong{' '}
              <strong>{questions.length}</strong> câu trắc nghiệm,{' '}
              <strong>{essays.length}</strong> câu tự luận và{' '}
              <strong>{congresses.length}</strong> kỳ Đại hội Đảng.
            </div>
          ) : !hasResults ? (
            <div className="py-10 text-center text-sm text-stone-500 dark:text-stone-400">
              Không tìm thấy kết quả phù hợp cho “{query}”.
            </div>
          ) : (
            <>
              {results.congresses.length > 0 && (
                <div>
                  <h4 className="mb-2 flex items-center gap-1.5 text-xs font-semibold uppercase tracking-wider text-stone-500 dark:text-stone-400">
                    <Flag className="h-3.5 w-3.5 text-crimson-600" />
                    Kỳ Đại hội ({results.congresses.length})
                  </h4>
                  <div className="space-y-1.5">
                    {results.congresses.map((c) => (
                      <button
                        key={c.id}
                        type="button"
                        onClick={() => {
                          onNavigateToCongress(c.id);
                          onClose();
                        }}
                        className="flex w-full items-center justify-between rounded-xl border border-stone-200 bg-paper-50 px-3.5 py-2.5 text-left transition hover:border-crimson-300 hover:bg-crimson-50/50 dark:border-stone-800 dark:bg-stone-800/50 dark:hover:border-crimson-700"
                      >
                        <div>
                          <div className="text-sm font-semibold text-stone-900 dark:text-stone-100">
                            {c.name} ({c.year})
                          </div>
                          <div className="text-xs text-stone-500 dark:text-stone-400">
                            Tổng Bí thư: {c.generalSecretary} • {c.location}
                          </div>
                        </div>
                        <span className="rounded bg-crimson-100 px-2 py-0.5 text-xs font-semibold text-crimson-700 dark:bg-crimson-950 dark:text-crimson-300">
                          tr. {c.citation.printedPage}
                        </span>
                      </button>
                    ))}
                  </div>
                </div>
              )}

              {results.questions.length > 0 && (
                <div>
                  <h4 className="mb-2 flex items-center gap-1.5 text-xs font-semibold uppercase tracking-wider text-stone-500 dark:text-stone-400">
                    <BookOpen className="h-3.5 w-3.5 text-crimson-600" />
                    Trắc nghiệm ({results.questions.length} kết quả đầu)
                  </h4>
                  <div className="space-y-2">
                    {results.questions.map((item) => {
                      const correctOpt = item.options.find((o) => o.id === item.correctOptionId);
                      return (
                        <button
                          key={item.id}
                          type="button"
                          onClick={() => {
                            onNavigateToQuestion(item.id);
                            onClose();
                          }}
                          className="block w-full rounded-xl border border-stone-200 bg-white p-3 text-left transition hover:border-crimson-300 hover:bg-paper-50 dark:border-stone-800 dark:bg-stone-800/40 dark:hover:border-crimson-700"
                        >
                          <div className="flex items-start justify-between gap-2">
                            <p className="text-sm font-medium text-stone-900 dark:text-stone-100">
                              <span className="mr-1.5 font-mono text-xs text-crimson-600 dark:text-crimson-400">
                                {item.id}
                              </span>
                              {item.question}
                            </p>
                            {item.citation.printedPage && (
                              <span className="shrink-0 rounded bg-stone-100 px-2 py-0.5 text-xs text-stone-600 dark:bg-stone-800 dark:text-stone-300">
                                tr. {item.citation.printedPage}
                              </span>
                            )}
                          </div>
                          {correctOpt && (
                            <p className="mt-1.5 flex items-center gap-1.5 text-xs text-emerald-700 dark:text-emerald-400">
                              <CheckCircle2 className="h-3.5 w-3.5 shrink-0" />
                              <span className="line-clamp-1">Đáp án đúng: {correctOpt.text}</span>
                            </p>
                          )}
                        </button>
                      );
                    })}
                  </div>
                </div>
              )}

              {results.essays.length > 0 && (
                <div>
                  <h4 className="mb-2 flex items-center gap-1.5 text-xs font-semibold uppercase tracking-wider text-stone-500 dark:text-stone-400">
                    <FileText className="h-3.5 w-3.5 text-crimson-600" />
                    Tự luận ({results.essays.length})
                  </h4>
                  <div className="space-y-1.5">
                    {results.essays.map((e) => (
                      <button
                        key={e.id}
                        type="button"
                        onClick={() => {
                          onNavigateToEssay(e.id);
                          onClose();
                        }}
                        className="flex w-full items-center justify-between rounded-xl border border-stone-200 bg-white px-3.5 py-2.5 text-left transition hover:border-crimson-300 dark:border-stone-800 dark:bg-stone-800/40"
                      >
                        <div>
                          <div className="text-sm font-medium text-stone-900 dark:text-stone-100">
                            {e.title}
                          </div>
                          <div className="text-xs text-stone-500 dark:text-stone-400">
                            {e.chapterTitle} • {e.rubricChecklist.length} tiêu chí rubric
                          </div>
                        </div>
                      </button>
                    ))}
                  </div>
                </div>
              )}
            </>
          )}
        </div>
      </div>
    </div>
  );
};
