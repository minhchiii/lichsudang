export const MIN_PRINTED_PAGE = 11;
export const MAX_PRINTED_PAGE = 439;

/**
 * Chuẩn hóa URL tài nguyên tĩnh trong `public/` tương thích mọi `BASE_URL`.
 */
export function resolvePublicAssetUrl(relativePath: string): string {
  const base = import.meta.env.BASE_URL || '/';
  const normalizedBase = base.endsWith('/') ? base : `${base}/`;
  const cleanRel = relativePath.replace(/^\/+/, '');
  return `${normalizedBase}${cleanRel}`;
}

/**
 * Định dạng tên ảnh chuẩn cho 1 trang sách in (tr. 11..439 -> /textbook_pages/p011.webp).
 */
export function getTextbookPageImagePath(printedPageNum: number): string {
  const padded = String(printedPageNum).padStart(3, '0');
  return `/textbook_pages/p${padded}.webp`;
}

/**
 * Quy đổi số trang sách in (11..439) sang số trang PDF gốc (1..215).
 */
export function printedPageToPdfPage(printedPageNum: number): number | null {
  if (printedPageNum < MIN_PRINTED_PAGE || printedPageNum > MAX_PRINTED_PAGE) {
    return null;
  }
  if (printedPageNum === 11) {
    return 1;
  }
  return Math.floor((printedPageNum - 8) / 2);
}

/**
 * Trích xuất danh sách số trang sách in hợp lệ (11..439) từ chuỗi `printedPage`
 * như `"256"`, `"256-258"`, `"tr. 11"`, `"7-10"`.
 */
export function parsePrintedPageNumbers(printedPage?: string): number[] {
  if (!printedPage) return [];
  const cleaned = printedPage.trim();

  // Dạng khoảng: "256-258" hoặc "256–258"
  const rangeMatch = cleaned.match(/(\d{1,3})\s*[-–]\s*(\d{1,3})/);
  if (rangeMatch) {
    const start = Number.parseInt(rangeMatch[1], 10);
    const end = Number.parseInt(rangeMatch[2], 10);
    if (!Number.isNaN(start) && !Number.isNaN(end) && end >= start && end - start <= 20) {
      const pages: number[] = [];
      for (let p = start; p <= end; p += 1) {
        if (p >= MIN_PRINTED_PAGE && p <= MAX_PRINTED_PAGE) {
          pages.push(p);
        }
      }
      return pages;
    }
  }

  // Các số riêng lẻ
  const matches = cleaned.match(/\d{1,3}/g);
  if (!matches) return [];
  const unique = new Set<number>();
  for (const m of matches) {
    const num = Number.parseInt(m, 10);
    if (num >= MIN_PRINTED_PAGE && num <= MAX_PRINTED_PAGE) {
      unique.add(num);
    }
  }
  return Array.from(unique).sort((a, b) => a - b);
}

/**
 * Tách số trang từ đường dẫn `/textbook_pages/p256.webp` -> `256`.
 */
export function extractPageNumberFromImagePath(path: string): number | null {
  const match = path.match(/p(\d{3})\.webp$/i);
  if (!match) return null;
  const num = Number.parseInt(match[1], 10);
  if (num >= MIN_PRINTED_PAGE && num <= MAX_PRINTED_PAGE) {
    return num;
  }
  return null;
}

/**
 * Chuẩn hóa danh sách ảnh trang sách từ `pageImages` hoặc suy ngược từ `printedPage`.
 */
export function resolveCitationPageImages(
  pageImages?: string[],
  printedPage?: string
): string[] {
  if (pageImages && pageImages.length > 0) {
    return pageImages;
  }
  const nums = parsePrintedPageNumbers(printedPage);
  return nums.map(getTextbookPageImagePath);
}

/**
 * Kiểm tra xem `printedPage` có rơi vào phần Lời giới thiệu (tr. 7-10) bị thiếu trong PDF scan hay không.
 */
export function isMissingIntroRange(printedPage?: string): boolean {
  if (!printedPage) return false;
  const matches = printedPage.match(/\d{1,3}/g);
  if (!matches) return false;
  const nums = matches.map((m) => Number.parseInt(m, 10));
  return nums.some((n) => n >= 1 && n <= 10) && !nums.some((n) => n >= MIN_PRINTED_PAGE);
}
