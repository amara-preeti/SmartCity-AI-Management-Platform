import { useQuery } from '@tanstack/react-query';
import { Link } from 'react-router-dom';
import { useAuth } from '../../hooks/useAuth';
import { complaintService } from '../../services/complaintService';

const statusColor: Record<string, string> = {
  submitted: 'bg-blue-100 text-blue-700',
  acknowledged: 'bg-yellow-100 text-yellow-700',
  in_progress: 'bg-purple-100 text-purple-700',
  resolved: 'bg-green-100 text-green-700',
  closed: 'bg-slate-100 text-slate-600',
  rejected: 'bg-red-100 text-red-700',
};

export default function OfficerDashboard() {
  const { user } = useAuth();
  const { data: complaints } = useQuery({
    queryKey: ['officer-complaints'],
    queryFn: () => complaintService.list({ page: 1, page_size: 10, status: 'in_progress' }),
    refetchInterval: 60000,
  });

  const { data: pending } = useQuery({
    queryKey: ['pending-complaints'],
    queryFn: () => complaintService.list({ page: 1, page_size: 5, status: 'submitted' }),
  });

  return (
    <div className="space-y-6">
      <div className="flex items-center justify-between">
        <div>
          <h1 className="text-2xl font-bold text-slate-800">Officer Dashboard</h1>
          <p className="text-slate-500 text-sm">Welcome, {user?.full_name}</p>
        </div>
        <Link to="/complaints/create" className="btn-primary text-sm">+ New Complaint</Link>
      </div>

      <div className="grid grid-cols-1 sm:grid-cols-3 gap-4">
        <div className="card">
          <p className="text-3xl font-bold text-slate-800">{pending?.total ?? 0}</p>
          <p className="text-sm text-slate-500 mt-1">Awaiting Action</p>
          <Link to="/complaints?status=submitted" className="text-xs text-blue-600 mt-2 block">Review →</Link>
        </div>
        <div className="card">
          <p className="text-3xl font-bold text-slate-800">{complaints?.total ?? 0}</p>
          <p className="text-sm text-slate-500 mt-1">In Progress</p>
          <Link to="/complaints?status=in_progress" className="text-xs text-blue-600 mt-2 block">View →</Link>
        </div>
        <div className="card">
          <p className="text-3xl font-bold text-green-600">—</p>
          <p className="text-sm text-slate-500 mt-1">Resolved Today</p>
        </div>
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
        <div className="card">
          <div className="flex items-center justify-between mb-4">
            <h3 className="font-semibold text-slate-800">Pending Complaints</h3>
            <Link to="/complaints?status=submitted" className="text-xs text-blue-600">View all</Link>
          </div>
          {pending?.items?.length === 0 ? (
            <p className="text-sm text-slate-400 py-4 text-center">No pending complaints</p>
          ) : (
            <div className="space-y-2">
              {pending?.items?.map((c: any) => (
                <Link key={c.id} to={`/complaints/${c.id}`}
                  className="flex items-center justify-between p-3 border border-slate-100 rounded-lg hover:border-blue-300 transition-colors">
                  <div>
                    <p className="text-sm font-medium text-slate-800 truncate max-w-xs">{c.title}</p>
                    <p className="text-xs text-slate-400">{c.reference_number}</p>
                  </div>
                  <span className={`badge ${statusColor[c.status]}`}>{c.status}</span>
                </Link>
              ))}
            </div>
          )}
        </div>

        <div className="card">
          <h3 className="font-semibold text-slate-800 mb-4">Quick Links</h3>
          <div className="space-y-2">
            {[
              { to: '/complaints', label: '📋 All Complaints', desc: 'Browse and manage complaints' },
              { to: '/waste', label: '🗑️ Waste Management', desc: 'Bin status and collections' },
              { to: '/traffic', label: '🚦 Traffic Dashboard', desc: 'Congestion monitoring' },
              { to: '/incidents', label: '🚨 Incidents', desc: 'Active incident tracker' },
            ].map((link) => (
              <Link key={link.to} to={link.to}
                className="flex items-center gap-3 p-3 rounded-lg hover:bg-slate-50 border border-slate-100 hover:border-slate-200 transition-colors">
                <div>
                  <p className="text-sm font-medium text-slate-800">{link.label}</p>
                  <p className="text-xs text-slate-400">{link.desc}</p>
                </div>
              </Link>
            ))}
          </div>
        </div>
      </div>
    </div>
  );
}
