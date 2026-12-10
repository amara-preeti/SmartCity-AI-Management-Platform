import React, { useEffect, useState } from 'react';
import { Link, useNavigate, useParams } from 'react-router-dom';
import { useMutation, useQuery, useQueryClient } from '@tanstack/react-query';
import toast from 'react-hot-toast';
import { complaintService } from '../../services/complaintService';

export default function ComplaintEditPage() {
  const { id } = useParams<{ id: string }>();
  const navigate = useNavigate();
  const queryClient = useQueryClient();

  const { data: complaint, isLoading } = useQuery({
    queryKey: ['complaint', id],
    queryFn: () => complaintService.getById(id!),
    enabled: Boolean(id),
  });

  const [title, setTitle] = useState('');
  const [description, setDescription] = useState('');

  useEffect(() => {
    if (complaint) {
      setTitle(complaint.title || '');
      setDescription(complaint.description || '');
    }
  }, [complaint]);

  const mutation = useMutation({
    mutationFn: (payload: { title: string; description: string }) =>
      complaintService.update(id!, payload),
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ['complaint', id] });
      toast.success('Complaint updated');
      navigate(`/complaints/${id}`);
    },
    onError: () => {
      toast.error('Failed to update complaint');
    },
  });

  const handleSubmit = (e: React.FormEvent) => {
    e.preventDefault();
    mutation.mutate({ title: title.trim(), description: description.trim() });
  };

  if (isLoading) {
    return (
      <div className="flex justify-center py-12">
        <div className="animate-spin h-8 w-8 rounded-full border-b-2 border-blue-600" />
      </div>
    );
  }

  return (
    <div className="max-w-2xl mx-auto space-y-5">
      <div className="flex items-center justify-between">
        <h1 className="text-2xl font-bold text-slate-800">Edit Complaint</h1>
        <Link to={`/complaints/${id}`} className="btn-secondary text-sm">Cancel</Link>
      </div>
      <form onSubmit={handleSubmit} className="card space-y-4">
        <div>
          <label className="label">Title</label>
          <input
            className="input-field"
            value={title}
            onChange={(e) => setTitle(e.target.value)}
            required
            minLength={5}
            maxLength={300}
          />
        </div>
        <div>
          <label className="label">Description</label>
          <textarea
            className="input-field"
            rows={5}
            value={description}
            onChange={(e) => setDescription(e.target.value)}
            required
            minLength={10}
          />
        </div>
        <div className="flex gap-3">
          <button type="submit" disabled={mutation.isPending} className="btn-primary text-sm">
            {mutation.isPending ? 'Saving...' : 'Save Changes'}
          </button>
          <Link to={`/complaints/${id}`} className="btn-secondary text-sm">Back to Detail</Link>
        </div>
      </form>
    </div>
  );
}
