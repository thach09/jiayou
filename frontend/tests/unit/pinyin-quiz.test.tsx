import { fireEvent, render, screen, waitFor } from '@testing-library/react';
import { beforeEach, describe, expect, it, vi } from 'vitest';
import { PinyinQuiz } from '../../src/features/pinyin/PinyinQuiz';
import { PINYIN_QUIZ_QUESTIONS } from '../../src/features/pinyin/pinyinData';

const mockPractice = vi.fn();

vi.mock('canvas-confetti', () => ({
  default: vi.fn(),
}));

vi.mock('../../src/services/chineseSpeech', () => ({
  speakChinese: vi.fn(() => 'ok'),
  stopChineseSpeech: vi.fn(),
}));

vi.mock('../../src/app/useAuth', () => ({
  useAuth: () => ({
    user: { userId: 7, fullName: 'Học viên Pinyin', role: 'ROLE_USER' },
    requireLogin: vi.fn(),
  }),
}));

vi.mock('../../src/features/companion/useCompanionStore', () => ({
  useCompanion: () => ({
    triggerReaction: vi.fn(),
    rewardBamboo: vi.fn(),
  }),
}));

vi.mock('../../src/features/progress/api', () => ({
  progressApi: {
    practice: (...args: unknown[]) => mockPractice(...args),
  },
}));

describe('PinyinQuiz scoring integrity', () => {
  beforeEach(() => {
    vi.clearAllMocks();
    mockPractice.mockResolvedValue({ success: true, data: { expAwarded: 10 } });
  });

  it('submits exact score without double-counting the final question', async () => {
    render(<PinyinQuiz />);

    for (let i = 0; i < PINYIN_QUIZ_QUESTIONS.length; i += 1) {
      const q = PINYIN_QUIZ_QUESTIONS[i];
      if (q.type === 'TYPE_PINYIN_INPUT') {
        const input = screen.getByPlaceholderText(/Gõ Pinyin/i);
        fireEvent.change(input, { target: { value: 'hao3' } });
        fireEvent.click(screen.getByRole('button', { name: /Kiểm tra/i }));
      } else {
        fireEvent.click(screen.getByRole('button', { name: q.correctAnswer }));
      }

      const nextBtn = screen.getByRole('button', {
        name: i + 1 < PINYIN_QUIZ_QUESTIONS.length ? /Câu tiếp theo/i : /Xem kết quả tổng kết/i,
      });
      fireEvent.click(nextBtn);
    }

    await waitFor(() => {
      expect(mockPractice).toHaveBeenCalledTimes(1);
    });

    expect(mockPractice).toHaveBeenCalledWith({
      targetType: 'PINYIN',
      targetKey: 'pinyin_tones_quiz',
      scoreDelta: PINYIN_QUIZ_QUESTIONS.length,
      isCorrect: true,
    });
    expect(screen.getByText((_, el) => el?.tagName === 'P' && /10\s*\/\s*10 điểm \(100%\)/i.test(el.textContent ?? ''))).toBeTruthy();
  });
});
