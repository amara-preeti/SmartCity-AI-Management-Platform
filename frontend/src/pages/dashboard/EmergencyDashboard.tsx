import { useQuery } from '@tanstack/react-query';
import { Link } from 'react-router-dom';
import { useAuth } from '../../hooks/useAuth';
import { incidentService } from '../../services/incidentService';
import { complaintService } from '../../services/complaintService';

const severityColor: Record<string, string> = {
  low: 'bg-green-100 text-green-700',
  medium: 'bg-yellow-100 text-yellow-700',
  high: 'bg-orange-100 text-orange-700',
  critical: 'bg-red-100 text-red-700',
};

export default function EmergencyDashboard() {
  const { user } = useAuth();
  const { data: incidents } = useQuery({
    queryKey: ['active-incidents'],
    queryFn: () => incidentService.list({ page: 1, page_size: 10 }),
    refetchInterval: 15000,
  });

  const activeIncidents = incidents?.items?.filter((i: any) =>
    !['resolved', 'closed'].includes(i.status)
  ) || [];

  return (
    <div className="space-y-6">
      <div className="bg-gradient-to-r from-red-700 to-red-900 rounded-2xl p-6 text-white">
        <div className="flex items-center gap-3 mb-2">
          <span className="text-2xl">🚨</span>
          <div>
            <h1 className="text-xl font-bold">Emergency Response Dashboard</h1>
            <p className="text-red-200 text-sm">Welcome, {user?.full_name}</p>
          </div>
        </div>
        <p className="text-red-200 text-xs mt-2">⚠️ This is a coordination tool only. For life-threatening emergencies, always call official emergency services (Police: 100, Fire: 101, Ambulance: 108).</p>
      </div>

      <div className="grid grid-cols-1 sm:grid-cols-3 gap-4">
        <div className="card border-red-200 bg-red-50">
          <p className="text-3xl font-bold text-red-700">{activeIncidents.filter((i: any) => i.severity === 'critical').length}</p>
          <p className="text-sm text-red-600 mt-1">Critical Incidents</p>
        </div>
        <div className="card border-orange-200 bg-orange-50">
          <p className="text-3xl font-bold text-orange-700">{activeIncidents.filter((i: any) => i.severity === 'high').length}</p>
          <p className="text-sm text-orange-600 mt-1">High Severity</p>
        </div>
        <div className="card">
          <p className="text-3xl font-bold text-slate-800">{activeIncidents.length}</p>
          <p className="text-sm text-slate-500 mt-1">Total Active Incidents</p>
        </div>
      </div>

      <div className="flex gap-3">
        <Link to="/incidents/create" className="btn-danger text-sm">🚨 Report New Incident</Link>
        <Link to="/incidents" className="btn-secondary text-sm">View All Incidents</Link>
      </div>

      <div className="card">
        <h3 className="font-semibold text-slate-800 mb-4">Active Incidents</h3>
        {activeIncidents.length === 0 ? (
          <div className="text-center py-8 text-slate-400">
            <p className="text-3xl mb-2">✅</p>
            <p>No active incidents at this time</p>
          </div>
        ) : (
          <div className="space-y-3">
            {activeIncidents.map((inc: any) => (
              <Link key={inc.id} to={`/incidents/${inc.id}`}
                className="flex items-start justify-between p-3 border border-slate-200 rounded-lg hover:border-blue-300 hover:bg-blue-50 transition-colors">
                <div>
                  <div className="flex items-center gap-2 mb-1">
                    <span className={`badge ${severityColor[inc.severity] || 'bg-slate-100 text-slate-600'}`}>
                      {inc.severity}
                    </span>
                    <span className="text-xs text-slate-400">{inc.reference_number}</span>
                  </div>
                  <p className="font-medium text-slate-800 text-sm">{inc.title}</p>
                  <p className="text-xs text-slate-400 mt-0.5">{inc.incident_type} · {inc.address}</p>
                </div>
                <span className="text-xs text-blue-600 mt-1">View →</span>
              </Link>
            ))}
          </div>
        )}
      </div>
    </div>
  );
}
