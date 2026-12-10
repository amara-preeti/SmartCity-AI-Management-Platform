import { describe, it, expect, vi } from 'vitest';
import { render, screen } from '@testing-library/react';
import { ErrorBoundary } from '../components/common/ErrorBoundary';

function Boom(): JSX.Element {
  throw new Error('render crash');
}

describe('ErrorBoundary', () => {
  it('renders fallback UI when a child component throws', () => {
    const errSpy = vi.spyOn(console, 'error').mockImplementation(() => {});
    render(
      <ErrorBoundary>
        <Boom />
      </ErrorBoundary>
    );
    expect(screen.getByText('Something went wrong')).toBeInTheDocument();
    errSpy.mockRestore();
  });
});
