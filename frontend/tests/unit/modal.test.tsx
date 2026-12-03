import { fireEvent, render, screen } from '@testing-library/react';
import { describe, expect, it, vi } from 'vitest';
import { Modal } from '../../src/components/Modal';

describe('Modal Escape handling', () => {
  it('closes only once when Escape bubbles from the dialog', () => {
    const onClose = vi.fn();
    render(<Modal title="Test dialog" onClose={onClose}>Content</Modal>);

    fireEvent.keyDown(screen.getByRole('dialog'), { key: 'Escape' });

    expect(onClose).toHaveBeenCalledTimes(1);
  });

  it('uses the latest close callback for the window handler', () => {
    const first = vi.fn();
    const latest = vi.fn();
    const { rerender } = render(<Modal title="Test dialog" onClose={first}>Content</Modal>);
    rerender(<Modal title="Test dialog" onClose={latest}>Content</Modal>);

    fireEvent.keyDown(window, { key: 'Escape' });

    expect(first).not.toHaveBeenCalled();
    expect(latest).toHaveBeenCalledTimes(1);
  });
});