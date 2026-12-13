import type { ChapterId, CongressTag, EssayCategory, FlashcardType } from '../types/schema';

export const OPTION_DISPLAY_LABELS = ['A', 'B', 'C', 'D'] as const;

export const CHAPTER_META: Record<
  ChapterId,
  { title: string; shortTitle: string; range: string; description: string }
> = {
  0: {
    title: 'Chương nhập môn',
    shortTitle: 'Nhập môn',
    range: 'tr. 11–34',
    description: 'Đối tượng, chức năng, nhiệm vụ, nội dung và phương pháp nghiên cứu, học tập Lịch sử Đảng.',
  },
  1: {
    title: 'Chương 1 (1930–1945)',
    shortTitle: 'Chương 1',
    range: 'tr. 35–126',
    description: 'Đảng Cộng sản Việt Nam ra đời và lãnh đạo đấu tranh giành chính quyền (1930–1945).',
  },
  2: {
    title: 'Chương 2 (1945–1975)',
    shortTitle: 'Chương 2',
    range: 'tr. 127–236',
    description: 'Lãnh đạo hai cuộc kháng chiến, hoàn thành giải phóng dân tộc, thống nhất đất nước (1945–1975).',
  },
  3: {
    title: 'Chương 3 (1975–nay)',
    shortTitle: 'Chương 3',
    range: 'tr. 237–434',
    description: 'Lãnh đạo cả nước quá độ lên CNXH và tiến hành công cuộc Đổi mới (1975–nay) & Kết luận.',
  },
};

export const ALL_CONGRESS_TAGS: { tag: CongressTag; label: string; year: string }[] = [
  { tag: 'DH-I', label: 'Đại hội I', year: '1935' },
  { tag: 'DH-II', label: 'Đại hội II', year: '1951' },
  { tag: 'DH-III', label: 'Đại hội III', year: '1960' },
  { tag: 'DH-IV', label: 'Đại hội IV', year: '1976' },
  { tag: 'DH-V', label: 'Đại hội V', year: '1982' },
  { tag: 'DH-VI', label: 'Đại hội VI', year: '1986' },
  { tag: 'DH-VII', label: 'Đại hội VII', year: '1991' },
  { tag: 'DH-VIII', label: 'Đại hội VIII', year: '1996' },
  { tag: 'DH-IX', label: 'Đại hội IX', year: '2001' },
  { tag: 'DH-X', label: 'Đại hội X', year: '2006' },
  { tag: 'DH-XI', label: 'Đại hội XI', year: '2011' },
  { tag: 'DH-XII', label: 'Đại hội XII', year: '2016' },
  { tag: 'DH-XIII', label: 'Đại hội XIII', year: '2021' },
];

export const ESSAY_CATEGORY_LABELS: Record<EssayCategory, string> = {
  'ly-thuyet': 'Lý thuyết trọng tâm',
  'so-sanh': 'Phân tích & So sánh',
  'lien-he-thuc-tien': 'Liên hệ thực tiễn KMA',
  'dai-hoi': 'Chuyên đề Đại hội',
};

export const FLASHCARD_TYPE_LABELS: Record<FlashcardType, string> = {
  'moc-thoi-gian': 'Mốc thời gian',
  'van-kien': 'Văn kiện - Cương lĩnh',
  'dai-hoi': 'Kỳ Đại hội',
  'hoi-nghi-tw': 'Hội nghị Trung ương',
  'nhan-vat-khai-niem': 'Nhân vật & Khái niệm',
};

export const ERA_LABELS: Record<string, string> = {
  'truoc-1945': 'Trước Cách mạng Tháng Tám (1930–1945)',
  'khang-chien-1945-1975': 'Kháng chiến chống Pháp & Mỹ (1945–1975)',
  'ca-nuoc-xhcn-1975-1985': 'Cả nước quá độ lên CNXH (1975–1985)',
  'doi-moi-1986-nay': 'Thời kỳ Đổi mới (1986–nay)',
};
