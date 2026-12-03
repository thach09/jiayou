export interface SplitMeaningResult {
  primary: string;
  note: string | null;
}

const NOTE_PREFIXES = [
  'trước ',
  'dùng ',
  'biểu thị',
  'mang ',
  'thường ',
  'khi ',
  'hoặc ',
  'chỉ ',
  'với ',
  'cùng ',
  'trong ',
  'hỏi ',
  'nhấn mạnh',
  'lượng từ',
  'trợ từ',
  'phó từ',
  'liên từ',
  'đại từ',
  'thán từ',
  'kết hợp',
  'khác ',
  'biến điệu',
  'thanh ',
  'xem ',
  'như ',
  'sau ',
  'đứng ',
  'làm ',
  'nhiều ',
  'ít ',
  'số ',
  'từ ',
  'dạng ',
  'nghĩa ',
  'văn nói',
  'văn viết',
  'khẩu ngữ',
  'trang trọng',
  'lịch sự',
  'phủ định',
  'nghi vấn',
  'so sánh',
  'bổ ngữ',
  'cách nói',
  'ví dụ',
  'vd:',
];

function isExplanatoryParenthetical(inner: string): boolean {
  const normalized = inner.trim().toLowerCase();
  if (!normalized) return false;
  if (normalized.length >= 26) return true;
  if (normalized.includes('·') || normalized.includes(';') || normalized.includes('→')) return true;
  return NOTE_PREFIXES.some((prefix) => normalized.startsWith(prefix));
}

/**
 * Splits a verbose Vietnamese gloss containing grammatical/tonal parenthetical
 * explanations into a clean headline meaning and an optional secondary note.
 * Short semantic clarifications inside parentheses (e.g. "bán (hàng)") stay intact.
 */
export function splitMeaningAndNote(raw?: string | null): SplitMeaningResult {
  const text = (raw ?? '').trim();
  if (!text) {
    return { primary: '', note: null };
  }

  // Extract trailing parenthetical explanation when it acts as a usage/tone note.
  const trailingParenMatch = text.match(/^(.*?)\s*\(([^()]+)\)\s*([.;]?)$/);
  if (trailingParenMatch) {
    const base = trailingParenMatch[1].trim().replace(/[;,]+$/, '').trim();
    const inner = trailingParenMatch[2].trim();
    if (base && isExplanatoryParenthetical(inner)) {
      return { primary: base, note: inner };
    }
  }

  // Handle inline grammar notes formatted after " · " or " — ".
  for (const sep of [' · ', ' — ']) {
    const idx = text.indexOf(sep);
    if (idx > 0) {
      const head = text.slice(0, idx).trim();
      const tail = text.slice(idx + sep.length).trim();
      if (head && tail && (isExplanatoryParenthetical(tail) || text.length > 52)) {
        return { primary: head, note: tail };
      }
    }
  }

  // Trim mid-sentence explanatory parenthetical only if the full gloss is already long.
  if (text.length > 64) {
    const firstParen = text.indexOf('(');
    const closeParen = text.indexOf(')', firstParen + 1);
    if (firstParen > 0 && closeParen > firstParen) {
      const inner = text.slice(firstParen + 1, closeParen).trim();
      const before = text.slice(0, firstParen).trim();
      const after = text.slice(closeParen + 1).trim();
      if (before && isExplanatoryParenthetical(inner)) {
        const primary = after ? `${before} ${after}`.replace(/\s+/g, ' ').trim() : before;
        return { primary, note: inner };
      }
    }
  }

  return { primary: text, note: null };
}
