import { useQuery, useMutation, useQueryClient } from '@tanstack/react-query';
import { notificationService } from '../../services/notificationService';
import toast from 'react-hot-toast';

export default function NotificationCenter() {
  const qc = useQueryClient();
  const { data, isLoading } = useQuery({ queryKey: ['notifications'], queryFn: () => notificationService.list({ page: 1, page_size: 50 }) });

  const markRead = useMutation({
    mutationFn: notificationService.markRead,
    onSuccess: () => {
      qc.invalidateQueries({ queryKey: ['notifications'] });
      qc.invalidateQueries({ queryKey: ['notifications-unread-count'] });
    },
  });

  const markAll = useMutation({
    mutationFn: notificationService.markAllRead,
    onSuccess: () => {
      toast.success('All marked as read');
      qc.invalidateQueries({ queryKey: ['notifications'] });
      qc.invalidateQueries({ queryKey: ['notifications-unread-count'] });
    },
  });

  const typeIcon: Record<string,string> = { info:'ℹ️', warning:'⚠️', success:'✅', error:'❌', alert:'🚨' };

  return (
    <div className="max-w-2xl mx-auto space-y-5">
      <div className="flex items-center justify-between">
        <div>
          <h1 className="text-2xl font-bold text-slate-800">Notifications</h1>
          {data?.unread_count > 0 && <p className="text-sm text-blue-600">{data.unread_count} unread</p>}
        </div>
        {data?.unread_count > 0 && (
          <button onClick={() => markAll.mutate()} className="btn-secondary text-sm">Mark all read</button>
        )}
      </div>

      {isLoading ? (
        <div className="flex justify-center py-16"><div className="animate-spin h-8 w-8 rounded-full border-b-2 border-blue-600" /></div>
      ) : data?.items?.length === 0 ? (
        <div className="card text-center py-16"><p className="text-4xl mb-3">🔔</p><p className="text-slate-500 font-medium">No notifications yet</p></div>
      ) : (
        <div className="space-y-2">
          {data?.items?.map((n: any) => (
            <div key={n.id} onClick={() => !n.is_read && markRead.mutate(n.id)}
              className={`card p-4 flex items-start gap-3 cursor-pointer transition-all ${n.is_read ? 'opacity-60' : 'border-blue-200 bg-blue-50/30'}`}>
              <span className="text-xl flex-shrink-0">{typeIcon[n.notification_type] || 'ℹ️'}</span>
              <div className="min-w-0 flex-1">
                <div className="flex items-start justify-between gap-2">
                  <p className={`text-sm font-medium ${n.is_read ? 'text-slate-600' : 'text-slate-900'}`}>{n.title}</p>
                  {!n.is_read && <span className="w-2 h-2 bg-blue-500 rounded-full flex-shrink-0 mt-1" />}
                </div>
                <p className="text-sm text-slate-500 mt-0.5">{n.message}</p>
                <p className="text-xs text-slate-400 mt-1">{new Date(n.created_at).toLocaleString()}</p>
              </div>
            </div>
          ))}
        </div>
      )}
    </div>
  );
}
