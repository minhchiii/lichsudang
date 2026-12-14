import React, { useEffect, useMemo, useState } from 'react';
import {
  BookOpen,
  CheckSquare,
  Eye,
  EyeOff,
  FileText,
  GraduationCap,
  Highlighter,
  Search,
  Sparkles,
  Square,
  Table2,
} from 'lucide-react';
import type {
  ChapterId,
  ComparisonTable,
  EssayCategory,
  EssayQuestion,
  EssaySourceId,
  EssayUserProgress,
  UiResumeState,
} from '../types/schema';
import { CHAPTER_META, ESSAY_CATEGORY_LABELS } from '../utils/constants';
import { resolveCitationPageImages } from '../utils/textbookPages';
import { CitationBox } from '../components/CitationBox';

interface EssaysPageProps {
  essays: EssayQuestion[];
  comparisons: ComparisonTable[];
  essayProgressMap: Record<string, EssayUserProgress>;
  initialEssayId?: string | null;
  uiState?: UiResumeState;
  onUpdateUiState?: (patch: Partial<UiResumeState>) => void;
  onClearInitialEssay: () => void;
  onUpdateEssayProgress: (essayId: string, patch: Partial<EssayUserProgress>) => void;
  onOpenTextbook: (payload: {
    chapterSection: string;
    printedPage: string;
    pageImages: string[];
    quote: string;
  }) => void;
}

const SOURCE_FILTER_LABELS: { id: 'all' | EssaySourceId; label: string }[] = [
  { id: 'all', label: 'Tất cả nguồn' },
  { id: 'at20-2025', label: 'Đề AT20 2025' },
  { id: 'pdf-p216', label: 'Tờ PDF tr.216' },
  { id: 'tu-luan-29', label: '29 câu Tự luận' },
  { id: 'de-cuong-cu', label: 'Đề cương (cũ)' },
];

function escapeRegExp(str: string): string {
  return str.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
}

function renderHighlightedText(text: string, keywords: string[]): React.ReactNode {
  const cleanKeywords = keywords
    .map((k) => k.trim())
    .filter((k) => k.length >= 2)
    .sort((a, b) => b.length - a.length);

  if (cleanKeywords.length === 0) return text;
  const pattern = new RegExp(`(${cleanKeywords.map(escapeRegExp).join('|')})`, 'gi');
  const parts = text.split(pattern);

  return parts.map((part, idx) => {
    const isMatch = cleanKeywords.some((k) => k.toLowerCase() === part.toLowerCase());
    if (!isMatch) return <React.Fragment key={idx}>{part}</React.Fragment>;
    return (
      <mark
        key={idx}
        className="rounded bg-amber-200/80 px-1 py-0.5 font-semibold text-stone-950 dark:bg-amber-500/30 dark:text-amber-200"
      >
        {part}
      </mark>
    );
  });
}

