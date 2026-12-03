import { describe, expect, test } from 'vitest';
import { splitMeaningAndNote } from '../../src/lib/meaningDisplay';

describe('splitMeaningAndNote', () => {
  test('separates verbose parenthetical tone/usage notes from headline Vietnamese meaning', () => {
    const res = splitMeaningAndNote('xin chào (khi gặp mặt hoặc bắt đầu trò chuyện)');
    expect(res.primary).toBe('xin chào');
    expect(res.note).toBe('khi gặp mặt hoặc bắt đầu trò chuyện');
  });

  test('separates long tonal/grammar marker notes containing middle dots or arrows', () => {
    const res = splitMeaningAndNote('cân; nửa kilôgam (1 斤 = 500 g · Trung Quốc)');
    expect(res.primary).toBe('cân; nửa kilôgam');
    expect(res.note).toBe('1 斤 = 500 g · Trung Quốc');
  });

  test('keeps short semantic parentheticals inline', () => {
    const res = splitMeaningAndNote('bán (hàng)');
    expect(res.primary).toBe('bán (hàng)');
    expect(res.note).toBeNull();
  });

  test('handles empty and nullish inputs safely', () => {
    expect(splitMeaningAndNote(null)).toEqual({ primary: '', note: null });
    expect(splitMeaningAndNote(undefined)).toEqual({ primary: '', note: null });
    expect(splitMeaningAndNote('   ')).toEqual({ primary: '', note: null });
  });
});
