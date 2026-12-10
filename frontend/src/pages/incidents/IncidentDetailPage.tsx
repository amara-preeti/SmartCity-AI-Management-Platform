import { useQuery, useMutation, useQueryClient } from '@tanstack/react-query';
import { useParams, Link } from 'react-router-dom';
import { useState } from 'react';
import { incidentService } from '../../services/incidentService';
import { useAuth } from '../../hooks/useAuth';
import toast from 'react-hot-toast';

const severityColor: Record<string, string> = {
  low: 'bg-green-100 text-green-700',
  medium: 'bg-yellow-100 text-yellow-700',
  high: 'bg-orange-100 text-orange-700',
  critical: 'bg-red-100 text-red-700',
};

export default function IncidentDetailPage() {
  const { id } = useParams<{ id: string }>();
  const { user } = useAuth();
  const qc = useQueryClient();
  const [update, setUpdate] = useState('');
  const [newStatus, setNewStatus] = useState('');

  const { data: incident, isLoading, isError } = useQuery({
    queryKey: ['incident', id],
    queryFn: () => incidentService.getById(id!),
    enabled: Boolean(id),
  });

  const { data: timeline } = useQuery({
    queryKey: ['incident-updates', id],
    queryFn: () => incidentService.listUpdates(id!),
    enabled: Boolean(id),
  });

  const updateMutation = useMutation({
    mutationFn: (content: string) => incidentService.addUpdate(id!, content, newStatus || undefined),
    onSuccess: () => {
      toast.success('Update added');
      setUpdate('');
      setNewStatus('');
      qc.invalidateQueries({ queryKey: ['incident', id] });
      qc.invalidateQueries({ queryKey: ['incident-updates', id] });
    },
    onError: () => toast.error('Failed to post incident update'),
  });

  if (isLoading) {
    return (
      <div className="flex justify-center py-20">
        <div className="animate-spin h-8 w-8 rounded-full border-b-2 border-red-600" />
      </div>
    );
  }
  if (isError) {
    return (
      <div role="alert" className="card text-center py-12 text-red-700 bg-red-50 border border-red-200">
        Failed to load incident details. Please retry later.
      </div>
    );
  }
  if (!incident) {
    return <div className="card text-center py-16 text-slate-500">Incident not found</div>;
  }

  return (
    <div className="max-w-3xl mx-auto space-y-6">
      <div className="flex items-center gap-2 text-sm text-slate-500">
        <Link to="/incidents" className="hover:text-blue-600">Incidents</Link>
        <span>/</span>
        <span className="font-mono">{incident.reference_number}</span>
      </div>

      <div className="card">
        <div className="flex items-start justify-between gap-4 mb-4">
          <div>
            <h1 className="text-xl font-bold text-slate-800">{incident.title}</h1>
            <p className="text-xs text-slate-400 font-mono mt-1">{incident.reference_number}</p>
          </div>
          <span className={`badge text-sm px-3 py-1 ${severityColor[incident.severity] || ''}`}>
            {incident.severity}
          </span>
        </div>

        <div className="grid grid-cols-2 sm:grid-cols-3 gap-4 text-sm mb-4">
          <div>
            <span className="text-slate-400">Type</span>
            <br />
            <span className="font-medium">{incident.incident_type}</span>
          </div>
          <div>
            <span className="text-slate-400">Status</span>
            <br />
            <span className="font-medium capitalize">{incident.status}</span>
          </div>
          <div>
            <span className="text-slate-400">Reported</span>
            <br />
            <span className="font-medium">{new Date(incident.created_at).toLocaleString()}</span>
          </div>
          {incident.address && (
            <div className="col-span-2">
              <span className="text-slate-400">Location</span>
              <br />
              <span className="font-medium">{incident.address}</span>
            </div>
          )}
        </div>

        <div className="bg-slate-50 rounded-lg p-4">
          <p className="text-sm text-slate-700 whitespace-pre-wrap">{incident.description}</p>
        </div>

        <div className="mt-6 pt-4 border-t border-slate-200 space-y-3">
          <h2 className="text-sm font-semibold text-slate-700">Response Timeline</h2>
          {timeline && timeline.length > 0 ? (
            <div className="space-y-2">
              {timeline.map((entry: any) => (
                <div key={entry.id} className="bg-slate-50 border border-slate-100 rounded-lg p-3 text-sm">
                  <div className="flex items-center justify-between text-xs text-slate-400 mb-1">
                    <span className="font-medium text-slate-600">{entry.status_changed_to || 'note'}</span>
                    <span>{entry.created_at ? new Date(entry.created_at).toLocaleString() : ''}</span>
                  </div>
                  <p className="text-slate-700">{entry.content}</p>
                </div>
              ))}
            </div>
          ) : (
            <p className="text-xs text-slate-400">No responder updates recorded yet.</p>
          )}
        </div>

        {(user?.role === 'officer' || user?.role === 'admin' || user?.role === 'emergency') && (
          <div className="mt-4 pt-4 border-t border-slate-200 space-y-3">
            <p className="text-sm font-semibold text-slate-700">Add Update</p>
            <select value={newStatus} onChange={(e) => setNewStatus(e.target.value)} className="input-field max-w-xs text-sm">
              <option value="">Status unchanged</option>
              {['acknowledged', 'responding', 'contained', 'resolved', 'closed'].map((s) => (
                <option key={s} value={s}>{s}</option>
              ))}
            </select>
            <textarea
              value={update}
              onChange={(e) => setUpdate(e.target.value)}
              className="input-field resize-none w-full"
              rows={3}
              placeholder="Describe actions taken..."
            />
            <button
              disabled={!update.trim() || updateMutation.isPending}
              onClick={() => updateMutation.mutate(update)}
              className="btn-primary text-sm"
            >
              {updateMutation.isPending ? 'Posting...' : 'Post Update'}
            </button>
          </div>
        )}
      </div>
    </div>
  );
}
