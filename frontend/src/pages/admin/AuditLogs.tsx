import { useState } from 'react';
import { useQuery } from '@tanstack/react-query';
import { auditService } from '../../services/auditService';

export default function AuditLogs() {
  const [action, setAction] = useState('');
  const [resource, setResource] = useState('');

  const { data, isLoading, isError } = useQuery({
    queryKey: ['audit-logs', action, resource],
    queryFn: () =>
      auditService.list({
        action: action.trim() || undefined,
        resource: resource.trim() || undefined,
        page: 1,
        page_size: 25,
      }),
  });

  const logs = data?.items || [];

  return (
    <div className="space-y-5">
      <div className="flex items-center justify-between">
        <h1 className="text-2xl font-bold text-slate-800">Audit Logs</h1>
        <span className="text-sm text-slate-500">{data?.total ?? 0} entries</span>
      </div>

      <div className="card py-4 flex flex-wrap gap-3">
        <input
          className="input-field max-w-xs"
          placeholder="Filter by action (e.g. UPDATE_USER)"
          value={action}
          onChange={(e) => setAction(e.target.value)}
        />
        <input
          className="input-field max-w-xs"
          placeholder="Filter by resource (e.g. user)"
          value={resource}
          onChange={(e) => setResource(e.target.value)}
        />
      </div>

      {isLoading ? (
        <div className="flex justify-center py-10"><div className="animate-spin h-8 w-8 rounded-full border-b-2 border-blue-600" /></div>
      ) : isError ? (
        <div className="card text-center py-8 text-red-600">Failed to load audit logs.</div>
      ) : (
        <div className="card p-0 overflow-x-auto">
          <table className="w-full text-sm">
            <thead className="bg-slate-50 border-b border-slate-200">
              <tr>
                <th className="text-left px-4 py-3 font-semibold text-slate-600">Action</th>
                <th className="text-left px-4 py-3 font-semibold text-slate-600">Resource</th>
                <th className="text-left px-4 py-3 font-semibold text-slate-600">Resource ID</th>
                <th className="text-left px-4 py-3 font-semibold text-slate-600">IP</th>
                <th className="text-left px-4 py-3 font-semibold text-slate-600">Timestamp</th>
              </tr>
            </thead>
            <tbody className="divide-y divide-slate-100">
              {logs.map((entry) => (
                <tr key={entry.id}>
                  <td className="px-4 py-3 font-mono text-xs text-blue-700">{entry.action}</td>
                  <td className="px-4 py-3 text-slate-700">{entry.resource}</td>
                  <td className="px-4 py-3 font-mono text-xs text-slate-500">{entry.resource_id || '—'}</td>
                  <td className="px-4 py-3 text-slate-500">{entry.ip_address || '—'}</td>
                  <td className="px-4 py-3 text-slate-400 text-xs">
                    {entry.created_at ? new Date(entry.created_at).toLocaleString() : '—'}
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      )}
    </div>
  );
}
