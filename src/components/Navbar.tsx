import React, { useState } from 'react';
import {
  BookOpenCheck,
  Database,
  FileText,
  Flag,
  LayoutDashboard,
  Layers,
  Menu,
  Moon,
  Search,
  Sun,
  X,
} from 'lucide-react';
import type { AppTab } from './GlobalSearchModal';

interface NavbarProps {
  activeTab: AppTab;
  onSelectTab: (tab: AppTab) => void;
  theme: 'light' | 'dark';
  onToggleTheme: () => void;
  onOpenSearch: () => void;
  onOpenBackup: () => void;
}

const NAV_ITEMS: { id: AppTab; label: string; icon: React.ComponentType<{ className?: string }> }[] = [
  { id: 'dashboard', label: 'Tổng quan', icon: LayoutDashboard },
  { id: 'quiz', label: 'Trắc nghiệm & Thi thử', icon: BookOpenCheck },
  { id: 'congresses', label: '13 Kỳ Đại hội', icon: Flag },
  { id: 'flashcards', label: 'Flashcard & Timeline', icon: Layers },
  { id: 'essays', label: 'Tự luận & So sánh', icon: FileText },
];

export const Navbar: React.FC<NavbarProps> = ({
  activeTab,
  onSelectTab,
  theme,
  onToggleTheme,
  onOpenSearch,
  onOpenBackup,
}) => {
  const [mobileOpen, setMobileOpen] = useState(false);

  return (
    <header className="sticky top-0 z-40 border-b border-stone-200/80 bg-white/95 backdrop-blur-md dark:border-stone-800 dark:bg-stone-900/95">
      <div className="mx-auto flex max-w-7xl items-center justify-between gap-3 px-4 py-2.5 sm:px-6">
        {/* Brand */}
        <button
          type="button"
          onClick={() => {
            onSelectTab('dashboard');
            setMobileOpen(false);
          }}
          className="flex items-center gap-2.5 text-left"
        >
          <div className="flex h-9 w-9 items-center justify-center rounded-xl bg-gradient-to-br from-crimson-700 to-crimson-900 text-amber-300 shadow-sm">
            <span className="font-serif text-base font-bold">Đ</span>
          </div>
          <div className="leading-tight">
            <div className="text-sm font-bold tracking-tight text-stone-900 dark:text-stone-100">
              Ôn Thi Lịch Sử Đảng
            </div>
            <div className="text-[11px] font-medium text-crimson-700 dark:text-crimson-400">
              KMA • Giáo trình chuẩn 2021
            </div>
          </div>
        </button>

        {/* Desktop Nav */}
        <nav className="hidden lg:flex items-center gap-1" aria-label="Điều hướng chính">
          {NAV_ITEMS.map((item) => {
            const Icon = item.icon;
            const active = activeTab === item.id;
            return (
              <button
                key={item.id}
                type="button"
                onClick={() => onSelectTab(item.id)}
                className={`inline-flex items-center gap-1.5 rounded-lg px-3 py-2 text-sm font-medium transition ${
                  active
                    ? 'bg-crimson-50 text-crimson-800 dark:bg-crimson-950/70 dark:text-crimson-200'
                    : 'text-stone-600 hover:bg-stone-100 hover:text-stone-900 dark:text-stone-300 dark:hover:bg-stone-800 dark:hover:text-stone-100'
                }`}
              >
                <Icon className="h-4 w-4" />
                <span>{item.label}</span>
              </button>
            );
          })}
        </nav>

        {/* Right actions */}
        <div className="flex items-center gap-1.5 sm:gap-2">
          <button
            type="button"
            onClick={onOpenSearch}
            className="inline-flex items-center gap-1.5 rounded-lg border border-stone-200 bg-paper-50 px-2.5 py-1.5 text-xs font-medium text-stone-600 transition hover:border-crimson-300 hover:text-crimson-700 dark:border-stone-700 dark:bg-stone-800 dark:text-stone-300 dark:hover:border-crimson-700"
            title="Tìm kiếm toàn văn (Ctrl+K)"
          >
            <Search className="h-4 w-4" />
            <span className="hidden sm:inline">Tìm nhanh</span>
            <kbd className="hidden md:inline rounded bg-stone-200/70 px-1.5 py-0.5 text-[10px] font-semibold text-stone-600 dark:bg-stone-700 dark:text-stone-300">
              Ctrl+K
            </kbd>
          </button>

          <button
            type="button"
            onClick={onOpenBackup}
            className="rounded-lg border border-stone-200 bg-white p-2 text-stone-600 transition hover:bg-stone-100 hover:text-stone-900 dark:border-stone-700 dark:bg-stone-800 dark:text-stone-300 dark:hover:bg-stone-700"
            title="Sao lưu / Khôi phục tiến độ"
            aria-label="Sao lưu và khôi phục"
          >
            <Database className="h-4 w-4" />
          </button>

          <button
            type="button"
            onClick={onToggleTheme}
            className="rounded-lg border border-stone-200 bg-white p-2 text-stone-600 transition hover:bg-stone-100 hover:text-stone-900 dark:border-stone-700 dark:bg-stone-800 dark:text-stone-300 dark:hover:bg-stone-700"
            title={theme === 'dark' ? 'Chuyển sang nền sáng' : 'Chuyển sang nền tối'}
            aria-label="Đổi giao diện sáng tối"
          >
            {theme === 'dark' ? <Sun className="h-4 w-4 text-amber-400" /> : <Moon className="h-4 w-4" />}
          </button>

          <button
            type="button"
            onClick={() => setMobileOpen((v) => !v)}
            className="rounded-lg border border-stone-200 p-2 text-stone-700 lg:hidden dark:border-stone-700 dark:text-stone-200"
            aria-label="Mở menu"
          >
            {mobileOpen ? <X className="h-4 w-4" /> : <Menu className="h-4 w-4" />}
          </button>
        </div>
      </div>

      {/* Mobile Nav */}
      {mobileOpen && (
        <nav className="border-t border-stone-200 bg-white px-4 py-2 lg:hidden dark:border-stone-800 dark:bg-stone-900">
          <div className="grid grid-cols-1 gap-1">
            {NAV_ITEMS.map((item) => {
              const Icon = item.icon;
              const active = activeTab === item.id;
              return (
                <button
                  key={item.id}
                  type="button"
                  onClick={() => {
                    onSelectTab(item.id);
                    setMobileOpen(false);
                  }}
                  className={`flex items-center gap-2.5 rounded-lg px-3 py-2.5 text-sm font-medium ${
                    active
                      ? 'bg-crimson-50 text-crimson-800 dark:bg-crimson-950/70 dark:text-crimson-200'
                      : 'text-stone-700 hover:bg-stone-100 dark:text-stone-300 dark:hover:bg-stone-800'
                  }`}
                >
                  <Icon className="h-4 w-4" />
                  <span>{item.label}</span>
                </button>
              );
            })}
          </div>
        </nav>
      )}
    </header>
  );
};
