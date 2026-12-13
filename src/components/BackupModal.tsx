import React, { useRef, useState } from 'react';
import { AlertTriangle, CheckCircle2, Download, RotateCcw, Upload, X } from 'lucide-react';
import type { UserStudyProgress } from '../types/schema';
import {
  createDefaultProgress,
  exportProgressAsJson,
  parseImportedProgress,
} from '../utils/storage';

interface BackupModalProps {
  isOpen: boolean;
  onClose: () => void;
  progress: UserStudyProgress;
  onReplaceProgress: (next: UserStudyProgress) => void;
}

export const BackupModal: React.FC<BackupModalProps> = ({
  isOpen,
  onClose,
  progress,
  onReplaceProgress,
}) => {
  const fileInputRef = useRef<HTMLInputElement | null>(null);
  const [statusMsg, setStatusMsg] = useState<{ type: 'ok' | 'err'; text: string } | null>(null);
  const [confirmReset, setConfirmReset] = useState(false);

  if (!isOpen) return null;

  const totalAttempted = Object.keys(progress.questionStats).length;
  const totalEssays = Object.keys(progress.essayProgress).length;

  const handleFileChange = async (e: React.ChangeEvent<HTMLInputElement>) => {
    const file = e.target.files?.[0];
    if (!file) return;
    try {
      const text = await file.text();
      const res = parseImportedProgress(text);
      if (res.ok && res.progress) {
        onReplaceProgress(res.progress);
        setStatusMsg({
          type: 'ok',
          text: `Đã khôi phục thành công (${Object.keys(res.progress.questionStats).length} câu đã làm, ${res.progress.examHistory.length} lượt thi).`,
        });
      } else {
        setStatusMsg({ type: 'err', text: res.error ?? 'File không hợp lệ.' });
      }
    } catch {
      setStatusMsg({ type: 'err', text: 'Không đọc được file đã chọn.' });
    } finally {
      e.target.value = '';
    }
  };

  return (
    <div
      className="fixed inset-0 z-50 flex items-center justify-center bg-stone-950/70 p-4 backdrop-blur-sm"
      role="dialog"
      aria-modal="true"
      aria-label="Sao lưu và khôi phục tiến độ"
      onClick={onClose}
    >
      <div
        className="w-full max-w-lg rounded-2xl border border-stone-200 bg-white p-5 shadow-2xl dark:border-stone-700 dark:bg-stone-900"
        onClick={(e) => e.stopPropagation()}
      >
        <div className="flex items-center justify-between border-b border-stone-200 pb-3 dark:border-stone-800">
          <h3 className="text-base font-bold text-stone-900 dark:text-stone-100">
            Sao lưu & Khôi phục tiến độ ôn thi
          </h3>
          <button
            type="button"
            onClick={onClose}
            className="rounded-lg p-1 text-stone-400 hover:bg-stone-100 hover:text-stone-700 dark:hover:bg-stone-800"
          >
            <X className="h-5 w-5" />
          </button>
        </div>

        <div className="mt-4 space-y-4 text-sm">
          <div className="rounded-xl border border-stone-200 bg-paper-50 p-3.5 dark:border-stone-800 dark:bg-stone-800/50">
            <p className="font-medium text-stone-800 dark:text-stone-200">
              Trạng thái lưu trên trình duyệt hiện tại:
            </p>
            <ul className="mt-1.5 grid grid-cols-2 gap-1.5 text-xs text-stone-600 dark:text-stone-400">
              <li>• Câu trắc nghiệm đã làm: <strong>{totalAttempted}</strong></li>
              <li>• Câu đánh dấu sao: <strong>{progress.starredQuestionIds.length}</strong></li>
              <li>• Lượt thi thử đã lưu: <strong>{progress.examHistory.length}</strong></li>
              <li>• Câu tự luận / Flashcard: <strong>{totalEssays} / {progress.flashcardKnownIds.length}</strong></li>
            </ul>
          </div>

          <div className="grid grid-cols-1 gap-3 sm:grid-cols-2">
            <button
              type="button"
              onClick={() => {
                exportProgressAsJson(progress);
                setStatusMsg({
                  type: 'ok',
                  text: 'Đã xuất file JSON backup tiến độ học.',
                });
              }}
              className="flex items-center justify-center gap-2 rounded-xl bg-crimson-700 px-4 py-2.5 font-semibold text-white transition hover:bg-crimson-800"
            >
              <Download className="h-4 w-4" />
              Xuất file Backup (.json)
            </button>

            <button
              type="button"
              onClick={() => fileInputRef.current?.click()}
              className="flex items-center justify-center gap-2 rounded-xl border border-stone-300 bg-white px-4 py-2.5 font-semibold text-stone-800 transition hover:bg-stone-50 dark:border-stone-700 dark:bg-stone-800 dark:text-stone-100 dark:hover:bg-stone-700"
            >
              <Upload className="h-4 w-4" />
              Nhập file Backup (.json)
            </button>
            <input
              ref={fileInputRef}
              type="file"
              accept="application/json,.json"
              onChange={handleFileChange}
              className="hidden"
            />
          </div>

          {statusMsg && (
            <div
              className={`flex items-start gap-2 rounded-xl border p-3 text-xs ${
                statusMsg.type === 'ok'
                  ? 'border-emerald-200 bg-emerald-50 text-emerald-800 dark:border-emerald-800 dark:bg-emerald-950/40 dark:text-emerald-200'
                  : 'border-red-200 bg-red-50 text-red-800 dark:border-red-800 dark:bg-red-950/40 dark:text-red-200'
              }`}
            >
              {statusMsg.type === 'ok' ? (
                <CheckCircle2 className="mt-0.5 h-4 w-4 shrink-0" />
              ) : (
                <AlertTriangle className="mt-0.5 h-4 w-4 shrink-0" />
              )}
              <span>{statusMsg.text}</span>
            </div>
          )}

          <div className="border-t border-stone-200 pt-3 dark:border-stone-800">
            {!confirmReset ? (
              <button
                type="button"
                onClick={() => setConfirmReset(true)}
                className="inline-flex items-center gap-1.5 text-xs font-medium text-stone-500 hover:text-red-600 dark:text-stone-400 dark:hover:text-red-400"
              >
                <RotateCcw className="h-3.5 w-3.5" />
                Xóa toàn bộ tiến độ để ôn lại từ đầu
              </button>
            ) : (
              <div className="flex flex-wrap items-center justify-between gap-2 rounded-xl border border-red-200 bg-red-50 p-3 dark:border-red-900/60 dark:bg-red-950/30">
                <span className="text-xs font-medium text-red-800 dark:text-red-200">
                  Xác nhận xóa hết thống kê, lịch sử thi và nháp tự luận?
                </span>
                <div className="flex gap-2">
                  <button
                    type="button"
                    onClick={() => setConfirmReset(false)}
                    className="rounded-lg px-2.5 py-1 text-xs font-medium text-stone-600 hover:bg-white dark:text-stone-300 dark:hover:bg-stone-800"
                  >
                    Hủy
                  </button>
                  <button
                    type="button"
                    onClick={() => {
                      const reset = createDefaultProgress();
                      reset.theme = progress.theme;
                      onReplaceProgress(reset);
                      setConfirmReset(false);
                      setStatusMsg({ type: 'ok', text: 'Đã đặt lại toàn bộ tiến độ học.' });
                    }}
                    className="rounded-lg bg-red-600 px-2.5 py-1 text-xs font-semibold text-white hover:bg-red-700"
                  >
                    Xác nhận xóa
                  </button>
                </div>
              </div>
            )}
          </div>
        </div>
      </div>
    </div>
  );
};
