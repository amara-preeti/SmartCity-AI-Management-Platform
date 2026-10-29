import { useState } from 'react';
import { useNavigate } from 'react-router-dom';
import { useMutation } from '@tanstack/react-query';
import { incidentService } from '../../services/incidentService';
import toast from 'react-hot-toast';

const INCIDENT_TYPES = ['Fire','Flood','Road Accident','Power Outage','Gas Leak','Crime','Medical Emergency','Infrastructure Failure','Natural Disaster','Other'];

export default function IncidentCreatePage() {
  const navigate = useNavigate();
  const [form, setForm] = useState({ title:'', description:'', incident_type:'Fire', severity:'medium', address:'', latitude:'', longitude:'' });

  const mutation = useMutation({
    mutationFn: incidentService.create,
    onSuccess: (d) => { toast.success(`Incident reported: ${d.reference_number}`); navigate(`/incidents/${d.id}`); },
    onError: (e: any) => toast.error(e?.response?.data?.detail || 'Failed to report incident'),
  });

  const handleChange = (e: React.ChangeEvent<HTMLInputElement|HTMLSelectElement|HTMLTextAreaElement>) => setForm({...form,[e.target.name]:e.target.value});

  return (
    <div className="max-w-2xl mx-auto space-y-6">
      <div>
        <h1 className="text-2xl font-bold text-slate-800">Report an Incident</h1>
        <p className="text-red-600 text-sm mt-1 font-medium">⚠️ For life-threatening emergencies, call 100 (Police), 101 (Fire), or 108 (Ambulance) first.</p>
      </div>
      <form onSubmit={(e) => { e.preventDefault(); mutation.mutate({ title:form.title, description:form.description, incident_type:form.incident_type, severity:form.severity, address:form.address||undefined, latitude:form.latitude?parseFloat(form.latitude):undefined, longitude:form.longitude?parseFloat(form.longitude):undefined }); }} className="card space-y-4">
        <div><label className="label">Title *</label><input name="title" required value={form.title} onChange={handleChange} className="input-field" placeholder="Brief incident title" /></div>
        <div className="grid grid-cols-2 gap-4">
          <div><label className="label">Type *</label><select name="incident_type" value={form.incident_type} onChange={handleChange} className="input-field">{INCIDENT_TYPES.map(t=><option key={t}>{t}</option>)}</select></div>
          <div><label className="label">Severity *</label><select name="severity" value={form.severity} onChange={handleChange} className="input-field"><option value="low">Low</option><option value="medium">Medium</option><option value="high">High</option><option value="critical">Critical</option></select></div>
        </div>
        <div><label className="label">Description *</label><textarea name="description" required rows={4} value={form.description} onChange={handleChange} className="input-field resize-none" placeholder="Describe the incident in detail..." /></div>
        <div><label className="label">Address / Location</label><input name="address" value={form.address} onChange={handleChange} className="input-field" placeholder="Street address or landmark" /></div>
        <div className="grid grid-cols-2 gap-4">
          <div><label className="label">Latitude</label><input name="latitude" type="number" step="any" value={form.latitude} onChange={handleChange} className="input-field" /></div>
          <div><label className="label">Longitude</label><input name="longitude" type="number" step="any" value={form.longitude} onChange={handleChange} className="input-field" /></div>
        </div>
        <div className="flex gap-3 pt-2">
          <button type="submit" disabled={mutation.isPending} className="btn-danger flex-1 py-2.5">{mutation.isPending ? 'Reporting...' : '🚨 Report Incident'}</button>
          <button type="button" onClick={() => navigate('/incidents')} className="btn-secondary px-6">Cancel</button>
        </div>
      </form>
    </div>
  );
}
