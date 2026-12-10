import { describe, it, expect, vi } from 'vitest';
import api from '../services/api';
import { transportService } from '../services/transportService';

describe('transportService', () => {
  it('creates and resolves transit disruptions', async () => {
    const postSpy = vi.spyOn(api, 'post').mockResolvedValueOnce({ data: { id: 'd1' } });
    const patchSpy = vi.spyOn(api, 'patch').mockResolvedValueOnce({ data: { is_resolved: true } });

    await transportService.createDisruption({
      route_id: 'r1',
      title: 'Signal fault',
      description: '10 min delay',
    });
    expect(postSpy).toHaveBeenCalledWith('/transport/disruptions', {
      route_id: 'r1',
      title: 'Signal fault',
      description: '10 min delay',
    });

    await transportService.resolveDisruption('d1');
    expect(patchSpy).toHaveBeenCalledWith('/transport/disruptions/d1/resolve');
    postSpy.mockRestore();
    patchSpy.mockRestore();
  });
});
