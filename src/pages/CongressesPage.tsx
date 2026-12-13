import React, { useMemo, useState } from 'react';
import {
  BookOpen,
  Calendar,
  Flag,
  LayoutGrid,
  MapPin,
  Play,
  Search,
  Sparkles,
  Table2,
  User,
} from 'lucide-react';
import type { CongressSummary, CongressTag, Question } from '../types/schema';
import { ERA_LABELS } from '../utils/constants';
import { resolveCitationPageImages } from '../utils/textbookPages';

interface CongressesPageProps {
  congresses: CongressSummary[];
  questions: Question[];
  onPracticeCongress: (tag: CongressTag) => void;
  onOpenTextbook: (payload: {
    chapterSection: string;
    printedPage: string;
    pageImages: string[];
    quote: string;
  }) => void;
}

export const CongressesPage: React.FC<CongressesPageProps> = ({
  congresses,
  questions,
  onPracticeCongress,
  onOpenTextbook,
}) => {
  const [viewMode, setViewMode] = useState<'cards' | 'table'>('cards');
  const [eraFilter, setEraFilter] = useState<string>('all');
  const [query, setQuery] = useState('');

  const filtered = useMemo(() => {
    const q = query.trim().toLowerCase();
    return congresses.filter((c) => {
      if (eraFilter !== 'all' && c.era !== eraFilter) return false;
      if (!q) return true;
      return (
        c.name.toLowerCase().includes(q) ||
        c.generalSecretary.toLowerCase().includes(q) ||
        c.location.toLowerCase().includes(q) ||
        c.context.toLowerCase().includes(q) ||
        c.corePolicies.some((p) => p.toLowerCase().includes(q)) ||
        c.breakthroughs.some((b) => b.toLowerCase().includes(q)) ||
        String(c.year).includes(q)
      );
    });
  }, [congresses, eraFilter, query]);

  return (
    <div className="space-y-6">
      {/* Header */}
      <div className="rounded-2xl border border-stone-200 bg-white p-5 shadow-sm dark:border-stone-800 dark:bg-stone-900">
        <div className="flex flex-wrap items-center justify-between gap-4">
          <div>
            <div className="inline-flex items-center gap-1.5 rounded-full bg-crimson-50 px-3 py-1 text-xs font-semibold text-crimson-700 dark:bg-crimson-950/60 dark:text-crimson-300">
              <Flag className="h-3.5 w-3.5" />
              Chuyên đề trọng tâm (~70% câu hỏi thi KMA)
            </div>
            <h1 className="mt-2 font-serif text-xl sm:text-2xl font-bold text-stone-900 dark:text-stone-100">
              Hệ Thống Hóa 13 Kỳ Đại Hội Đảng (I → XIII)
            </h1>
            <p className="mt-1 text-sm text-stone-500 dark:text-stone-400">
              Nắm chắc năm tổ chức, địa điểm, Tổng Bí thư, đột phá chiến lược và bấm luyện ngay bộ câu hỏi trắc nghiệm từng kỳ Đại hội.
            </p>
          </div>

          <div className="flex items-center rounded-xl border border-stone-200 bg-paper-50 p-1 dark:border-stone-700 dark:bg-stone-800">
            <button
              type="button"
              onClick={() => setViewMode('cards')}
              className={`inline-flex items-center gap-1.5 rounded-lg px-3 py-1.5 text-xs font-semibold transition ${
                viewMode === 'cards'
                  ? 'bg-white text-crimson-700 shadow-sm dark:bg-stone-900 dark:text-crimson-300'
                  : 'text-stone-600 dark:text-stone-300'
              }`}
            >
              <LayoutGrid className="h-3.5 w-3.5" />
              Thẻ chi tiết
            </button>
            <button
              type="button"
              onClick={() => setViewMode('table')}
              className={`inline-flex items-center gap-1.5 rounded-lg px-3 py-1.5 text-xs font-semibold transition ${
                viewMode === 'table'
                  ? 'bg-white text-crimson-700 shadow-sm dark:bg-stone-900 dark:text-crimson-300'
                  : 'text-stone-600 dark:text-stone-300'
              }`}
            >
              <Table2 className="h-3.5 w-3.5" />
              Bảng tổng hợp
            </button>
          </div>
        </div>

        {/* Filters */}
        <div className="mt-4 flex flex-col gap-3 sm:flex-row sm:items-center sm:justify-between">
          <div className="flex flex-wrap gap-1.5">
            {[
              { id: 'all', label: 'Tất cả 13 kỳ' },
              { id: 'truoc-1945', label: 'Trước 1945' },
              { id: 'khang-chien-1945-1975', label: '1945–1975' },
              { id: 'ca-nuoc-xhcn-1975-1985', label: '1975–1985' },
              { id: 'doi-moi-1986-nay', label: 'Đổi mới 1986–nay' },
            ].map((era) => (
              <button
                key={era.id}
                type="button"
                onClick={() => setEraFilter(era.id)}
                className={`rounded-lg px-3 py-1.5 text-xs font-semibold transition ${
                  eraFilter === era.id
                    ? 'bg-crimson-700 text-white'
                    : 'bg-stone-100 text-stone-700 hover:bg-stone-200 dark:bg-stone-800 dark:text-stone-300 dark:hover:bg-stone-700'
                }`}
              >
                {era.label}
              </button>
            ))}
          </div>

          <div className="relative sm:w-72">
            <Search className="pointer-events-none absolute left-3 top-2.5 h-4 w-4 text-stone-400" />
            <input
              type="text"
              value={query}
              onChange={(e) => setQuery(e.target.value)}
              placeholder="Lọc năm, Tổng Bí thư, từ khóa..."
              className="w-full rounded-xl border border-stone-200 bg-paper-50 py-2 pl-9 pr-3 text-xs sm:text-sm text-stone-900 placeholder:text-stone-400 focus:border-crimson-400 focus:outline-none dark:border-stone-700 dark:bg-stone-800 dark:text-stone-100"
            />
          </div>
        </div>
      </div>

      {filtered.length === 0 ? (
        <div className="rounded-2xl border border-stone-200 bg-white p-8 text-center text-sm text-stone-500 dark:border-stone-800 dark:bg-stone-900 dark:text-stone-400">
          Không tìm thấy dữ liệu Đại hội khớp bộ lọc hiện tại.
        </div>
      ) : viewMode === 'table' ? (
        <div className="overflow-x-auto rounded-2xl border border-stone-200 bg-white shadow-sm dark:border-stone-800 dark:bg-stone-900">
          <table className="min-w-full divide-y divide-stone-200 text-left text-xs sm:text-sm dark:divide-stone-800">
            <thead className="bg-paper-100 text-xs font-bold uppercase text-stone-700 dark:bg-stone-800 dark:text-stone-200">
              <tr>
                <th className="px-4 py-3">Kỳ ĐH</th>
                <th className="px-4 py-3">Thời gian &amp; Địa điểm</th>
                <th className="px-4 py-3">Tổng Bí thư</th>
                <th className="px-4 py-3">Đột phá / Từ khóa thi</th>
                <th className="px-4 py-3 text-right">Thao tác</th>
              </tr>
            </thead>
            <tbody className="divide-y divide-stone-100 dark:divide-stone-800">
              {filtered.map((c) => {
                const qCount = questions.filter((q) => q.congressTags.includes(c.id)).length;
                return (
                  <tr
                    key={c.id}
                    className="hover:bg-paper-50/80 dark:hover:bg-stone-800/40"
                  >
                    <td className="whitespace-nowrap px-4 py-3 align-top">
                      <span className="inline-flex h-7 items-center rounded-lg bg-crimson-100 px-2.5 font-bold text-crimson-800 dark:bg-crimson-950 dark:text-crimson-300">
                        ĐH {c.romanNumeral}
                      </span>
                      <div className="mt-1 text-[11px] text-stone-500">{c.partyNameAtTime}</div>
                    </td>
                    <td className="px-4 py-3 align-top">
                      <div className="font-semibold text-stone-900 dark:text-stone-100">
                        {c.time}
                      </div>
                      <div className="text-xs text-stone-500 dark:text-stone-400">{c.location}</div>
                    </td>
                    <td className="px-4 py-3 align-top font-medium text-stone-800 dark:text-stone-200">
                      {c.generalSecretary}
                    </td>
                    <td className="px-4 py-3 align-top">
                      <ul className="list-disc space-y-1 pl-4 text-xs text-stone-700 dark:text-stone-300">
                        {c.breakthroughs.map((b, idx) => (
                          <li key={idx}>{b}</li>
                        ))}
                      </ul>
                    </td>
                    <td className="whitespace-nowrap px-4 py-3 align-top text-right space-y-1.5">
                      <div>
                        <button
                          type="button"
                          disabled={qCount === 0}
                          onClick={() => onPracticeCongress(c.id)}
                          className="inline-flex items-center gap-1 rounded-lg bg-crimson-700 px-2.5 py-1.5 text-xs font-semibold text-white hover:bg-crimson-800 disabled:opacity-40"
                        >
                          <Play className="h-3 w-3 fill-current" />
                          Luyện ({qCount})
                        </button>
                      </div>
                      <div>
                        <button
                          type="button"
                          onClick={() =>
                            onOpenTextbook({
                              chapterSection: c.citation.chapterSection,
                              printedPage: c.citation.printedPage,
                              pageImages: resolveCitationPageImages(
                                c.citation.pageImages,
                                c.citation.printedPage
                              ),
                              quote: c.breakthroughs[0] ?? c.context,
                            })
                          }
                          className="inline-flex items-center gap-1 text-xs font-medium text-crimson-700 hover:underline dark:text-crimson-400"
                        >
                          <BookOpen className="h-3 w-3" />
                          tr. {c.citation.printedPage}
                        </button>
                      </div>
                    </td>
                  </tr>
                );
              })}
            </tbody>
          </table>
        </div>
      ) : (
        <div className="grid grid-cols-1 gap-4 lg:grid-cols-2">
          {filtered.map((c) => {
            const qCount = questions.filter((q) => q.congressTags.includes(c.id)).length;
            return (
              <article
                key={c.id}
                className="flex flex-col justify-between rounded-2xl border border-stone-200 bg-white p-5 shadow-sm transition hover:border-crimson-300 dark:border-stone-800 dark:bg-stone-900 dark:hover:border-crimson-800"
              >
                <div>
                  <div className="flex flex-wrap items-start justify-between gap-2">
                    <div className="flex items-center gap-2.5">
                      <span className="flex h-11 w-11 shrink-0 items-center justify-center rounded-xl bg-crimson-700 font-serif text-base font-bold text-amber-200 shadow-sm">
                        {c.romanNumeral}
                      </span>
                      <div>
                        <h2 className="text-base font-bold text-stone-900 dark:text-stone-100">
                          {c.name}
                        </h2>
                        <div className="text-xs font-medium text-crimson-700 dark:text-crimson-400">
                          {c.partyNameAtTime} • {ERA_LABELS[c.era] ?? c.era}
                        </div>
                      </div>
                    </div>

                    <span className="rounded-lg bg-amber-100 px-2.5 py-1 text-xs font-bold text-amber-900 dark:bg-amber-950/60 dark:text-amber-300">
                      {c.year}
                    </span>
                  </div>

                  {/* Metadata */}
                  <div className="mt-4 grid grid-cols-1 gap-2 rounded-xl bg-paper-50 p-3 text-xs sm:grid-cols-3 dark:bg-stone-800/60">
                    <div className="flex items-start gap-1.5">
                      <Calendar className="mt-0.5 h-3.5 w-3.5 shrink-0 text-crimson-600" />
                      <div>
                        <div className="text-stone-400">Thời gian</div>
                        <div className="font-semibold text-stone-800 dark:text-stone-200">
                          {c.time}
                        </div>
                      </div>
                    </div>
                    <div className="flex items-start gap-1.5">
                      <MapPin className="mt-0.5 h-3.5 w-3.5 shrink-0 text-crimson-600" />
                      <div>
                        <div className="text-stone-400">Địa điểm</div>
                        <div className="font-semibold text-stone-800 dark:text-stone-200">
                          {c.location}
                        </div>
                      </div>
                    </div>
                    <div className="flex items-start gap-1.5">
                      <User className="mt-0.5 h-3.5 w-3.5 shrink-0 text-crimson-600" />
                      <div>
                        <div className="text-stone-400">Tổng Bí thư</div>
                        <div className="font-semibold text-stone-800 dark:text-stone-200">
                          {c.generalSecretary}
                        </div>
                      </div>
                    </div>
                  </div>

                  <p className="mt-3 text-xs sm:text-sm leading-relaxed text-stone-600 dark:text-stone-300">
                    <strong className="text-stone-800 dark:text-stone-100">Bối cảnh: </strong>
                    {c.context}
                  </p>

                  <div className="mt-3">
                    <div className="text-xs font-bold uppercase tracking-wider text-stone-500 dark:text-stone-400">
                      Chủ trương &amp; Đường lối cốt lõi
                    </div>
                    <ul className="mt-1.5 list-disc space-y-1 pl-4 text-xs sm:text-sm text-stone-700 dark:text-stone-300">
                      {c.corePolicies.map((p, idx) => (
                        <li key={idx}>{p}</li>
                      ))}
                    </ul>
                  </div>

                  {c.breakthroughs.length > 0 && (
                    <div className="mt-3 rounded-xl border border-amber-200 bg-amber-50/70 p-3 dark:border-amber-900/50 dark:bg-amber-950/30">
                      <div className="flex items-center gap-1.5 text-xs font-bold text-amber-800 dark:text-amber-300">
                        <Sparkles className="h-3.5 w-3.5" />
                        Điểm đột phá / Từ khóa hay thi KMA
                      </div>
                      <ul className="mt-1.5 list-disc space-y-1 pl-4 text-xs text-stone-800 dark:text-amber-100">
                        {c.breakthroughs.map((b, idx) => (
                          <li key={idx}>{b}</li>
                        ))}
                      </ul>
                    </div>
                  )}
                </div>

                <div className="mt-4 flex flex-wrap items-center justify-between gap-2 border-t border-stone-100 pt-3 dark:border-stone-800">
                  <button
                    type="button"
                    onClick={() =>
                      onOpenTextbook({
                        chapterSection: c.citation.chapterSection,
                        printedPage: c.citation.printedPage,
                        pageImages: resolveCitationPageImages(
                          c.citation.pageImages,
                          c.citation.printedPage
                        ),
                        quote: c.breakthroughs[0] ?? c.corePolicies[0] ?? c.context,
                      })
                    }
                    className="inline-flex items-center gap-1.5 rounded-lg border border-stone-200 px-3 py-1.5 text-xs font-semibold text-stone-700 hover:bg-stone-50 dark:border-stone-700 dark:text-stone-200 dark:hover:bg-stone-800"
                  >
                    <BookOpen className="h-3.5 w-3.5 text-crimson-600" />
                    Xem trang sách (tr. {c.citation.printedPage})
                  </button>

                  <button
                    type="button"
                    disabled={qCount === 0}
                    onClick={() => onPracticeCongress(c.id)}
                    className="inline-flex items-center gap-1.5 rounded-xl bg-crimson-700 px-3.5 py-1.5 text-xs font-bold text-white shadow-sm hover:bg-crimson-800 disabled:opacity-40"
                  >
                    <Play className="h-3.5 w-3.5 fill-current" />
                    Luyện trắc nghiệm ĐH {c.romanNumeral} ({qCount} câu)
                  </button>
                </div>
              </article>
            );
          })}
        </div>
      )}
    </div>
  );
};
