import { describe, it, expect, vi } from 'vitest';
import api from '../services/api';
import { complaintService } from '../services/complaintService';

describe('complaintService attachments', () => {
  it('lists and uploads complaint attachments via multipart/form-data', async () => {
    const getSpy = vi.spyOn(api, 'get').mockResolvedValueOnce({ data: [] });
    const postSpy = vi.spyOn(api, 'post').mockResolvedValueOnce({ data: { id: 'att-1' } });

    await complaintService.listAttachments('cmp-1');
    expect(getSpy).toHaveBeenCalledWith('/complaints/cmp-1/attachments');

    const file = new File(['hello'], 'evidence.png', { type: 'image/png' });
    await complaintService.uploadAttachment('cmp-1', file);
    expect(postSpy).toHaveBeenCalledWith(
      '/complaints/cmp-1/attachments',
      expect.any(FormData),
      { headers: { 'Content-Type': 'multipart/form-data' } }
    );
    getSpy.mockRestore();
    postSpy.mockRestore();
  });
});
