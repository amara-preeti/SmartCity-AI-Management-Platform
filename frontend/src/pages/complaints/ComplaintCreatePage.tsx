import { useState } from 'react';
import { useNavigate } from 'react-router-dom';
import { useMutation } from '@tanstack/react-query';
import { complaintService } from '../../services/complaintService';
import toast from 'react-hot-toast';

const CATEGORIES = [
  { value: 'road_infrastructure', label: 'Road & Infrastructure' },
  { value: 'water_supply', label: 'Water Supply' },
  { value: 'electricity', label: 'Electricity' },
  { value: 'waste_management', label: 'Waste Management' },
  { value: 'environment', label: 'Environment' },
  { value: 'public_transport', label: 'Public Transport' },
  { value: 'emergency', label: 'Emergency' },
  { value: 'noise_pollution', label: 'Noise Pollution' },
  { value: 'public_safety', label: 'Public Safety' },
  { value: 'parks_recreation', label: 'Parks & Recreation' },
  { value: 'stray_animals', label: 'Stray Animals' },
  { value: 'other', label: 'Other' },
];

export default function ComplaintCreatePage() {
  const navigate = useNavigate();
  const [form, setForm] = useState({
    title: '', description: '', category: 'road_infrastructure',
    priority: 'medium', address: '', latitude: '', longitude: '', ward: '',
  });

  const mutation = useMutation({
    mutationFn: complaintService.create,
    onSuccess: (data) => {
      toast.success(`Complaint submitted! Reference: ${data.reference_number}`);
      navigate(`/complaints/${data.id}`);
    },
    onError: (err: any) => {
      toast.error(err?.response?.data?.detail || 'Failed to submit complaint');
    },
  });

  const handleChange = (e: React.ChangeEvent<HTMLInputElement | HTMLSelectElement | HTMLTextAreaElement>) => {
    setForm({ ...form, [e.target.name]: e.target.value });
  };

  const handleSubmit = (e: React.FormEvent) => {
    e.preventDefault();
    mutation.mutate({
      title: form.title,
      description: form.description,
      category: form.category,
      priority: form.priority,
      address: form.address || undefined,
      latitude: form.latitude ? parseFloat(form.latitude) : undefined,
      longitude: form.longitude ? parseFloat(form.longitude) : undefined,
      ward: form.ward || undefined,
    });
  };

  return (
    <div className="max-w-2xl mx-auto space-y-6">
      <div>
        <h1 className="text-2xl font-bold text-slate-800">Submit a Complaint</h1>
        <p className="text-slate-500 text-sm mt-1">Report an issue or request a city service</p>
      </div>

      <form onSubmit={handleSubmit} className="card space-y-5">
        <div>
          <label className="label">Title *</label>
          <input name="title" required value={form.title} onChange={handleChange} className="input-field"
            placeholder="Brief description of the issue" minLength={5} maxLength={300} />
        </div>

        <div>
          <label className="label">Category *</label>
          <select name="category" value={form.category} onChange={handleChange} className="input-field">
            {CATEGORIES.map((c) => <option key={c.value} value={c.value}>{c.label}</option>)}
          </select>
        </div>

        <div>
          <label className="label">Priority</label>
          <select name="priority" value={form.priority} onChange={handleChange} className="input-field">
            <option value="low">Low</option>
            <option value="medium">Medium</option>
            <option value="high">High</option>
            <option value="urgent">Urgent</option>
          </select>
        </div>

        <div>
          <label className="label">Detailed Description *</label>
          <textarea name="description" required value={form.description} onChange={handleChange}
            className="input-field resize-none" rows={5}
            placeholder="Describe the problem in detail..." minLength={10} />
        </div>

        <div>
          <label className="label">Address / Location</label>
          <input name="address" value={form.address} onChange={handleChange} className="input-field"
            placeholder="Street address, landmark, area" />
        </div>

        <div className="grid grid-cols-2 gap-4">
          <div>
            <label className="label">Latitude (optional)</label>
            <input name="latitude" type="number" step="any" value={form.latitude} onChange={handleChange}
              className="input-field" placeholder="28.6139" />
          </div>
          <div>
            <label className="label">Longitude (optional)</label>
            <input name="longitude" type="number" step="any" value={form.longitude} onChange={handleChange}
              className="input-field" placeholder="77.2090" />
          </div>
        </div>

        <div>
          <label className="label">Ward / Zone</label>
          <input name="ward" value={form.ward} onChange={handleChange} className="input-field" placeholder="Ward number or name" />
        </div>

        <div className="flex gap-3 pt-2">
          <button type="submit" disabled={mutation.isPending} className="btn-primary flex-1 py-2.5">
            {mutation.isPending ? 'Submitting...' : 'Submit Complaint'}
          </button>
          <button type="button" onClick={() => navigate('/complaints')} className="btn-secondary px-6">
            Cancel
          </button>
        </div>
      </form>
    </div>
  );
}
