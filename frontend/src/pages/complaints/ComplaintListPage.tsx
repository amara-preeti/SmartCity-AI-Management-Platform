import { useQuery } from '@tanstack/react-query';
import { Link, useSearchParams } from 'react-router-dom';
import { useState } from 'react';
import { complaintService } from '../../services/complaintService';
import { useDebounce } from '../../hooks/useDebounce';

const statusColor: Record<string, string> = {
  submitted: 'bg-blue-100 text-blue-700',
  acknowledged: 'bg-yellow-100 text-yellow-700',
  in_progress: 'bg-purple-100 text-purple-700',
  resolved: 'bg-green-100 text-green-700',
  closed: 'bg-slate-100 text-slate-600',
  rejected: 'bg-red-100 text-red-700',
};

const priorityColor: Record<string, string> = {
  low: 'text-green-600',
  medium: 'text-yellow-600',
  high: 'text-orange-600',
  urgent: 'text-red-600',
};

export default function ComplaintListPage() {
  const [searchParams, setSearchParams] = useSearchParams();
  const [search, setSearch] = useState('');
  const debouncedSearch = useDebounce(search, 300);
  const status = searchParams.get('status') || '';
  const page = parseInt(searchParams.get('page') || '1');
  const pageSize = 20;

  const { data, isLoading, error } = useQuery({
    queryKey: ['complaints', status, debouncedSearch, page],
    queryFn: () => complaintService.list({ status: status || undefined, page, page_size: pageSize, search: debouncedSearch || undefined }),
  });

  const setPage = (p: number) => {
    const next = new URLSearchParams(searchParams);
    next.set('page', String(p));
    setSearchParams(next);
  };

  const setStatus = (s: string) => {
    const next = new URLSearchParams(searchParams);
    if (s) next.set('status', s); else next.delete('status');
    next.set('page', '1');
    setSearchParams(next);
  };

  return (
    <div className="space-y-5">
      <div className="flex flex-col sm:flex-row sm:items-center justify-between gap-3">
        <h1 className="text-2xl font-bold text-slate-800">Complaints</h1>
        <Link to="/complaints/create" className="btn-primary text-sm">+ New Complaint</Link>
      </div>

      {/* Filters */}
      <div className="card py-4">
        <div className="flex flex-wrap gap-3">
          <input
            type="text"
            placeholder="Search complaints..."
            value={search}
            onChange={(e) => setSearch(e.target.value)}
            className="input-field max-w-xs"
          />
          <select value={status} onChange={(e) => setStatus(e.target.value)} className="input-field max-w-xs">
            <option value="">All Statuses</option>
            <option value="submitted">Submitted</option>
            <option value="acknowledged">Acknowledged</option>
            <option value="in_progress">In Progress</option>
            <option value="resolved">Resolved</option>
            <option value="closed">Closed</option>
            <option value="rejected">Rejected</option>
          </select>
        </div>
      </div>

      {/* Table */}
      {isLoading ? (
        <div className="flex justify-center py-16"><div className="animate-spin h-8 w-8 rounded-full border-b-2 border-blue-600" /></div>
      ) : error ? (
        <div className="card text-center py-10 text-red-500">Failed to load complaints</div>
      ) : data?.items?.length === 0 ? (
        <div className="card text-center py-16">
          <p className="text-4xl mb-3">📭</p>
          <p className="text-slate-600 font-medium">No complaints found</p>
          <p className="text-slate-400 text-sm mt-1">Try adjusting your filters or submit a new complaint</p>
        </div>
      ) : (
        <div className="card p-0 overflow-hidden">
          <div className="overflow-x-auto">
            <table className="w-full text-sm">
              <thead className="bg-slate-50 border-b border-slate-200">
                <tr>
                  <th className="text-left px-4 py-3 font-semibold text-slate-600">Reference</th>
                  <th className="text-left px-4 py-3 font-semibold text-slate-600">Title</th>
                  <th className="text-left px-4 py-3 font-semibold text-slate-600">Category</th>
                  <th className="text-left px-4 py-3 font-semibold text-slate-600">Status</th>
                  <th className="text-left px-4 py-3 font-semibold text-slate-600">Priority</th>
                  <th className="text-left px-4 py-3 font-semibold text-slate-600">Date</th>
                </tr>
              </thead>
              <tbody className="divide-y divide-slate-100">
                {data?.items?.map((c: any) => (
                  <tr key={c.id} className="hover:bg-slate-50 cursor-pointer">
                    <td className="px-4 py-3">
                      <Link to={`/complaints/${c.id}`} className="text-blue-600 hover:text-blue-800 font-mono text-xs">{c.reference_number}</Link>
                    </td>
                    <td className="px-4 py-3">
                      <Link to={`/complaints/${c.id}`} className="text-slate-800 hover:text-blue-600 font-medium">{c.title}</Link>
                    </td>
                    <td className="px-4 py-3 text-slate-500 capitalize">{c.category?.replace(/_/g, ' ')}</td>
                    <td className="px-4 py-3">
                      <span className={`badge ${statusColor[c.status] || ''}`}>{c.status?.replace(/_/g, ' ')}</span>
                    </td>
                    <td className={`px-4 py-3 capitalize font-medium ${priorityColor[c.priority] || ''}`}>{c.priority}</td>
                    <td className="px-4 py-3 text-slate-400 text-xs">{c.created_at ? new Date(c.created_at).toLocaleDateString() : '—'}</td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>

          {/* Pagination */}
          {data && data.pages > 1 && (
            <div className="px-4 py-3 border-t border-slate-200 flex items-center justify-between text-sm">
              <span className="text-slate-500">Page {page} of {data.pages} ({data.total} total)</span>
              <div className="flex gap-2">
                <button onClick={() => setPage(page - 1)} disabled={page <= 1} className="btn-secondary py-1 px-3 text-xs disabled:opacity-50">Previous</button>
                <button onClick={() => setPage(page + 1)} disabled={page >= data.pages} className="btn-secondary py-1 px-3 text-xs disabled:opacity-50">Next</button>
              </div>
            </div>
          )}
        </div>
      )}
    </div>
  );
}
