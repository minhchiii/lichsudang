import React, { useCallback, useEffect, useState } from 'react';
import { Loader2 } from 'lucide-react';
import type {
  CongressTag,
  EssayUserProgress,
  ExamSessionRecord,
  SavedQuizSession,
  UiResumeState,
  UserStudyProgress,
} from './types/schema';
import { loadAllDatasets, type AppDataset } from './utils/dataLoader';
import {
  appendExamHistory,
  deleteSavedQuizSession,
  loadStudyProgress,
  recordQuestionAttempt,
  saveStudyProgress,
  setActiveQuizSessionKey,
  toggleFlashcardKnown,
  toggleStarredQuestion,
  updateEssayUserProgress,
  updateUiResumeState,
  upsertSavedQuizSession,
} from './utils/storage';
import { Navbar } from './components/Navbar';
import { GlobalSearchModal, type AppTab } from './components/GlobalSearchModal';
import { BackupModal } from './components/BackupModal';
import { TextbookPageModal, type TextbookModalState } from './components/TextbookPageModal';
import { DashboardPage } from './pages/DashboardPage';
import { QuizPage, type QuizPresetLaunch } from './pages/QuizPage';
import { CongressesPage } from './pages/CongressesPage';
import { FlashcardsPage } from './pages/FlashcardsPage';
import { EssaysPage } from './pages/EssaysPage';

