import { describe, it, expect, vi } from 'vitest';
import { renderHook, act } from '@testing-library/react';
import { useDebounce } from '../hooks/useDebounce';

describe('useDebounce', () => {
  it('delays updating debounced value until timeout elapses', () => {
    vi.useFakeTimers();
    const { result, rerender } = renderHook(({ val }) => useDebounce(val, 250), {
      initialProps: { val: 'init' },
    });
    expect(result.current).toBe('init');

    rerender({ val: 'pothole' });
    expect(result.current).toBe('init');

    act(() => {
      vi.advanceTimersByTime(250);
    });
    expect(result.current).toBe('pothole');
    vi.useRealTimers();
  });
});
