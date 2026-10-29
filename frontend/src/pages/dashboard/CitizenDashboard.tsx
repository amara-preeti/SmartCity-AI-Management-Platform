import { useQuery } from '@tanstack/react-query';
import { Link } from 'react-router-dom';
import { useAuth } from '../../hooks/useAuth';
import { complaintService } from '../../services/complaintService';
import { analyticsService } from '../../services/analyticsService';

export default function CitizenDashboard() {
  const { user } = useAuth();

  const { data: myComplaints } = useQuery({
    queryKey: ['my-complaints'],
    queryFn: () => complaintService.list({ page: 1, page_size: 5 }),
  });

  const statusColor: Record<string, string> = {
    submitted: 'bg-blue-100 text-blue-700',
    acknowledged: 'bg-yellow-100 text-yellow-700',
    in_progress: 'bg-purple-100 text-purple-700',
    resolved: 'bg-green-100 text-green-700',
    closed: 'bg-slate-100 text-slate-600',
    rejected: 'bg-red-100 text-red-700',
  };

  return (
    <div className="space-y-6">
      <div className="bg-gradient-to-r from-blue-600 to-blue-800 rounded-2xl p-6 text-white">
        <h1 className="text-xl font-bold">Welcome, {user?.full_name}! 👋</h1>
        <p className="text-blue-100 text-sm mt-1">Track your complaints and city service requests here.</p>
        <div className="flex gap-3 mt-4">
          <Link to="/complaints/create"
            className="bg-white text-blue-700 px-4 py-2 rounded-lg text-sm font-semibold hover:bg-blue-50 transition-colors">
            + Submit Complaint
          </Link>
          <Link to="/complaints"
            className="bg-blue-700 text-white px-4 py-2 rounded-lg text-sm font-semibold hover:bg-blue-600 transition-colors border border-blue-500">
            View All
          </Link>
        </div>
      </div>

      {/* Stats row */}
      <div className="grid grid-cols-2 sm:grid-cols-4 gap-4">
        {[
          { label: 'Total', value: myComplaints?.total ?? 0, icon: '📋' },
          { label: 'Open', value: myComplaints?.items?.filter((c: any) => ['submitted','acknowledged','in_progress'].includes(c.status)).length ?? 0, icon: '🔔' },
          { label: 'Resolved', value: myComplaints?.items?.filter((c: any) => c.status === 'resolved').length ?? 0, icon: '✅' },
          { label: 'Rejected', value: myComplaints?.items?.filter((c: any) => c.status === 'rejected').length ?? 0, icon: '❌' },
        ].map((s) => (
          <div key={s.label} className="card text-center">
            <div className="text-2xl mb-1">{s.icon}</div>
            <p className="text-2xl font-bold text-slate-800">{s.value}</p>
            <p className="text-xs text-slate-500">{s.label}</p>
          </div>
        ))}
      </div>

      {/* Recent complaints */}
      <div className="card">
        <div className="flex items-center justify-between mb-4">
          <h3 className="font-semibold text-slate-800">My Recent Complaints</h3>
          <Link to="/complaints" className="text-sm text-blue-600 hover:text-blue-700">View all →</Link>
        </div>
        {myComplaints?.items?.length === 0 ? (
          <div className="text-center py-10 text-slate-400">
            <p className="text-4xl mb-3">📭</p>
            <p className="font-medium">No complaints yet</p>
            <p className="text-sm">Submit your first service request</p>
            <Link to="/complaints/create" className="btn-primary mt-4 inline-block text-sm py-2 px-4">
              Submit Complaint
            </Link>
          </div>
        ) : (
          <div className="divide-y divide-slate-100">
            {myComplaints?.items?.map((c: any) => (
              <Link key={c.id} to={`/complaints/${c.id}`}
                className="flex items-start justify-between py-3 hover:bg-slate-50 px-2 -mx-2 rounded-lg transition-colors">
                <div className="min-w-0">
                  <p className="font-medium text-slate-800 text-sm truncate">{c.title}</p>
                  <p className="text-xs text-slate-400 mt-0.5">{c.reference_number} · {c.category?.replace(/_/g, ' ')}</p>
                </div>
                <span className={`badge ml-3 flex-shrink-0 ${statusColor[c.status] || 'bg-slate-100 text-slate-600'}`}>
                  {c.status?.replace(/_/g, ' ')}
                </span>
              </Link>
            ))}
          </div>
        )}
      </div>

      {/* Info boxes */}
      <div className="grid grid-cols-1 sm:grid-cols-2 gap-4">
        <div className="card bg-blue-50 border-blue-100">
          <h4 className="font-semibold text-blue-800 text-sm mb-2">📞 Emergency Contacts</h4>
          <ul className="text-sm text-blue-700 space-y-1">
            <li>Police: <strong>100</strong></li>
            <li>Fire: <strong>101</strong></li>
            <li>Ambulance: <strong>108</strong></li>
            <li>City Helpline: <strong>1800-XXX-XXXX</strong></li>
          </ul>
        </div>
        <div className="card bg-green-50 border-green-100">
          <h4 className="font-semibold text-green-800 text-sm mb-2">ℹ️ Service Information</h4>
          <ul className="text-sm text-green-700 space-y-1">
            <li>Response time: <strong>48-72 hours</strong></li>
            <li>Escalation: 72 hours</li>
            <li>Track via reference number</li>
            <li>Rate resolved issues</li>
          </ul>
        </div>
      </div>
    </div>
  );
}
