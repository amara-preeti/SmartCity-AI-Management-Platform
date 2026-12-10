import { describe, it, expect } from 'vitest';
import { render, screen, fireEvent } from '@testing-library/react';
import SystemSettings from '../pages/admin/SystemSettings';

describe('SystemSettings', () => {
  it('updates and persists configuration values', () => {
    render(<SystemSettings />);
    const rateInput = screen.getByDisplayValue('100');
    fireEvent.change(rateInput, { target: { value: '250' } });
    fireEvent.click(screen.getByRole('button', { name: /save configuration/i }));
    const saved = JSON.parse(localStorage.getItem('smartcity_admin_settings') || '{}');
    expect(saved.rateLimitPerMin).toBe(250);
  });
});
