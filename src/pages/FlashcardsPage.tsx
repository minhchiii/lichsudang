import React, { useEffect, useMemo, useState } from 'react';
import {
  ArrowLeft,
  ArrowRight,
  BookOpen,
  CalendarClock,
  CheckCircle2,
  Layers,
  RotateCw,
  Shuffle,
} from 'lucide-react';
import type {
  ChapterId,
  FlashcardItem,
  FlashcardType,
  UiResumeState,
} from '../types/schema';
import { CHAPTER_META, FLASHCARD_TYPE_LABELS } from '../utils/constants';
import { fisherYatesShuffle } from '../utils/shuffle';
import { resolveCitationPageImages } from '../utils/textbookPages';

interface FlashcardsPageProps {
  flashcards: FlashcardItem[];
  knownIds: string[];
  uiState?: UiResumeState;
  onUpdateUiState?: (patch: Partial<UiResumeState>) => void;
  onToggleKnown: (id: string) => void;
  onOpenTextbook: (payload: {
    chapterSection: string;
    printedPage: string;
    pageImages: string[];
    quote: string;
  }) => void;
}

export const FlashcardsPage: React.FC<FlashcardsPageProps> = ({
  flashcards,
  knownIds,
  uiState,
  onUpdateUiState,
  onToggleKnown,
  onOpenTextbook,
}) => {
  const [mode, setMode] = useState<'deck' | 'timeline'>(
    uiState?.flashcardMode === 'timeline' ? 'timeline' : 'deck'
  );
  const [chapterFilter, setChapterFilter] = useState<'all' | ChapterId>('all');
  const [typeFilter, setTypeFilter] = useState<'all' | FlashcardType>('all');
  const [onlyUnknown, setOnlyUnknown] = useState(false);
  const [shuffleSeed, setShuffleSeed] = useState(0);
  const [currentIdx, setCurrentIdx] = useState(uiState?.flashcardIdx ?? 0);
  const [flipped, setFlipped] = useState(false);

  const filtered = useMemo(() => {
    const base = flashcards.filter((item) => {
      if (chapterFilter !== 'all' && item.chapter !== chapterFilter) return false;
      if (typeFilter !== 'all' && item.type !== typeFilter) return false;
      if (onlyUnknown && knownIds.includes(item.id)) return false;
      return true;
    });

    if (mode === 'timeline') {
      return [...base].sort((a, b) => a.sortYear - b.sortYear);
    }
    return shuffleSeed > 0 ? fisherYatesShuffle(base) : base;
  }, [flashcards, chapterFilter, typeFilter, onlyUnknown, knownIds, mode, shuffleSeed]);

  const isFirstFilterRun = React.useRef(true);
  useEffect(() => {
    if (isFirstFilterRun.current) {
      isFirstFilterRun.current = false;
      if (currentIdx >= filtered.length && filtered.length > 0) {
        setCurrentIdx(0);
      }
      return;
    }
    setCurrentIdx(0);
    setFlipped(false);
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [chapterFilter, typeFilter, onlyUnknown, mode, shuffleSeed]);

  useEffect(() => {
    onUpdateUiState?.({
      flashcardMode: mode,
      flashcardIdx: currentIdx,
    });
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [mode, currentIdx]);

  const activeCard = filtered[currentIdx];

  useEffect(() => {
    if (mode !== 'deck' || !activeCard) return;
    const onKeyDown = (e: KeyboardEvent) => {
      const target = e.target as HTMLElement | null;
      if (target && (target.tagName === 'INPUT' || target.tagName === 'TEXTAREA')) return;

      if (e.code === 'Space') {
        e.preventDefault();
        setFlipped((v) => !v);
      } else if (e.key === 'ArrowRight') {
        e.preventDefault();
        setFlipped(false);
        setCurrentIdx((i) => Math.min(filtered.length - 1, i + 1));
      } else if (e.key === 'ArrowLeft') {
        e.preventDefault();
        setFlipped(false);
        setCurrentIdx((i) => Math.max(0, i - 1));
      } else if (e.key.toLowerCase() === 'k') {
        e.preventDefault();
        onToggleKnown(activeCard.id);
      }
    };
    window.addEventListener('keydown', onKeyDown);
    return () => window.removeEventListener('keydown', onKeyDown);
  }, [mode, activeCard, filtered.length, onToggleKnown]);

  const openCardTextbook = (card: FlashcardItem) => {
    const imgs = resolveCitationPageImages(
      card.pageImage ? [card.pageImage] : [],
      card.printedPage
    );
    onOpenTextbook({
      chapterSection: CHAPTER_META[card.chapter].title,
      printedPage: card.printedPage ?? '',
      pageImages: imgs,
      quote: `${card.front} — ${card.back}`,
    });
  };

  return (
    <div className="space-y-6">
      {/* Header & Filters */}
      <div className="rounded-2xl border border-stone-200 bg-white p-5 shadow-sm dark:border-stone-800 dark:bg-stone-900">
        <div className="flex flex-wrap items-center justify-between gap-4">
          <div>
            <h1 className="font-serif text-xl sm:text-2xl font-bold text-stone-900 dark:text-stone-100">
              Flashcard Ghi Nhớ &amp; Trục Timeline Lịch Sử
            </h1>
            <p className="mt-1 text-sm text-stone-500 dark:text-stone-400">
              Đã thuộc <strong>{knownIds.length}</strong> / {flashcards.length} thẻ trọng tâm (mốc thời gian, văn kiện, hội nghị Trung ương, kỳ Đại hội).
            </p>
          </div>

          <div className="flex items-center rounded-xl border border-stone-200 bg-paper-50 p-1 dark:border-stone-700 dark:bg-stone-800">
            <button
              type="button"
              onClick={() => setMode('deck')}
              className={`inline-flex items-center gap-1.5 rounded-lg px-3 py-1.5 text-xs font-semibold transition ${
                mode === 'deck'
                  ? 'bg-white text-crimson-700 shadow-sm dark:bg-stone-900 dark:text-crimson-300'
                  : 'text-stone-600 dark:text-stone-300'
              }`}
            >
              <Layers className="h-3.5 w-3.5" />
              Lật thẻ Flashcard
            </button>
            <button
              type="button"
              onClick={() => setMode('timeline')}
              className={`inline-flex items-center gap-1.5 rounded-lg px-3 py-1.5 text-xs font-semibold transition ${
                mode === 'timeline'
                  ? 'bg-white text-crimson-700 shadow-sm dark:bg-stone-900 dark:text-crimson-300'
                  : 'text-stone-600 dark:text-stone-300'
              }`}
            >
              <CalendarClock className="h-3.5 w-3.5" />
              Trục Timeline
            </button>
          </div>
        </div>

        <div className="mt-4 flex flex-wrap items-center justify-between gap-3">
          <div className="flex flex-wrap gap-1.5">
            <button
              type="button"
              onClick={() => setChapterFilter('all')}
              className={`rounded-lg px-3 py-1.5 text-xs font-semibold ${
                chapterFilter === 'all'
                  ? 'bg-crimson-700 text-white'
                  : 'bg-stone-100 text-stone-700 dark:bg-stone-800 dark:text-stone-300'
              }`}
            >
              Tất cả chương
            </button>
            {([0, 1, 2, 3] as ChapterId[]).map((ch) => (
              <button
                key={ch}
                type="button"
                onClick={() => setChapterFilter(ch)}
                className={`rounded-lg px-3 py-1.5 text-xs font-semibold ${
                  chapterFilter === ch
                    ? 'bg-crimson-700 text-white'
                    : 'bg-stone-100 text-stone-700 dark:bg-stone-800 dark:text-stone-300'
                }`}
              >
                {CHAPTER_META[ch].shortTitle}
              </button>
            ))}
          </div>

          <div className="flex flex-wrap items-center gap-2">
            <select
              value={typeFilter}
              onChange={(e) => setTypeFilter(e.target.value as 'all' | FlashcardType)}
              className="rounded-xl border border-stone-200 bg-paper-50 px-3 py-1.5 text-xs font-medium text-stone-800 dark:border-stone-700 dark:bg-stone-800 dark:text-stone-100"
            >
              <option value="all">Mọi phân loại</option>
              {(Object.keys(FLASHCARD_TYPE_LABELS) as FlashcardType[]).map((t) => (
                <option key={t} value={t}>
                  {FLASHCARD_TYPE_LABELS[t]}
                </option>
              ))}
            </select>

            <label className="inline-flex cursor-pointer items-center gap-1.5 rounded-xl border border-stone-200 bg-paper-50 px-3 py-1.5 text-xs font-medium text-stone-700 dark:border-stone-700 dark:bg-stone-800 dark:text-stone-200">
              <input
                type="checkbox"
                checked={onlyUnknown}
                onChange={(e) => setOnlyUnknown(e.target.checked)}
                className="rounded border-stone-300 text-crimson-700 focus:ring-crimson-500"
              />
              Chưa thuộc
            </label>

            {mode === 'deck' && (
              <button
                type="button"
                onClick={() => setShuffleSeed((s) => s + 1)}
                className="inline-flex items-center gap-1 rounded-xl border border-stone-200 bg-white px-3 py-1.5 text-xs font-semibold text-stone-700 hover:bg-stone-50 dark:border-stone-700 dark:bg-stone-800 dark:text-stone-200"
              >
                <Shuffle className="h-3.5 w-3.5" />
                Xáo thẻ
              </button>
            )}
          </div>
        </div>
      </div>

      {filtered.length === 0 ? (
        <div className="rounded-2xl border border-stone-200 bg-white p-8 text-center text-sm text-stone-500 dark:border-stone-800 dark:bg-stone-900 dark:text-stone-400">
          Không có thẻ nào phù hợp bộ lọc hiện tại.
        </div>
      ) : mode === 'deck' && activeCard ? (
        <div className="mx-auto max-w-2xl space-y-4">
          {/* Card Progress */}
          <div className="flex items-center justify-between text-xs font-medium text-stone-500 dark:text-stone-400">
            <span>
              Thẻ <strong>{currentIdx + 1}</strong> / {filtered.length}
            </span>
            <span>Space: lật thẻ • ← / →: chuyển thẻ • K: đánh dấu đã thuộc</span>
          </div>

          {/* Interactive Flip Card */}
          <div
            onClick={() => setFlipped((v) => !v)}
            role="button"
            tabIndex={0}
            onKeyDown={(e) => {
              if (e.key === 'Enter') setFlipped((v) => !v);
            }}
            className={`group relative flex min-h-[300px] cursor-pointer flex-col justify-between rounded-2xl border p-6 sm:p-8 shadow-md transition-all ${
              flipped
                ? 'border-crimson-300 bg-gradient-to-br from-crimson-50 via-white to-paper-100 dark:border-crimson-800 dark:from-crimson-950/40 dark:via-stone-900 dark:to-stone-900'
                : 'border-stone-200 bg-white hover:border-crimson-300 dark:border-stone-800 dark:bg-stone-900 dark:hover:border-crimson-700'
            }`}
          >
            <div className="flex flex-wrap items-center justify-between gap-2">
              <div className="flex items-center gap-2">
                <span className="rounded-lg bg-crimson-100 px-2.5 py-1 text-xs font-bold text-crimson-800 dark:bg-crimson-950 dark:text-crimson-300">
                  {activeCard.dateLabel}
                </span>
                <span className="rounded-lg bg-stone-100 px-2.5 py-1 text-xs font-medium text-stone-600 dark:bg-stone-800 dark:text-stone-300">
                  {FLASHCARD_TYPE_LABELS[activeCard.type]}
                </span>
              </div>
              <span className="inline-flex items-center gap-1 text-xs font-semibold text-stone-400">
                <RotateCw className="h-3.5 w-3.5" />
                {flipped ? 'Mặt sau (Đáp án)' : 'Mặt trước (Bấm để lật)'}
              </span>
            </div>

            <div className="my-6 text-center">
              {!flipped ? (
                <h2 className="font-serif text-lg sm:text-2xl font-bold leading-snug text-stone-900 dark:text-stone-100">
                  {activeCard.front}
                </h2>
              ) : (
                <div className="space-y-3">
                  <div className="text-xs font-semibold uppercase tracking-wider text-crimson-700 dark:text-crimson-400">
                    Nội dung ghi nhớ
                  </div>
                  <p className="text-base sm:text-lg leading-relaxed text-stone-800 dark:text-stone-100">
                    {activeCard.back}
                  </p>
                </div>
              )}
            </div>

            <div className="flex flex-wrap items-center justify-between gap-2 text-xs text-stone-500 dark:text-stone-400">
              <span>{CHAPTER_META[activeCard.chapter].title}</span>
              {(activeCard.printedPage || activeCard.pageImage) && (
                <button
                  type="button"
                  onClick={(e) => {
                    e.stopPropagation();
                    openCardTextbook(activeCard);
                  }}
                  className="inline-flex items-center gap-1 font-semibold text-crimson-700 hover:underline dark:text-crimson-400"
                >
                  <BookOpen className="h-3.5 w-3.5" />
                  Xem trang sách {activeCard.printedPage ? `(tr. ${activeCard.printedPage})` : ''}
                </button>
              )}
            </div>
          </div>

          {/* Controls */}
          <div className="flex flex-wrap items-center justify-between gap-3">
            <button
              type="button"
              disabled={currentIdx === 0}
              onClick={() => {
                setFlipped(false);
                setCurrentIdx((i) => Math.max(0, i - 1));
              }}
              className="inline-flex items-center gap-1.5 rounded-xl border border-stone-200 bg-white px-4 py-2 text-sm font-medium text-stone-700 hover:bg-stone-50 disabled:opacity-40 dark:border-stone-700 dark:bg-stone-800 dark:text-stone-200"
            >
              <ArrowLeft className="h-4 w-4" />
              Trước
            </button>

            <button
              type="button"
              onClick={() => onToggleKnown(activeCard.id)}
              className={`inline-flex items-center gap-2 rounded-xl px-4 py-2 text-sm font-semibold transition ${
                knownIds.includes(activeCard.id)
                  ? 'bg-emerald-600 text-white hover:bg-emerald-700'
                  : 'border border-emerald-500 bg-emerald-50 text-emerald-800 hover:bg-emerald-100 dark:bg-emerald-950/40 dark:text-emerald-300'
              }`}
            >
              <CheckCircle2 className="h-4 w-4" />
              {knownIds.includes(activeCard.id) ? 'Đã thuộc thẻ này' : 'Đánh dấu đã thuộc'}
            </button>

            <button
              type="button"
              disabled={currentIdx >= filtered.length - 1}
              onClick={() => {
                setFlipped(false);
                setCurrentIdx((i) => Math.min(filtered.length - 1, i + 1));
              }}
              className="inline-flex items-center gap-1.5 rounded-xl bg-crimson-700 px-4 py-2 text-sm font-semibold text-white hover:bg-crimson-800 disabled:opacity-40"
            >
              Tiếp
              <ArrowRight className="h-4 w-4" />
            </button>
          </div>
        </div>
      ) : (
        /* Timeline Mode */
        <div className="relative mx-auto max-w-4xl pl-6 sm:pl-8">
          <div className="absolute bottom-2 left-2.5 sm:left-3.5 top-2 w-0.5 bg-crimson-200 dark:bg-crimson-900" />
          <div className="space-y-4">
            {filtered.map((card) => {
              const isKnown = knownIds.includes(card.id);
              return (
                <div
                  key={card.id}
                  className="relative rounded-2xl border border-stone-200 bg-white p-4 shadow-sm dark:border-stone-800 dark:bg-stone-900"
                >
                  <span
                    className={`absolute -left-[22px] sm:-left-[26px] top-5 h-3.5 w-3.5 rounded-full ring-4 ring-paper-50 dark:ring-stone-950 ${
                      isKnown ? 'bg-emerald-500' : 'bg-crimson-600'
                    }`}
                  />
                  <div className="flex flex-wrap items-center justify-between gap-2">
                    <div className="flex flex-wrap items-center gap-2">
                      <span className="rounded-lg bg-crimson-100 px-2.5 py-0.5 text-xs font-bold text-crimson-800 dark:bg-crimson-950 dark:text-crimson-300">
                        {card.dateLabel}
                      </span>
                      <span className="text-xs font-medium text-stone-500 dark:text-stone-400">
                        {FLASHCARD_TYPE_LABELS[card.type]} • {CHAPTER_META[card.chapter].shortTitle}
                      </span>
                    </div>

                    <div className="flex items-center gap-2">
                      {(card.printedPage || card.pageImage) && (
                        <button
                          type="button"
                          onClick={() => openCardTextbook(card)}
                          className="inline-flex items-center gap-1 text-xs font-medium text-crimson-700 hover:underline dark:text-crimson-400"
                        >
                          <BookOpen className="h-3.5 w-3.5" />
                          tr. {card.printedPage}
                        </button>
                      )}
                      <button
                        type="button"
                        onClick={() => onToggleKnown(card.id)}
                        className={`rounded-lg px-2.5 py-1 text-xs font-semibold ${
                          isKnown
                            ? 'bg-emerald-100 text-emerald-800 dark:bg-emerald-950 dark:text-emerald-300'
                            : 'bg-stone-100 text-stone-600 hover:bg-stone-200 dark:bg-stone-800 dark:text-stone-300'
                        }`}
                      >
                        {isKnown ? 'Đã thuộc' : 'Chưa thuộc'}
                      </button>
                    </div>
                  </div>

                  <h3 className="mt-2 text-sm sm:text-base font-bold text-stone-900 dark:text-stone-100">
                    {card.front}
                  </h3>
                  <p className="mt-1 text-xs sm:text-sm leading-relaxed text-stone-600 dark:text-stone-300">
                    {card.back}
                  </p>
                </div>
              );
            })}
          </div>
        </div>
      )}
    </div>
  );
};
