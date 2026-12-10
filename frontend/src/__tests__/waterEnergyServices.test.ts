import { describe, it, expect, vi } from 'vitest';
import api from '../services/api';
import { waterService } from '../services/waterService';
import { energyService } from '../services/energyService';

describe('waterService & energyService anomaly filters', () => {
  it('forwards is_anomaly query param cleanly', async () => {
    const getSpy = vi.spyOn(api, 'get').mockResolvedValue({ data: { items: [], total: 0 } });
    await waterService.listReadings({ is_anomaly: true, page: 1 });
    expect(getSpy).toHaveBeenCalledWith('/water/readings', { params: { is_anomaly: true, page: 1 } });

    await energyService.listReadings({ is_anomaly: true, page: 1 });
    expect(getSpy).toHaveBeenCalledWith('/energy/readings', { params: { is_anomaly: true, page: 1 } });
    getSpy.mockRestore();
  });
});
