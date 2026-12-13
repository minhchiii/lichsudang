import type {
  ComparisonTable,
  CongressSummary,
  EssayQuestion,
  ExamSet,
  FlashcardItem,
  Question,
} from '../types/schema';
import { resolvePublicAssetUrl } from './textbookPages';

export interface AppDataset {
  questions: Question[];
  examSets: ExamSet[];
  essays: EssayQuestion[];
  comparisons: ComparisonTable[];
  congresses: CongressSummary[];
  flashcards: FlashcardItem[];
  missingFiles: string[];
}

async function fetchJsonArray<T>(relativeUrl: string): Promise<{ data: T[]; ok: boolean }> {
  try {
    const res = await fetch(resolvePublicAssetUrl(relativeUrl), { cache: 'no-store' });
    if (!res.ok) {
      return { data: [], ok: false };
    }
    const json: unknown = await res.json();
    if (!Array.isArray(json)) {
      return { data: [], ok: false };
    }
    return { data: json as T[], ok: true };
  } catch {
    return { data: [], ok: false };
  }
}

export async function loadAllDatasets(): Promise<AppDataset> {
  const files = [
    'data/questions.json',
    'data/exam_sets.json',
    'data/essays.json',
    'data/comparisons.json',
    'data/congresses.json',
    'data/flashcards.json',
  ] as const;

  const [questionsRes, examSetsRes, essaysRes, comparisonsRes, congressesRes, flashcardsRes] =
    await Promise.all([
      fetchJsonArray<Question>(files[0]),
      fetchJsonArray<ExamSet>(files[1]),
      fetchJsonArray<EssayQuestion>(files[2]),
      fetchJsonArray<ComparisonTable>(files[3]),
      fetchJsonArray<CongressSummary>(files[4]),
      fetchJsonArray<FlashcardItem>(files[5]),
    ]);

  const missingFiles: string[] = [];
  if (!questionsRes.ok) missingFiles.push('questions.json');
  if (!examSetsRes.ok) missingFiles.push('exam_sets.json');
  if (!essaysRes.ok) missingFiles.push('essays.json');
  if (!comparisonsRes.ok) missingFiles.push('comparisons.json');
  if (!congressesRes.ok) missingFiles.push('congresses.json');
  if (!flashcardsRes.ok) missingFiles.push('flashcards.json');

  return {
    questions: questionsRes.data,
    examSets: examSetsRes.data,
    essays: essaysRes.data,
    comparisons: comparisonsRes.data,
    congresses: [...congressesRes.data].sort((a, b) => a.order - b.order),
    flashcards: flashcardsRes.data,
    missingFiles,
  };
}
