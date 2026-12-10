import { describe, it, expect, vi } from 'vitest';
import api from '../services/api';
import { trafficService } from '../services/trafficService';

describe('trafficService', () => {
  it('calls PATCH /traffic/incidents/{id}/resolve', async () => {
    const spy = vi.spyOn(api, 'patch').mockResolvedValueOnce({ data: { is_resolved: true } });
    const res = await trafficService.resolveIncident('inc-42');
    expect(spy).toHaveBeenCalledWith('/traffic/incidents/inc-42/resolve');
    expect(res.is_resolved).toBe(true);
    spy.mockRestore();
  });
});