export const EssaysPage: React.FC<EssaysPageProps> = ({
  essays,
  comparisons,
  essayProgressMap,
  initialEssayId,
  uiState,
  onUpdateUiState,
  onClearInitialEssay,
  onUpdateEssayProgress,
  onOpenTextbook,
}) => {
  const [subTab, setSubTab] = useState<'essays' | 'comparisons'>(
    uiState?.essaySubTab === 'comparisons' ? 'comparisons' : 'essays'
  );
  const [chapterFilter, setChapterFilter] = useState<'all' | ChapterId>('all');
  const [categoryFilter, setCategoryFilter] = useState<'all' | EssayCategory>('all');
  const [sourceFilter, setSourceFilter] = useState<'all' | EssaySourceId>('all');
  const [searchQuery, setSearchQuery] = useState('');
  const [selectedEssayId, setSelectedEssayId] = useState<string | null>(
    uiState?.selectedEssayId ?? null
  );

  const [showStandardOutline, setShowStandardOutline] = useState(true);
  const [highlightKeywords, setHighlightKeywords] = useState(true);
  const [mobilePane, setMobilePane] = useState<'draft' | 'outline'>('outline');
  const [cmpSearch, setCmpSearch] = useState('');

  const filteredEssays = useMemo(() => {
    const q = searchQuery.trim().toLowerCase();
    return essays.filter((e) => {
      if (chapterFilter !== 'all' && e.chapter !== chapterFilter) return false;
      if (categoryFilter !== 'all' && e.category !== categoryFilter) return false;
      if (sourceFilter !== 'all' && !e.sources.some((s) => s.sourceId === sourceFilter))
        return false;
      if (!q) return true;
      return (
        e.title.toLowerCase().includes(q) ||
        e.keywords.some((k) => k.toLowerCase().includes(q)) ||
        e.studentReflection.toLowerCase().includes(q)
      );
    });
  }, [essays, chapterFilter, categoryFilter, sourceFilter, searchQuery]);

  useEffect(() => {
    if (initialEssayId) {
      setSubTab('essays');
      setSelectedEssayId(initialEssayId);
      onClearInitialEssay();
      return;
    }
    if (!selectedEssayId && filteredEssays.length > 0) {
      setSelectedEssayId(filteredEssays[0].id);
    } else if (
      selectedEssayId &&
      filteredEssays.length > 0 &&
      !filteredEssays.some((e) => e.id === selectedEssayId)
    ) {
      setSelectedEssayId(filteredEssays[0].id);
    }
  }, [initialEssayId, filteredEssays, selectedEssayId, onClearInitialEssay]);

  const activeEssay =
    filteredEssays.find((e) => e.id === selectedEssayId) ??
    essays.find((e) => e.id === selectedEssayId) ??
    null;

  useEffect(() => {
    onUpdateUiState?.({
      essaySubTab: subTab,
      selectedEssayId,
    });
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [subTab, selectedEssayId]);

  const activeUserProgress: EssayUserProgress = activeEssay
    ? essayProgressMap[activeEssay.id] ?? {
        draftText: '',
        checkedRubricIds: [],
        masteryPercent: 0,
        updatedAt: '',
      }
    : { draftText: '', checkedRubricIds: [], masteryPercent: 0, updatedAt: '' };

  const handleToggleRubric = (essay: EssayQuestion, rubricId: string) => {
    const currentChecked = activeUserProgress.checkedRubricIds;
    const nextChecked = currentChecked.includes(rubricId)
      ? currentChecked.filter((id) => id !== rubricId)
      : [...currentChecked, rubricId];

    const totalWeight = essay.rubricChecklist.reduce((s, r) => s + r.weight, 0);
    const earned = essay.rubricChecklist
      .filter((r) => nextChecked.includes(r.id))
      .reduce((s, r) => s + r.weight, 0);

    const masteryPercent =
      totalWeight > 0 ? Math.min(100, Math.round((earned / totalWeight) * 100)) : 0;

    onUpdateEssayProgress(essay.id, {
      checkedRubricIds: nextChecked,
      masteryPercent,
    });
  };

  return (
    <div className="space-y-6">
      {/* Top Switcher */}
      <div className="flex flex-wrap items-center justify-between gap-4 rounded-2xl border border-stone-200 bg-white p-5 shadow-sm dark:border-stone-800 dark:bg-stone-900">
        <div>
          <h1 className="font-serif text-xl sm:text-2xl font-bold text-stone-900 dark:text-stone-100">
            Phân Hệ Tự Luận &amp; Bảng So Sánh Cốt Lõi
          </h1>
          <p className="mt-1 text-sm text-stone-500 dark:text-stone-400">
            Hợp nhất từ đề AT20 2025, 29 câu tự luận, Đề cương cũ (cập nhật ĐH XIII) và tờ tự luận PDF trang 216.
          </p>
        </div>

        <div className="flex items-center rounded-xl border border-stone-200 bg-paper-50 p-1 dark:border-stone-700 dark:bg-stone-800">
          <button
            type="button"
            onClick={() => setSubTab('essays')}
            className={`inline-flex items-center gap-1.5 rounded-lg px-3.5 py-2 text-xs font-semibold transition ${
              subTab === 'essays'
                ? 'bg-white text-crimson-700 shadow-sm dark:bg-stone-900 dark:text-crimson-300'
                : 'text-stone-600 dark:text-stone-300'
            }`}
          >
            <FileText className="h-4 w-4" />
            Ngân hàng Tự luận ({essays.length})
          </button>
          <button
            type="button"
            onClick={() => setSubTab('comparisons')}
            className={`inline-flex items-center gap-1.5 rounded-lg px-3.5 py-2 text-xs font-semibold transition ${
              subTab === 'comparisons'
                ? 'bg-white text-crimson-700 shadow-sm dark:bg-stone-900 dark:text-crimson-300'
                : 'text-stone-600 dark:text-stone-300'
            }`}
          >
            <Table2 className="h-4 w-4" />
            3 Bảng So sánh Cốt lõi ({comparisons.length})
          </button>
        </div>
      </div>

      {subTab === 'comparisons' ? (
        /* 3 Bảng so sánh cốt lõi */
        <div className="space-y-6">
          <div className="flex flex-wrap items-center justify-between gap-3 rounded-2xl border border-stone-200 bg-white p-4 dark:border-stone-800 dark:bg-stone-900">
            <span className="text-sm font-semibold text-stone-800 dark:text-stone-200">
              Tìm &amp; highlight nhanh trong các bảng so sánh:
            </span>
            <div className="relative w-full sm:w-80">
              <Search className="pointer-events-none absolute left-3 top-2.5 h-4 w-4 text-stone-400" />
              <input
                type="text"
                value={cmpSearch}
                onChange={(e) => setCmpSearch(e.target.value)}
                placeholder="VD: Chiến tranh đặc biệt, Đổi mới, 1930..."
                className="w-full rounded-xl border border-stone-200 bg-paper-50 py-2 pl-9 pr-3 text-sm text-stone-900 focus:border-crimson-400 focus:outline-none dark:border-stone-700 dark:bg-stone-800 dark:text-stone-100"
              />
            </div>
          </div>

          {comparisons.length === 0 ? (
            <div className="rounded-2xl border border-stone-200 bg-white p-8 text-center text-sm text-stone-500 dark:border-stone-800 dark:bg-stone-900">
              Dữ liệu <code>comparisons.json</code> chưa sẵn sàng.
            </div>
          ) : (
            comparisons.map((tbl) => {
              const userTerms = cmpSearch.trim() ? [cmpSearch.trim()] : [];
              return (
                <section
                  key={tbl.id}
                  className="rounded-2xl border border-stone-200 bg-white p-5 sm:p-6 shadow-sm dark:border-stone-800 dark:bg-stone-900"
                >
                  <div className="flex flex-wrap items-start justify-between gap-3">
                    <div>
                      <span className="rounded-lg bg-crimson-100 px-2.5 py-0.5 text-xs font-bold text-crimson-800 dark:bg-crimson-950 dark:text-crimson-300">
                        {CHAPTER_META[tbl.chapter].title}
                      </span>
                      <h2 className="mt-2 font-serif text-lg sm:text-xl font-bold text-stone-900 dark:text-stone-100">
                        {tbl.title}
                      </h2>
                      <p className="mt-1 text-xs sm:text-sm text-stone-500 dark:text-stone-400">
                        {tbl.subtitle}
                      </p>
                    </div>

                    <button
                      type="button"
                      onClick={() =>
                        onOpenTextbook({
                          chapterSection: tbl.citation.chapterSection,
                          printedPage: tbl.citation.printedPage,
                          pageImages: resolveCitationPageImages(
                            tbl.citation.pageImages,
                            tbl.citation.printedPage
                          ),
                          quote: tbl.keyTakeaway,
                        })
                      }
                      className="inline-flex items-center gap-1.5 rounded-lg border border-crimson-300 bg-paper-50 px-3 py-1.5 text-xs font-semibold text-crimson-700 hover:bg-crimson-50 dark:border-crimson-800 dark:bg-stone-800 dark:text-crimson-300"
                    >
                      <BookOpen className="h-3.5 w-3.5" />
                      Xem sách (tr. {tbl.citation.printedPage})
                    </button>
                  </div>

                  <div className="mt-4 overflow-x-auto rounded-xl border border-stone-200 dark:border-stone-700">
                    <table className="min-w-full divide-y divide-stone-200 text-left text-xs sm:text-sm dark:divide-stone-700">
                      <thead className="bg-paper-100 dark:bg-stone-800">
                        <tr>
                          <th className="min-w-[150px] px-4 py-3 font-bold text-stone-800 dark:text-stone-100">
                            Tiêu chí so sánh
                          </th>
                          {tbl.columns.map((col) => (
                            <th
                              key={col.key}
                              className="min-w-[200px] px-4 py-3 font-bold text-crimson-800 dark:text-crimson-300"
                            >
                              <div>{col.label}</div>
                              {col.subLabel && (
                                <div className="mt-0.5 text-[11px] font-normal text-stone-500 dark:text-stone-400">
                                  {col.subLabel}
                                </div>
                              )}
                            </th>
                          ))}
                        </tr>
                      </thead>
                      <tbody className="divide-y divide-stone-100 dark:divide-stone-800">
                        {tbl.rows.map((row, rIdx) => {
                          const terms = [...(row.highlightKeywords ?? []), ...userTerms];
                          return (
                            <tr
                              key={rIdx}
                              className="hover:bg-paper-50/70 dark:hover:bg-stone-800/40"
                            >
                              <td className="bg-paper-50/60 px-4 py-3 align-top font-semibold text-stone-900 dark:bg-stone-800/30 dark:text-stone-100">
                                {renderHighlightedText(row.criterion, userTerms)}
                              </td>
                              {tbl.columns.map((col) => (
                                <td
                                  key={col.key}
                                  className="px-4 py-3 align-top leading-relaxed text-stone-700 dark:text-stone-300 whitespace-pre-line"
                                >
                                  {renderHighlightedText(row.cells[col.key] ?? '—', terms)}
                                </td>
                              ))}
                            </tr>
                          );
                        })}
                      </tbody>
                    </table>
                  </div>

                  <div className="mt-4 rounded-xl border border-amber-200 bg-amber-50/70 p-3.5 text-xs sm:text-sm text-stone-800 dark:border-amber-900/50 dark:bg-amber-950/30 dark:text-amber-100">
                    <span className="font-bold text-amber-800 dark:text-amber-300">
                      Kết luận cốt lõi khi đi thi:{' '}
                    </span>
                    {renderHighlightedText(tbl.keyTakeaway, userTerms)}
                  </div>
                </section>
              );
            })
          )}
        </div>
      ) : (
        /* Ngân hàng Tự luận */
        <div className="space-y-4">
          {/* Filters */}
          <div className="rounded-2xl border border-stone-200 bg-white p-4 shadow-sm space-y-3 dark:border-stone-800 dark:bg-stone-900">
            <div className="flex flex-col gap-3 lg:flex-row lg:items-center lg:justify-between">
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
                  Mọi chương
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

              <div className="flex flex-wrap gap-2">
                <select
                  value={categoryFilter}
                  onChange={(e) => setCategoryFilter(e.target.value as 'all' | EssayCategory)}
                  className="rounded-xl border border-stone-200 bg-paper-50 px-3 py-1.5 text-xs font-medium text-stone-800 dark:border-stone-700 dark:bg-stone-800 dark:text-stone-100"
                >
                  <option value="all">Mọi dạng bài</option>
                  {(Object.keys(ESSAY_CATEGORY_LABELS) as EssayCategory[]).map((cat) => (
                    <option key={cat} value={cat}>
                      {ESSAY_CATEGORY_LABELS[cat]}
                    </option>
                  ))}
                </select>

                <select
                  value={sourceFilter}
                  onChange={(e) => setSourceFilter(e.target.value as 'all' | EssaySourceId)}
                  className="rounded-xl border border-stone-200 bg-paper-50 px-3 py-1.5 text-xs font-medium text-stone-800 dark:border-stone-700 dark:bg-stone-800 dark:text-stone-100"
                >
                  {SOURCE_FILTER_LABELS.map((s) => (
                    <option key={s.id} value={s.id}>
                      {s.label}
                    </option>
                  ))}
                </select>

                <div className="relative flex-1 sm:w-56">
                  <Search className="pointer-events-none absolute left-3 top-2 h-4 w-4 text-stone-400" />
                  <input
                    type="text"
                    value={searchQuery}
                    onChange={(e) => setSearchQuery(e.target.value)}
                    placeholder="Tìm đề tự luận..."
                    className="w-full rounded-xl border border-stone-200 bg-paper-50 py-1.5 pl-9 pr-3 text-xs text-stone-900 focus:border-crimson-400 focus:outline-none dark:border-stone-700 dark:bg-stone-800 dark:text-stone-100"
                  />
                </div>
              </div>
            </div>
          </div>

          <div className="grid grid-cols-1 gap-4 lg:grid-cols-12">
            {/* Sidebar list of essays */}
            <aside className="lg:col-span-4 space-y-2 max-h-[75vh] overflow-y-auto pr-1">
              {filteredEssays.length === 0 ? (
                <div className="rounded-2xl border border-stone-200 bg-white p-6 text-center text-xs text-stone-500 dark:border-stone-800 dark:bg-stone-900">
                  Không có câu tự luận phù hợp.
                </div>
              ) : (
                filteredEssays.map((e) => {
                  const ep = essayProgressMap[e.id];
                  const mastery = ep?.masteryPercent ?? 0;
                  const active = activeEssay?.id === e.id;
                  return (
                    <button
                      key={e.id}
                      type="button"
                      onClick={() => setSelectedEssayId(e.id)}
                      className={`block w-full rounded-2xl border p-3.5 text-left transition ${
                        active
                          ? 'border-crimson-600 bg-crimson-50/70 shadow-sm dark:border-crimson-500 dark:bg-crimson-950/40'
                          : 'border-stone-200 bg-white hover:border-crimson-300 dark:border-stone-800 dark:bg-stone-900'
                      }`}
                    >
                      <div className="flex items-center justify-between gap-2 text-[11px]">
                        <span className="font-bold text-crimson-700 dark:text-crimson-400">
                          {e.id} • {ESSAY_CATEGORY_LABELS[e.category]}
                        </span>
                        <span
                          className={`rounded-full px-2 py-0.5 font-semibold ${
                            mastery >= 80
                              ? 'bg-emerald-100 text-emerald-800 dark:bg-emerald-950 dark:text-emerald-300'
                              : mastery > 0
                                ? 'bg-amber-100 text-amber-800 dark:bg-amber-950 dark:text-amber-300'
                                : 'bg-stone-100 text-stone-600 dark:bg-stone-800 dark:text-stone-400'
                          }`}
                        >
                          {mastery}% thuộc
                        </span>
                      </div>
                      <div className="mt-1.5 text-xs sm:text-sm font-semibold leading-snug text-stone-900 dark:text-stone-100 line-clamp-3">
                        {e.title}
                      </div>
                      <div className="mt-2 flex flex-wrap gap-1">
                        {e.sources.map((src, i) => (
                          <span
                            key={i}
                            className="rounded bg-stone-100 px-1.5 py-0.5 text-[10px] text-stone-600 dark:bg-stone-800 dark:text-stone-300"
                          >
                            {src.sourceName}
                          </span>
                        ))}
                      </div>
                    </button>
                  );
                })
              )}
            </aside>

            {/* Main 2-column Workspace */}
            <section className="lg:col-span-8">
              {!activeEssay ? (
                <div className="rounded-2xl border border-stone-200 bg-white p-8 text-center text-sm text-stone-500 dark:border-stone-800 dark:bg-stone-900">
                  Chọn một câu tự luận ở danh sách bên trái để bắt đầu luyện viết dàn ý.
                </div>
              ) : (
                <div className="space-y-4 rounded-2xl border border-stone-200 bg-white p-5 sm:p-6 shadow-sm dark:border-stone-800 dark:bg-stone-900">
                  {/* Essay Header */}
                  <div>
                    <div className="flex flex-wrap items-center gap-2 text-xs">
                      <span className="rounded-lg bg-crimson-100 px-2.5 py-1 font-bold text-crimson-800 dark:bg-crimson-950 dark:text-crimson-300">
                        {activeEssay.id}
                      </span>
                      <span className="rounded-lg bg-stone-100 px-2.5 py-1 font-medium text-stone-700 dark:bg-stone-800 dark:text-stone-300">
                        {activeEssay.chapterTitle}
                      </span>
                      <span className="rounded-lg bg-indigo-50 px-2.5 py-1 font-semibold text-indigo-700 dark:bg-indigo-950/60 dark:text-indigo-300">
                        {ESSAY_CATEGORY_LABELS[activeEssay.category]}
                      </span>
                      {activeEssay.congressTags?.map((tag) => (
                        <span
                          key={tag}
                          className="rounded-lg bg-amber-100 px-2 py-0.5 font-semibold text-amber-800 dark:bg-amber-950/60 dark:text-amber-300"
                        >
                          {tag}
                        </span>
                      ))}
                    </div>

                    <h2 className="mt-3 font-serif text-lg sm:text-xl font-bold leading-snug text-stone-900 dark:text-stone-100">
                      {activeEssay.title}
                    </h2>

                    <div className="mt-2 flex flex-wrap gap-1.5 text-[11px] text-stone-500 dark:text-stone-400">
                      <span>Nguồn:</span>
                      {activeEssay.sources.map((src, i) => (
                        <span
                          key={i}
                          className="rounded border border-stone-200 px-2 py-0.5 dark:border-stone-700"
                        >
                          {src.sourceName}
                          {src.originalLabel ? ` (${src.originalLabel})` : ''}
                        </span>
                      ))}
                    </div>
                  </div>

                  {/* Mobile tab switcher between Draft+Rubric and Standard Outline */}
                  <div className="flex rounded-xl border border-stone-200 bg-paper-50 p-1 md:hidden dark:border-stone-700 dark:bg-stone-800">
                    <button
                      type="button"
                      onClick={() => setMobilePane('draft')}
                      className={`flex-1 rounded-lg py-1.5 text-xs font-semibold ${
                        mobilePane === 'draft'
                          ? 'bg-white text-crimson-700 shadow-sm dark:bg-stone-900 dark:text-crimson-300'
                          : 'text-stone-600 dark:text-stone-300'
                      }`}
                    >
                      Nháp &amp; Tự chấm ({activeUserProgress.masteryPercent}%)
                    </button>
                    <button
                      type="button"
                      onClick={() => setMobilePane('outline')}
                      className={`flex-1 rounded-lg py-1.5 text-xs font-semibold ${
                        mobilePane === 'outline'
                          ? 'bg-white text-crimson-700 shadow-sm dark:bg-stone-900 dark:text-crimson-300'
                          : 'text-stone-600 dark:text-stone-300'
                      }`}
                    >
                      Dàn ý chuẩn &amp; Sách
                    </button>
                  </div>

                  {/* 2-Column Workspace */}
                  <div className="grid grid-cols-1 gap-5 md:grid-cols-2">
                    {/* Left: Draft + Rubric Checklist */}
                    <div
                      className={`space-y-4 ${
                        mobilePane === 'draft' ? 'block' : 'hidden md:block'
                      }`}
                    >
                      <div>
                        <label
                          htmlFor="essay-draft-box"
                          className="mb-1.5 block text-xs font-bold uppercase tracking-wider text-stone-600 dark:text-stone-300"
                        >
                          Tự gõ dàn ý nháp (tự động lưu)
                        </label>
                        <textarea
                          id="essay-draft-box"
                          rows={8}
                          value={activeUserProgress.draftText}
                          onChange={(e) =>
                            onUpdateEssayProgress(activeEssay.id, {
                              draftText: e.target.value,
                            })
                          }
                          placeholder="Gạch các ý chính Mở bài, Luận điểm thân bài, Kết luận và Liên hệ bản thân trước khi đối chiếu dàn ý chuẩn..."
                          className="w-full rounded-xl border border-stone-200 bg-paper-50 p-3 text-xs sm:text-sm leading-relaxed text-stone-900 placeholder:text-stone-400 focus:border-crimson-400 focus:outline-none dark:border-stone-700 dark:bg-stone-800 dark:text-stone-100"
                        />
                      </div>

                      {/* Rubric Checklist */}
                      <div className="rounded-xl border border-stone-200 bg-paper-50/80 p-4 dark:border-stone-700 dark:bg-stone-800/40">
                        <div className="flex items-center justify-between gap-2">
                          <h3 className="text-xs font-bold uppercase tracking-wider text-stone-700 dark:text-stone-200">
                            Rubric Checklist tự chấm điểm
                          </h3>
                          <span className="rounded-full bg-crimson-100 px-2.5 py-0.5 text-xs font-bold text-crimson-800 dark:bg-crimson-950 dark:text-crimson-300">
                            {activeUserProgress.masteryPercent}%
                          </span>
                        </div>
                        <div className="mt-2 h-1.5 w-full overflow-hidden rounded-full bg-stone-200 dark:bg-stone-700">
                          <div
                            className="h-full rounded-full bg-emerald-500 transition-all"
                            style={{ width: `${activeUserProgress.masteryPercent}%` }}
                          />
                        </div>

                        <div className="mt-3 space-y-2">
                          {activeEssay.rubricChecklist.map((item) => {
                            const checked = activeUserProgress.checkedRubricIds.includes(item.id);
                            return (
                              <button
                                key={item.id}
                                type="button"
                                onClick={() => handleToggleRubric(activeEssay, item.id)}
                                className={`flex w-full items-start gap-2.5 rounded-lg border p-2.5 text-left text-xs transition ${
                                  checked
                                    ? 'border-emerald-300 bg-emerald-50/70 text-emerald-950 dark:border-emerald-800 dark:bg-emerald-950/30 dark:text-emerald-100'
                                    : 'border-stone-200 bg-white text-stone-700 hover:border-crimson-300 dark:border-stone-700 dark:bg-stone-900 dark:text-stone-300'
                                }`}
                              >
                                {checked ? (
                                  <CheckSquare className="mt-0.5 h-4 w-4 shrink-0 text-emerald-600 dark:text-emerald-400" />
                                ) : (
                                  <Square className="mt-0.5 h-4 w-4 shrink-0 text-stone-400" />
                                )}
                                <span className="flex-1 leading-relaxed">{item.label}</span>
                                <span className="shrink-0 font-mono text-[11px] font-semibold text-stone-500">
                                  {item.weight}%
                                </span>
                              </button>
                            );
                          })}
                        </div>
                      </div>
                    </div>

                    {/* Right: Standard Outline + Keywords + KMA Student Reflection + Citation */}
                    <div
                      className={`space-y-4 ${
                        mobilePane === 'outline' ? 'block' : 'hidden md:block'
                      }`}
                    >
                      <div className="flex flex-wrap items-center justify-between gap-2">
                        <button
                          type="button"
                          onClick={() => setShowStandardOutline((v) => !v)}
                          className="inline-flex items-center gap-1.5 rounded-xl bg-crimson-700 px-3 py-1.5 text-xs font-semibold text-white hover:bg-crimson-800"
                        >
                          {showStandardOutline ? (
                            <>
                              <EyeOff className="h-3.5 w-3.5" />
                              Ẩn dàn ý chuẩn
                            </>
                          ) : (
                            <>
                              <Eye className="h-3.5 w-3.5" />
                              Hiện dàn ý chuẩn
                            </>
                          )}
                        </button>

                        <button
                          type="button"
                          onClick={() => setHighlightKeywords((v) => !v)}
                          className={`inline-flex items-center gap-1.5 rounded-xl border px-3 py-1.5 text-xs font-semibold transition ${
                            highlightKeywords
                              ? 'border-amber-400 bg-amber-50 text-amber-800 dark:border-amber-700 dark:bg-amber-950/50 dark:text-amber-300'
                              : 'border-stone-200 bg-white text-stone-600 dark:border-stone-700 dark:bg-stone-800 dark:text-stone-300'
                          }`}
                        >
                          <Highlighter className="h-3.5 w-3.5" />
                          Highlight từ khóa
                        </button>
                      </div>

                      {showStandardOutline && (
                        <div className="space-y-3 rounded-xl border border-stone-200 bg-paper-50/70 p-4 text-xs sm:text-sm dark:border-stone-700 dark:bg-stone-800/40">
                          {activeEssay.keywords.length > 0 && (
                            <div className="flex flex-wrap items-center gap-1.5 border-b border-stone-200 pb-2.5 dark:border-stone-700">
                              <Sparkles className="h-3.5 w-3.5 text-amber-600" />
                              <span className="text-[11px] font-bold text-stone-600 dark:text-stone-300">
                                Từ khóa ăn điểm:
                              </span>
                              {activeEssay.keywords.map((kw, i) => (
                                <span
                                  key={i}
                                  className="rounded bg-amber-100 px-2 py-0.5 text-[11px] font-semibold text-amber-900 dark:bg-amber-950 dark:text-amber-300"
                                >
                                  {kw}
                                </span>
                              ))}
                            </div>
                          )}

                          {/* Mở bài */}
                          <div>
                            <h4 className="font-bold text-crimson-800 dark:text-crimson-300">
                              1. Mở bài / Bối cảnh dẫn nhập
                            </h4>
                            <ul className="mt-1 list-disc space-y-1 pl-4 text-stone-700 dark:text-stone-300">
                              {activeEssay.outline.introduction.map((line, i) => (
                                <li key={i}>
                                  {highlightKeywords
                                    ? renderHighlightedText(line, activeEssay.keywords)
                                    : line}
                                </li>
                              ))}
                            </ul>
                          </div>

                          {/* Thân bài */}
                          <div className="space-y-2.5">
                            <h4 className="font-bold text-crimson-800 dark:text-crimson-300">
                              2. Thân bài (Hệ thống luận điểm)
                            </h4>
                            {activeEssay.outline.body.map((node, nIdx) => (
                              <div
                                key={nIdx}
                                className="rounded-lg border border-stone-200/80 bg-white p-3 dark:border-stone-700 dark:bg-stone-900/70"
                              >
                                <div className="font-semibold text-stone-900 dark:text-stone-100">
                                  {highlightKeywords
                                    ? renderHighlightedText(node.heading, activeEssay.keywords)
                                    : node.heading}
                                </div>
                                {node.points.length > 0 && (
                                  <ul className="mt-1.5 list-disc space-y-1 pl-4 text-stone-700 dark:text-stone-300">
                                    {node.points.map((pt, pIdx) => (
                                      <li key={pIdx}>
                                        {highlightKeywords
                                          ? renderHighlightedText(pt, activeEssay.keywords)
                                          : pt}
                                      </li>
                                    ))}
                                  </ul>
                                )}
                                {node.subSections && node.subSections.length > 0 && (
                                  <div className="mt-2 space-y-1.5 pl-2 border-l-2 border-crimson-200 dark:border-crimson-800">
                                    {node.subSections.map((sub, sIdx) => (
                                      <div key={sIdx}>
                                        <div className="font-medium text-stone-800 dark:text-stone-200">
                                          {sub.subHeading}
                                        </div>
                                        <ul className="list-disc space-y-0.5 pl-4 text-stone-600 dark:text-stone-300">
                                          {sub.points.map((sp, spIdx) => (
                                            <li key={spIdx}>
                                              {highlightKeywords
                                                ? renderHighlightedText(sp, activeEssay.keywords)
                                                : sp}
                                            </li>
                                          ))}
                                        </ul>
                                      </div>
                                    ))}
                                  </div>
                                )}
                              </div>
                            ))}
                          </div>

                          {/* Kết luận */}
                          <div>
                            <h4 className="font-bold text-crimson-800 dark:text-crimson-300">
                              3. Kết luận &amp; Ý nghĩa
                            </h4>
                            <ul className="mt-1 list-disc space-y-1 pl-4 text-stone-700 dark:text-stone-300">
                              {activeEssay.outline.conclusion.map((line, i) => (
                                <li key={i}>
                                  {highlightKeywords
                                    ? renderHighlightedText(line, activeEssay.keywords)
                                    : line}
                                </li>
                              ))}
                            </ul>
                          </div>
                        </div>
                      )}

                      {/* Liên hệ bản thân sinh viên KMA */}
                      {activeEssay.studentReflection && (
                        <div className="rounded-xl border border-indigo-200 bg-indigo-50/70 p-4 text-xs sm:text-sm dark:border-indigo-900/60 dark:bg-indigo-950/30">
                          <div className="mb-1.5 flex items-center gap-1.5 font-bold text-indigo-800 dark:text-indigo-300">
                            <GraduationCap className="h-4 w-4" />
                            Gợi ý Liên hệ bản thân (Sinh viên kỹ thuật / ATTT KMA)
                          </div>
                          <p className="leading-relaxed text-stone-800 dark:text-indigo-100 whitespace-pre-line">
                            {activeEssay.studentReflection}
                          </p>
                        </div>
                      )}

                      {/* Citation Box */}
                      <CitationBox
                        chapterSection={activeEssay.citation.chapterSection}
                        printedPage={activeEssay.citation.printedPage}
                        pageImages={activeEssay.citation.pageImages}
                        quote={activeEssay.citation.keyQuote}
                        status={activeEssay.citation.status}
                        note={activeEssay.citation.note}
                        onOpenTextbook={onOpenTextbook}
                      />
                    </div>
                  </div>
                </div>
              )}
            </section>
          </div>
        </div>
      )}
    </div>
  );
};
