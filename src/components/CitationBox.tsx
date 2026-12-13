import React from 'react';
import {
  AlertTriangle,
  BookOpen,
  CheckCircle2,
  HelpCircle,
  Lightbulb,
} from 'lucide-react';
import type { CitationStatus } from '../types/schema';
import { resolveCitationPageImages } from '../utils/textbookPages';

interface CitationBoxProps {
  explanation?: string;
  correctionNote?: string;
  chapterSection: string;
  printedPage: string;
  pageImages: string[];
  quote: string;
  status: CitationStatus;
  note?: string;
  onOpenTextbook: (payload: {
    chapterSection: string;
    printedPage: string;
    pageImages: string[];
    quote: string;
  }) => void;
}

export const CitationBox: React.FC<CitationBoxProps> = ({
  explanation,
  correctionNote,
  chapterSection,
  printedPage,
  pageImages,
  quote,
  status,
  note,
  onOpenTextbook,
}) => {
  const resolvedImages = resolveCitationPageImages(pageImages, printedPage);
  const canOpenPage = resolvedImages.length > 0 || Boolean(printedPage);

  return (
    <div className="mt-4 space-y-3">
      {/* Cảnh báo đính chính nguồn gốc nếu từng sai đáp án */}
      {correctionNote && (
        <div className="flex items-start gap-2.5 rounded-xl border border-amber-300 bg-amber-50 p-3.5 text-sm text-amber-950 dark:border-amber-800/80 dark:bg-amber-950/40 dark:text-amber-100">
          <AlertTriangle className="mt-0.5 h-4 w-4 shrink-0 text-amber-600 dark:text-amber-400" />
          <div>
            <span className="font-semibold">Lưu ý đính chính tài liệu gốc: </span>
            <span>{correctionNote}</span>
          </div>
        </div>
      )}

      {/* Giải thích chi tiết */}
      {explanation && (
        <div className="rounded-xl border border-emerald-200 bg-emerald-50/70 p-4 dark:border-emerald-900/60 dark:bg-emerald-950/30">
          <div className="mb-1.5 flex items-center gap-2 text-sm font-semibold text-emerald-800 dark:text-emerald-300">
            <Lightbulb className="h-4 w-4 shrink-0" />
            <span>Giải thích chi tiết</span>
          </div>
          <p className="text-sm leading-relaxed text-stone-800 dark:text-stone-200 whitespace-pre-line">
            {explanation}
          </p>
        </div>
      )}

      {/* Khung Trích dẫn Giáo trình 2021 */}
      <div className="rounded-xl border border-stone-200 bg-paper-100/80 p-4 dark:border-stone-700 dark:bg-stone-800/60">
        <div className="flex flex-wrap items-center justify-between gap-2">
          <div className="flex items-center gap-2 text-xs sm:text-sm font-semibold text-crimson-800 dark:text-crimson-300">
            <BookOpen className="h-4 w-4 shrink-0" />
            <span>
              Giáo trình 2021 — {chapterSection || 'Đang cập nhật mục'}
              {printedPage ? `, tr. ${printedPage}` : ''}
            </span>
          </div>

          <div className="flex items-center gap-2">
            {status === 'verified' ? (
              <span className="inline-flex items-center gap-1 rounded-full bg-emerald-100 px-2.5 py-0.5 text-xs font-medium text-emerald-800 dark:bg-emerald-950 dark:text-emerald-300">
                <CheckCircle2 className="h-3.5 w-3.5" />
                Đã xác thực từ sách
              </span>
            ) : (
              <span className="inline-flex items-center gap-1 rounded-full bg-amber-100 px-2.5 py-0.5 text-xs font-medium text-amber-800 dark:bg-amber-950 dark:text-amber-300">
                <HelpCircle className="h-3.5 w-3.5" />
                Cần đối chiếu thêm
              </span>
            )}
          </div>
        </div>

        {quote && (
          <blockquote className="mt-2.5 border-l-4 border-crimson-500 pl-3 font-serif text-sm italic leading-relaxed text-stone-700 dark:border-crimson-400 dark:text-stone-300">
            “{quote}”
          </blockquote>
        )}

        {note && status === 'needs_verification' && (
          <p className="mt-2 text-xs text-amber-800 dark:text-amber-300">
            Ghi chú đối chiếu: {note}
          </p>
        )}

        {canOpenPage && (
          <div className="mt-3 flex justify-end">
            <button
              type="button"
              onClick={() =>
                onOpenTextbook({
                  chapterSection,
                  printedPage,
                  pageImages: resolvedImages,
                  quote,
                })
              }
              className="inline-flex items-center gap-1.5 rounded-lg border border-crimson-300 bg-white px-3 py-1.5 text-xs font-semibold text-crimson-700 shadow-sm transition hover:bg-crimson-50 dark:border-crimson-800 dark:bg-stone-900 dark:text-crimson-300 dark:hover:bg-crimson-950/60"
            >
              <BookOpen className="h-3.5 w-3.5" />
              Xem trang sách gốc {printedPage ? `(tr. ${printedPage})` : ''}
            </button>
          </div>
        )}
      </div>
    </div>
  );
};
