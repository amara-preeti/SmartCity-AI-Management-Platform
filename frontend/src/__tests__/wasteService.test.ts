import { describe, it, expect, vi } from 'vitest';
import api from '../services/api';
import { wasteService } from '../services/wasteService';

describe('wasteService', () => {
  it('sends optional collection notes when provided', async () => {
    const spy = vi.spyOn(api, 'post').mockResolvedValue({ data: { message: 'Collection recorded' } });
    await wasteService.recordCollection('bin-1', 'Overflow cleared');
    expect(spy).toHaveBeenCalledWith('/waste/bins/bin-1/collect', { notes: 'Overflow cleared' });
    spy.mockRestore();
  });
});