export const App: React.FC = () => {
  const [progress, setProgress] = useState<UserStudyProgress>(() => loadStudyProgress());
  const [activeTab, setActiveTabState] = useState<AppTab>(
    () => progress.uiState?.activeTab ?? 'dashboard'
  );
  const [dataset, setDataset] = useState<AppDataset | null>(null);

  const [isSearchOpen, setIsSearchOpen] = useState(false);
  const [isBackupOpen, setIsBackupOpen] = useState(false);
  const [textbookModal, setTextbookModal] = useState<TextbookModalState | null>(null);
  const [quizPreset, setQuizPreset] = useState<QuizPresetLaunch | null>(null);
  const [initialEssayId, setInitialEssayId] = useState<string | null>(null);

  const updateProgress = useCallback(
    (updater: (prev: UserStudyProgress) => UserStudyProgress) => {
      setProgress((prev) => {
        const next = updater(prev);
        if (next !== prev) {
          saveStudyProgress(next);
        }
        return next;
      });
    },
    []
  );

  const setActiveTab = useCallback(
    (tab: AppTab) => {
      setActiveTabState(tab);
      updateProgress((prev) => updateUiResumeState(prev, { activeTab: tab }));
    },
    [updateProgress]
  );

  // Tải 6 file JSON từ public/data/
  useEffect(() => {
    let mounted = true;
    loadAllDatasets().then((res) => {
      if (mounted) setDataset(res);
    });
    return () => {
      mounted = false;
    };
  }, []);

  // Đồng bộ Dark/Light mode trên <html>
  useEffect(() => {
    const root = document.documentElement;
    if (progress.theme === 'dark') {
      root.classList.add('dark');
    } else {
      root.classList.remove('dark');
    }
  }, [progress.theme]);

  // Lưu localStorage mỗi khi progress đổi
  useEffect(() => {
    saveStudyProgress(progress);
  }, [progress]);

  // Phím tắt Ctrl+K / Cmd+K mở Global Search
  useEffect(() => {
    const onKeyDown = (e: KeyboardEvent) => {
      if ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === 'k') {
        e.preventDefault();
        setIsSearchOpen((v) => !v);
      }
    };
    window.addEventListener('keydown', onKeyDown);
    return () => window.removeEventListener('keydown', onKeyDown);
  }, []);

  const handleToggleTheme = useCallback(() => {
    updateProgress((prev) => ({
      ...prev,
      theme: prev.theme === 'dark' ? 'light' : 'dark',
    }));
  }, [updateProgress]);

  const handleAnswerAttempt = useCallback(
    (questionId: string, selectedOptionId: string, isCorrect: boolean) => {
      updateProgress((prev) =>
        recordQuestionAttempt(prev, questionId, selectedOptionId, isCorrect)
      );
    },
    [updateProgress]
  );

  const handleToggleStar = useCallback(
    (questionId: string) => {
      updateProgress((prev) => toggleStarredQuestion(prev, questionId));
    },
    [updateProgress]
  );

  const handleCompleteExam = useCallback(
    (record: ExamSessionRecord) => {
      updateProgress((prev) => appendExamHistory(prev, record));
    },
    [updateProgress]
  );

  const handleSaveQuizSession = useCallback(
    (session: SavedQuizSession) => {
      updateProgress((prev) => upsertSavedQuizSession(prev, session, true));
    },
    [updateProgress]
  );

  const handleClearSavedQuizSession = useCallback(
    (sessionKey: string) => {
      updateProgress((prev) => deleteSavedQuizSession(prev, sessionKey));
    },
    [updateProgress]
  );

  const handleSetActiveSessionKey = useCallback(
    (sessionKey: string | null) => {
      updateProgress((prev) => setActiveQuizSessionKey(prev, sessionKey));
    },
    [updateProgress]
  );

  const handleToggleFlashcardKnown = useCallback(
    (id: string) => {
      updateProgress((prev) => toggleFlashcardKnown(prev, id));
    },
    [updateProgress]
  );

  const handleUpdateEssayProgress = useCallback(
    (essayId: string, patch: Partial<EssayUserProgress>) => {
      updateProgress((prev) => updateEssayUserProgress(prev, essayId, patch));
    },
    [updateProgress]
  );

  const handleUpdateUiState = useCallback(
    (patch: Partial<UiResumeState>) => {
      updateProgress((prev) => updateUiResumeState(prev, patch));
    },
    [updateProgress]
  );

  const handleOpenTextbook = useCallback(
    (payload: {
      chapterSection: string;
      printedPage: string;
      pageImages: string[];
      quote: string;
    }) => {
      setTextbookModal({
        isOpen: true,
        chapterSection: payload.chapterSection,
        printedPage: payload.printedPage,
        pageImages: payload.pageImages,
        quote: payload.quote,
      });
    },
    []
  );

  const handleLaunchQuizPreset = useCallback(
    (preset: QuizPresetLaunch) => {
      setQuizPreset(preset);
      setActiveTab('quiz');
    },
    [setActiveTab]
  );

  const handleReplaceProgress = useCallback((next: UserStudyProgress) => {
    saveStudyProgress(next);
    setProgress(next);
    if (next.uiState?.activeTab) {
      setActiveTabState(next.uiState.activeTab);
    }
  }, []);

  return (
    <div className="flex min-h-screen flex-col bg-paper-50 text-stone-900 dark:bg-stone-950 dark:text-stone-100">
      <Navbar
        activeTab={activeTab}
        onSelectTab={setActiveTab}
        theme={progress.theme}
        onToggleTheme={handleToggleTheme}
        onOpenSearch={() => setIsSearchOpen(true)}
        onOpenBackup={() => setIsBackupOpen(true)}
      />

      <main className="mx-auto w-full max-w-7xl flex-1 px-4 py-6 sm:px-6">
        {!dataset ? (
          <div className="flex flex-col items-center justify-center py-24 text-center">
            <Loader2 className="h-9 w-9 animate-spin text-crimson-700 dark:text-crimson-400" />
            <p className="mt-3 text-sm font-medium text-stone-600 dark:text-stone-300">
              Đang tải ngân hàng đề thi &amp; trích dẫn Giáo trình 2021...
            </p>
          </div>
        ) : (
          <>
            {activeTab === 'dashboard' && (
              <DashboardPage
                questions={dataset.questions}
                examSets={dataset.examSets}
                essays={dataset.essays}
                flashcards={dataset.flashcards}
                progress={progress}
                missingFiles={dataset.missingFiles}
                onSelectTab={setActiveTab}
                onLaunchQuizPreset={handleLaunchQuizPreset}
              />
            )}

            {activeTab === 'quiz' && (
              <QuizPage
                questions={dataset.questions}
                examSets={dataset.examSets}
                progress={progress}
                presetLaunch={quizPreset}
                onClearPreset={() => setQuizPreset(null)}
                onToggleStar={handleToggleStar}
                onAnswerAttempt={handleAnswerAttempt}
                onCompleteExam={handleCompleteExam}
                onSaveSession={handleSaveQuizSession}
                onClearSavedSession={handleClearSavedQuizSession}
                onSetActiveSessionKey={handleSetActiveSessionKey}
                onOpenTextbook={handleOpenTextbook}
              />
            )}

            {activeTab === 'congresses' && (
              <CongressesPage
                congresses={dataset.congresses}
                questions={dataset.questions}
                onPracticeCongress={(tag: CongressTag) =>
                  handleLaunchQuizPreset({ type: 'congress-single', congressTag: tag })
                }
                onOpenTextbook={handleOpenTextbook}
              />
            )}

            {activeTab === 'flashcards' && (
              <FlashcardsPage
                flashcards={dataset.flashcards}
                knownIds={progress.flashcardKnownIds}
                uiState={progress.uiState}
                onUpdateUiState={handleUpdateUiState}
                onToggleKnown={handleToggleFlashcardKnown}
                onOpenTextbook={handleOpenTextbook}
              />
            )}

            {activeTab === 'essays' && (
              <EssaysPage
                essays={dataset.essays}
                comparisons={dataset.comparisons}
                essayProgressMap={progress.essayProgress}
                initialEssayId={initialEssayId}
                uiState={progress.uiState}
                onUpdateUiState={handleUpdateUiState}
                onClearInitialEssay={() => setInitialEssayId(null)}
                onUpdateEssayProgress={handleUpdateEssayProgress}
                onOpenTextbook={handleOpenTextbook}
              />
            )}
          </>
        )}
      </main>

      <footer className="border-t border-stone-200/80 bg-white/70 py-4 text-center text-xs text-stone-500 dark:border-stone-800 dark:bg-stone-900/50 dark:text-stone-400">
        <div className="mx-auto max-w-7xl px-4">
          Hệ thống ôn thi Lịch sử Đảng CSVN (KMA) • Nguồn đối chiếu duy nhất:{' '}
          <em>Giáo trình Lịch sử Đảng Cộng sản Việt Nam</em> (NXB Chính trị quốc gia Sự thật, 2021).
        </div>
      </footer>

      {dataset && (
        <GlobalSearchModal
          isOpen={isSearchOpen}
          onClose={() => setIsSearchOpen(false)}
          questions={dataset.questions}
          essays={dataset.essays}
          congresses={dataset.congresses}
          onNavigateToQuestion={(qId) =>
            handleLaunchQuizPreset({ type: 'question-id', questionId: qId })
          }
          onNavigateToEssay={(eId) => {
            setInitialEssayId(eId);
            setActiveTab('essays');
          }}
          onNavigateToCongress={(cId) =>
            handleLaunchQuizPreset({
              type: 'congress-single',
              congressTag: cId as CongressTag,
            })
          }
        />
      )}

      <BackupModal
        isOpen={isBackupOpen}
        onClose={() => setIsBackupOpen(false)}
        progress={progress}
        onReplaceProgress={handleReplaceProgress}
      />

      <TextbookPageModal
        modal={textbookModal}
        onClose={() => setTextbookModal(null)}
      />
    </div>
  );
};

export default App;
