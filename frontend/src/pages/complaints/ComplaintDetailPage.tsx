import { useQuery, useMutation, useQueryClient } from '@tanstack/react-query';
import { useParams, Link } from 'react-router-dom';
import { useState } from 'react';
import { complaintService } from '../../services/complaintService';
import { useAuth } from '../../hooks/useAuth';
import toast from 'react-hot-toast';

const statusColor: Record<string, string> = {
  submitted: 'bg-blue-100 text-blue-700',
  acknowledged: 'bg-yellow-100 text-yellow-700',
  in_progress: 'bg-purple-100 text-purple-700',
  resolved: 'bg-green-100 text-green-700',
  closed: 'bg-slate-100 text-slate-600',
  rejected: 'bg-red-100 text-red-700',
};

const STATUSES = ['submitted','acknowledged','in_progress','resolved','closed','rejected'];

export default function ComplaintDetailPage() {
  const { id } = useParams<{ id: string }>();
  const { user } = useAuth();
  const queryClient = useQueryClient();
  const [comment, setComment] = useState('');
  const [newStatus, setNewStatus] = useState('');
  const [rating, setRating] = useState(0);

  const { data: complaint, isLoading } = useQuery({
    queryKey: ['complaint', id],
    queryFn: () => complaintService.getById(id!),
  });

  const commentMutation = useMutation({
    mutationFn: (content: string) => complaintService.addComment(id!, content),
    onSuccess: () => {
      toast.success('Comment added');
      setComment('');
      queryClient.invalidateQueries({ queryKey: ['complaint', id] });
    },
  });

  const statusMutation = useMutation({
    mutationFn: (status: string) => complaintService.update(id!, { status }),
    onSuccess: () => {
      toast.success('Status updated');
      queryClient.invalidateQueries({ queryKey: ['complaint', id] });
      queryClient.invalidateQueries({ queryKey: ['complaints'] });
    },
  });

  const ratingMutation = useMutation({
    mutationFn: (r: number) => complaintService.rate(id!, r),
    onSuccess: () => {
      toast.success('Rating submitted!');
      queryClient.invalidateQueries({ queryKey: ['complaint', id] });
    },
  });

  if (isLoading) return <div className="flex justify-center py-20"><div className="animate-spin h-8 w-8 rounded-full border-b-2 border-blue-600" /></div>;
  if (!complaint) return <div className="card text-center py-16 text-slate-500">Complaint not found</div>;

  return (
    <div className="max-w-3xl mx-auto space-y-6">
      {/* Breadcrumb */}
      <div className="flex items-center gap-2 text-sm text-slate-500">
        <Link to="/complaints" className="hover:text-blue-600">Complaints</Link>
        <span>/</span>
        <span className="font-mono">{complaint.reference_number}</span>
      </div>

      {/* Header */}
      <div className="card">
        <div className="flex items-start justify-between gap-4 mb-4">
          <div>
            <h1 className="text-xl font-bold text-slate-800">{complaint.title}</h1>
            <p className="text-sm text-slate-400 mt-1 font-mono">{complaint.reference_number}</p>
          </div>
          <span className={`badge text-sm px-3 py-1 ${statusColor[complaint.status] || ''}`}>
            {complaint.status?.replace(/_/g, ' ')}
          </span>
        </div>

        <div className="grid grid-cols-2 sm:grid-cols-3 gap-4 text-sm mb-4">
          <div><span className="text-slate-400">Category</span><br /><span className="font-medium capitalize">{complaint.category?.replace(/_/g, ' ')}</span></div>
          <div><span className="text-slate-400">Priority</span><br /><span className="font-medium capitalize">{complaint.priority}</span></div>
          <div><span className="text-slate-400">Submitted</span><br /><span className="font-medium">{new Date(complaint.created_at).toLocaleDateString()}</span></div>
          {complaint.address && <div className="col-span-2"><span className="text-slate-400">Location</span><br /><span className="font-medium">{complaint.address}</span></div>}
          {complaint.ward && <div><span className="text-slate-400">Ward</span><br /><span className="font-medium">{complaint.ward}</span></div>}
          {complaint.ai_suggested_category && (
            <div>
              <span className="text-slate-400">AI Suggested Category</span><br />
              <span className="badge bg-indigo-100 text-indigo-700 capitalize">
                {complaint.ai_suggested_category.replace(/_/g, ' ')}
                {typeof complaint.ai_confidence === 'number' ? ` (${Math.round(complaint.ai_confidence * 100)}%)` : ''}
              </span>
            </div>
          )}
        </div>

        <div className="bg-slate-50 rounded-lg p-4">
          <p className="text-sm text-slate-700 whitespace-pre-wrap">{complaint.description}</p>
        </div>

        {/* Officer actions */}
        {(user?.role === 'officer' || user?.role === 'admin') && (
          <div className="mt-4 pt-4 border-t border-slate-200 flex items-center gap-3">
            <select value={newStatus} onChange={(e) => setNewStatus(e.target.value)} className="input-field max-w-xs text-sm">
              <option value="">Change status...</option>
              {STATUSES.map((s) => <option key={s} value={s}>{s.replace(/_/g, ' ')}</option>)}
            </select>
            <button disabled={!newStatus || statusMutation.isPending} onClick={() => newStatus && statusMutation.mutate(newStatus)} className="btn-primary text-sm py-2">
              Update Status
            </button>
          </div>
        )}

        {/* Citizen rating */}
        {complaint.status === 'resolved' && user?.role === 'citizen' && !complaint.rating && (
          <div className="mt-4 pt-4 border-t border-slate-200">
            <p className="text-sm font-medium text-slate-700 mb-2">Rate this service:</p>
            <div className="flex gap-2">
              {[1,2,3,4,5].map((r) => (
                <button key={r} onClick={() => setRating(r)}
                  className={`text-2xl transition-transform hover:scale-110 ${r <= rating ? 'opacity-100' : 'opacity-30'}`}>⭐</button>
              ))}
              <button disabled={!rating || ratingMutation.isPending} onClick={() => ratingMutation.mutate(rating)}
                className="btn-primary text-sm py-1 ml-2">Submit Rating</button>
            </div>
          </div>
        )}
        {complaint.rating && <div className="mt-3 text-sm text-slate-500">Rating: {'⭐'.repeat(complaint.rating)} ({complaint.rating}/5)</div>}
      </div>

      {/* Comments */}
      <div className="card">
        <h3 className="font-semibold text-slate-800 mb-4">Updates & Comments ({complaint.comments?.length || 0})</h3>
        {complaint.comments?.length === 0 ? (
          <p className="text-sm text-slate-400 py-4 text-center">No comments yet</p>
        ) : (
          <div className="space-y-4">
            {complaint.comments?.map((c: any) => (
              <div key={c.id} className={`p-3 rounded-lg ${c.is_internal ? 'bg-yellow-50 border border-yellow-200' : 'bg-slate-50'}`}>
                {c.is_internal && <span className="text-xs text-yellow-700 font-semibold">🔒 Internal note</span>}
                {c.status_changed_to && <span className="ml-2 badge bg-blue-100 text-blue-700 text-xs">→ {c.status_changed_to}</span>}
                <p className="text-sm text-slate-700 mt-1">{c.content}</p>
                <p className="text-xs text-slate-400 mt-1">{c.created_at ? new Date(c.created_at).toLocaleString() : ''}</p>
              </div>
            ))}
          </div>
        )}

        <div className="mt-4 pt-4 border-t border-slate-200">
          <textarea value={comment} onChange={(e) => setComment(e.target.value)}
            className="input-field resize-none" rows={3} placeholder="Add a comment or update..." />
          <button disabled={!comment.trim() || commentMutation.isPending}
            onClick={() => commentMutation.mutate(comment)}
            className="btn-primary mt-2 text-sm">
            {commentMutation.isPending ? 'Posting...' : 'Post Comment'}
          </button>
        </div>
      </div>
    </div>
  );
}
