import { useQuery } from '@tanstack/react-query';
import { incidentService } from '../../services/incidentService';
import { Link } from 'react-router-dom';
import { useState } from 'react';

const severityColor: Record<string, string> = {
  low: 'bg-green-100 text-green-700',
  medium: 'bg-yellow-100 text-yellow-700',
  high: 'bg-orange-100 text-orange-700',
  critical: 'bg-red-100 text-red-700',
};
const statusColor: Record<string, string> = {
  reported: 'bg-blue-100 text-blue-700',
  acknowledged: 'bg-yellow-100 text-yellow-700',
  responding: 'bg-purple-100 text-purple-700',
  contained: 'bg-orange-100 text-orange-700',
  resolved: 'bg-green-100 text-green-700',
  closed: 'bg-slate-100 text-slate-600',
};

export default function IncidentListPage() {
  const [severity, setSeverity] = useState('');
  const [status, setStatus] = useState('');
  const [page, setPage] = useState(1);

  const { data, isLoading } = useQuery({
    queryKey: ['incidents', severity, status, page],
    queryFn: () => incidentService.list({ page, page_size: 20, severity: severity || undefined, status: status || undefined }),
  });

  return (
    <div className="space-y-5">
      <div className="flex items-center justify-between">
        <h1 className="text-2xl font-bold text-slate-800">Incidents</h1>
        <Link to="/incidents/create" className="btn-danger text-sm">🚨 Report Incident</Link>
      </div>

      <div className="card py-4 flex flex-wrap gap-3">
        <select value={severity} onChange={(e) => { setSeverity(e.target.value); setPage(1); }} className="input-field max-w-xs">
          <option value="">All Severities</option>
          <option value="low">Low</option>
          <option value="medium">Medium</option>
          <option value="high">High</option>
          <option value="critical">Critical</option>
        </select>
        <select value={status} onChange={(e) => { setStatus(e.target.value); setPage(1); }} className="input-field max-w-xs">
          <option value="">All Statuses</option>
          <option value="reported">Reported</option>
          <option value="responding">Responding</option>
          <option value="resolved">Resolved</option>
        </select>
      </div>

      {isLoading ? (
        <div className="flex justify-center py-16"><div className="animate-spin h-8 w-8 rounded-full border-b-2 border-red-600" /></div>
      ) : data?.items?.length === 0 ? (
        <div className="card text-center py-16"><p className="text-3xl mb-3">✅</p><p className="text-slate-500">No incidents found</p></div>
      ) : (
        <div className="space-y-3">
          {data?.items?.map((inc: any) => (
            <Link key={inc.id} to={`/incidents/${inc.id}`}
              className="card flex items-start justify-between hover:border-blue-300 transition-colors p-4">
              <div>
                <div className="flex items-center gap-2 mb-1">
                  <span className={`badge ${severityColor[inc.severity] || ''}`}>{inc.severity}</span>
                  <span className={`badge ${statusColor[inc.status] || ''}`}>{inc.status}</span>
                  <span className="text-xs text-slate-400 font-mono">{inc.reference_number}</span>
                </div>
                <p className="font-semibold text-slate-800">{inc.title}</p>
                <p className="text-xs text-slate-400 mt-0.5">{inc.incident_type} · {inc.address || 'No address'} · {new Date(inc.created_at).toLocaleString()}</p>
              </div>
              <span className="text-blue-600 text-sm ml-4 flex-shrink-0">View →</span>
            </Link>
          ))}
        </div>
      )}
    </div>
  );
}
