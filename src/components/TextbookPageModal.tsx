import React, { useEffect, useState } from 'react';
import {
  AlertCircle,
  BookOpen,
  ChevronLeft,
  ChevronRight,
  RotateCcw,
  X,
  ZoomIn,
  ZoomOut,
} from 'lucide-react';
import {
  extractPageNumberFromImagePath,
  getTextbookPageImagePath,
  isMissingIntroRange,
  MAX_PRINTED_PAGE,
  MIN_PRINTED_PAGE,
  parsePrintedPageNumbers,
  printedPageToPdfPage,
  resolvePublicAssetUrl,
} from '../utils/textbookPages';

export interface TextbookModalState {
  isOpen: boolean;
  title?: string;
  chapterSection?: string;
  printedPage: string;
  pageImages: string[];
  quote?: string;
}

interface TextbookPageModalProps {
  modal: TextbookModalState | null;
  onClose: () => void;
}

const ZOOM_LEVELS = [75, 100, 125, 150, 200] as const;

export const TextbookPageModal: React.FC<TextbookPageModalProps> = ({ modal, onClose }) => {
  const [zoomIndex, setZoomIndex] = useState(1); // 100%
  const [currentPrintedPage, setCurrentPrintedPage] = useState<number | null>(null);
  const [customImagePath, setCustomImagePath] = useState<string | null>(null);
  const [imgError, setImgError] = useState(false);

  useEffect(() => {
    if (!modal || !modal.isOpen) return;
    setZoomIndex(1);
    setImgError(false);

    // Kiểm tra xem có ảnh đặc biệt như p216_essays.webp không
    const specialImg = modal.pageImages.find((img) => img.includes('p216_essays'));
    if (specialImg) {
      setCustomImagePath(specialImg);
      setCurrentPrintedPage(null);
      return;
    }

    setCustomImagePath(null);
    const numsFromImages = modal.pageImages
      .map(extractPageNumberFromImagePath)
      .filter((n): n is number => n !== null);
    const numsFromStr = parsePrintedPageNumbers(modal.printedPage);
    const firstPage = numsFromImages[0] ?? numsFromStr[0] ?? null;
    setCurrentPrintedPage(firstPage);
  }, [modal]);

  useEffect(() => {
    if (!modal?.isOpen) return;
    const handleKeyDown = (e: KeyboardEvent) => {
      if (e.key === 'Escape') {
        onClose();
      } else if (e.key === 'ArrowLeft' && currentPrintedPage && currentPrintedPage > MIN_PRINTED_PAGE) {
        setImgError(false);
        setCurrentPrintedPage(currentPrintedPage - 1);
      } else if (e.key === 'ArrowRight' && currentPrintedPage && currentPrintedPage < MAX_PRINTED_PAGE) {
        setImgError(false);
        setCurrentPrintedPage(currentPrintedPage + 1);
      }
    };
    window.addEventListener('keydown', handleKeyDown);
    return () => window.removeEventListener('keydown', handleKeyDown);
  }, [modal?.isOpen, currentPrintedPage, onClose]);

  if (!modal || !modal.isOpen) return null;

  const zoom = ZOOM_LEVELS[zoomIndex];
  const isIntroMissing = currentPrintedPage === null && !customImagePath && isMissingIntroRange(modal.printedPage);
  const activeImagePath = customImagePath
    ? resolvePublicAssetUrl(customImagePath)
    : currentPrintedPage !== null
      ? resolvePublicAssetUrl(getTextbookPageImagePath(currentPrintedPage))
      : null;

  const pdfPage = currentPrintedPage !== null ? printedPageToPdfPage(currentPrintedPage) : null;

  return (
    <div
      className="fixed inset-0 z-50 flex items-center justify-center bg-stone-950/75 p-2 sm:p-4 backdrop-blur-sm"
      role="dialog"
      aria-modal="true"
      aria-label="Xem trang Giáo trình 2021 gốc"
      onClick={onClose}
    >
      <div
        className="flex h-[92vh] w-full max-w-5xl flex-col overflow-hidden rounded-2xl border border-stone-200 bg-paper-50 shadow-2xl dark:border-stone-700 dark:bg-stone-900"
        onClick={(e) => e.stopPropagation()}
      >
        {/* Header */}
        <div className="flex flex-wrap items-center justify-between gap-3 border-b border-stone-200 bg-white px-4 py-3 dark:border-stone-800 dark:bg-stone-900">
          <div className="flex items-center gap-2.5 min-w-0">
            <div className="flex h-9 w-9 shrink-0 items-center justify-center rounded-lg bg-crimson-100 text-crimson-700 dark:bg-crimson-950 dark:text-crimson-300">
              <BookOpen className="h-5 w-5" />
            </div>
            <div className="min-w-0">
              <h3 className="truncate text-sm font-semibold text-stone-900 dark:text-stone-100 sm:text-base">
                {customImagePath
                  ? 'Giáo trình Lịch sử ĐCSVN (2021) — Tờ Tự luận (PDF tr. 216)'
                  : currentPrintedPage !== null
                    ? `Giáo trình Lịch sử ĐCSVN (2021) — Trang in ${currentPrintedPage}${pdfPage ? ` (PDF tr. ${pdfPage})` : ''}`
                    : `Giáo trình Lịch sử ĐCSVN (2021) — Trang ${modal.printedPage || '?'}`}
              </h3>
              {modal.chapterSection && (
                <p className="truncate text-xs text-stone-500 dark:text-stone-400">
                  {modal.chapterSection}
                </p>
              )}
            </div>
          </div>

          <div className="flex items-center gap-1.5 sm:gap-2">
            {currentPrintedPage !== null && (
              <div className="flex items-center rounded-lg border border-stone-200 bg-paper-50 p-0.5 dark:border-stone-700 dark:bg-stone-800">
                <button
                  type="button"
                  disabled={currentPrintedPage <= MIN_PRINTED_PAGE}
                  onClick={() => {
                    setImgError(false);
                    setCurrentPrintedPage((p) => (p && p > MIN_PRINTED_PAGE ? p - 1 : p));
                  }}
                  className="inline-flex items-center gap-1 rounded-md px-2 py-1 text-xs font-medium text-stone-700 hover:bg-white disabled:opacity-40 dark:text-stone-200 dark:hover:bg-stone-700"
                  title="Trang sách trước (←)"
                >
                  <ChevronLeft className="h-4 w-4" />
                  <span className="hidden sm:inline">Trang trước</span>
                </button>
                <span className="px-2 text-xs font-semibold text-crimson-700 dark:text-crimson-300">
                  tr. {currentPrintedPage}
                </span>
                <button
                  type="button"
                  disabled={currentPrintedPage >= MAX_PRINTED_PAGE}
                  onClick={() => {
                    setImgError(false);
                    setCurrentPrintedPage((p) => (p && p < MAX_PRINTED_PAGE ? p + 1 : p));
                  }}
                  className="inline-flex items-center gap-1 rounded-md px-2 py-1 text-xs font-medium text-stone-700 hover:bg-white disabled:opacity-40 dark:text-stone-200 dark:hover:bg-stone-700"
                  title="Trang sách sau (→)"
                >
                  <span className="hidden sm:inline">Trang sau</span>
                  <ChevronRight className="h-4 w-4" />
                </button>
              </div>
            )}

            <div className="flex items-center rounded-lg border border-stone-200 bg-paper-50 p-0.5 dark:border-stone-700 dark:bg-stone-800">
              <button
                type="button"
                disabled={zoomIndex <= 0}
                onClick={() => setZoomIndex((i) => Math.max(0, i - 1))}
                className="rounded-md p-1.5 text-stone-700 hover:bg-white disabled:opacity-40 dark:text-stone-200 dark:hover:bg-stone-700"
                title="Thu nhỏ"
              >
                <ZoomOut className="h-4 w-4" />
              </button>
              <span className="min-w-[3rem] text-center text-xs font-semibold text-stone-700 dark:text-stone-200">
                {zoom}%
              </span>
              <button
                type="button"
                disabled={zoomIndex >= ZOOM_LEVELS.length - 1}
                onClick={() => setZoomIndex((i) => Math.min(ZOOM_LEVELS.length - 1, i + 1))}
                className="rounded-md p-1.5 text-stone-700 hover:bg-white disabled:opacity-40 dark:text-stone-200 dark:hover:bg-stone-700"
                title="Phóng to"
              >
                <ZoomIn className="h-4 w-4" />
              </button>
              <button
                type="button"
                onClick={() => setZoomIndex(1)}
                className="rounded-md p-1.5 text-stone-500 hover:bg-white dark:text-stone-400 dark:hover:bg-stone-700"
                title="Đặt lại 100%"
              >
                <RotateCcw className="h-3.5 w-3.5" />
              </button>
            </div>

            <button
              type="button"
              onClick={onClose}
              className="rounded-lg p-1.5 text-stone-500 hover:bg-stone-100 hover:text-stone-800 dark:text-stone-400 dark:hover:bg-stone-800 dark:hover:text-stone-100"
              aria-label="Đóng"
            >
              <X className="h-5 w-5" />
            </button>
          </div>
        </div>

        {/* Quote reference bar */}
        {modal.quote && (
          <div className="border-b border-amber-200/80 bg-amber-50/70 px-4 py-2.5 text-xs sm:text-sm text-stone-800 dark:border-amber-900/50 dark:bg-amber-950/30 dark:text-amber-100">
            <span className="font-semibold text-amber-800 dark:text-amber-300">
              Đoạn trích đối chiếu:{' '}
            </span>
            <span className="font-serif italic">“{modal.quote}”</span>
          </div>
        )}

        {/* Image viewport */}
        <div className="flex-1 overflow-auto bg-stone-200/80 p-3 sm:p-6 dark:bg-stone-950">
          {isIntroMissing ? (
            <div className="mx-auto mt-10 max-w-lg rounded-xl border border-amber-300 bg-amber-50 p-6 text-center dark:border-amber-800 dark:bg-amber-950/50">
              <AlertCircle className="mx-auto mb-3 h-10 w-10 text-amber-600 dark:text-amber-400" />
              <h4 className="text-base font-semibold text-stone-900 dark:text-stone-100">
                Trang {modal.printedPage} thuộc phần Lời giới thiệu (không có trong bản PDF scan)
              </h4>
              <p className="mt-2 text-sm text-stone-600 dark:text-stone-300">
                Bản scan Giáo trình 2021 lưu trữ bắt đầu từ trang in <strong>11</strong> (Chương nhập môn) đến trang <strong>439</strong>. Phần Lời giới thiệu (tr. 7–10) không có ảnh chụp trong tệp PDF nguồn.
              </p>
            </div>
          ) : !activeImagePath || imgError ? (
            <div className="mx-auto mt-10 max-w-lg rounded-xl border border-stone-300 bg-white p-6 text-center dark:border-stone-700 dark:bg-stone-900">
              <AlertCircle className="mx-auto mb-3 h-10 w-10 text-crimson-600 dark:text-crimson-400" />
              <h4 className="text-base font-semibold text-stone-900 dark:text-stone-100">
                Chưa tải được ảnh trang sách gốc
              </h4>
              <p className="mt-2 text-sm text-stone-600 dark:text-stone-300">
                Không tìm thấy tệp ảnh tại{' '}
                <code className="rounded bg-stone-100 px-1.5 py-0.5 text-xs dark:bg-stone-800">
                  {activeImagePath ?? 'public/textbook_pages/'}
                </code>
                . Nếu dữ liệu trang sách đang được xử lý, vui lòng thử lại sau.
              </p>
            </div>
          ) : (
            <div className="flex justify-center">
              <img
                src={activeImagePath}
                alt={`Trang sách giáo trình ${currentPrintedPage ?? 'p216'}`}
                onError={() => setImgError(true)}
                style={{ width: `${zoom}%`, maxWidth: 'none' }}
                className="rounded-lg border border-stone-300 bg-white shadow-lg transition-all duration-150 dark:border-stone-700"
              />
            </div>
          )}
        </div>
      </div>
    </div>
  );
};
