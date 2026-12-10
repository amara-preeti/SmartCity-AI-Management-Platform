import React, { useState } from 'react';
import { useMutation, useQuery, useQueryClient } from '@tanstack/react-query';
import toast from 'react-hot-toast';
import { departmentService } from '../../services/departmentService';

export default function DepartmentManagement() {
  const [name, setName] = useState('');
  const [code, setCode] = useState('');
  const [headName, setHeadName] = useState('');
  const queryClient = useQueryClient();

  const { data: departments = [], isLoading } = useQuery({
    queryKey: ['departments'],
    queryFn: departmentService.list,
  });

  const createMutation = useMutation({
    mutationFn: departmentService.create,
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ['departments'] });
      setName('');
      setCode('');
      setHeadName('');
      toast.success('Department created');
    },
    onError: () => toast.error('Failed to create department'),
  });

  const handleSubmit = (e: React.FormEvent) => {
    e.preventDefault();
    createMutation.mutate({ name: name.trim(), code: code.trim().toUpperCase(), head_name: headName.trim() || undefined });
  };

  return (
    <div className="space-y-6">
      <h1 className="text-2xl font-bold text-slate-800">Department Management</h1>

      <form onSubmit={handleSubmit} className="card grid grid-cols-1 md:grid-cols-4 gap-3 items-end">
        <div>
          <label className="label">Department Name</label>
          <input className="input-field" value={name} onChange={(e) => setName(e.target.value)} required minLength={2} placeholder="Water Supply" />
        </div>
        <div>
          <label className="label">Code</label>
          <input className="input-field" value={code} onChange={(e) => setCode(e.target.value)} required minLength={2} maxLength={20} placeholder="WATER" />
        </div>
        <div>
          <label className="label">Department Head</label>
          <input className="input-field" value={headName} onChange={(e) => setHeadName(e.target.value)} placeholder="Jane Doe" />
        </div>
        <button type="submit" disabled={createMutation.isPending} className="btn-primary text-sm">
          {createMutation.isPending ? 'Creating...' : '+ Add Department'}
        </button>
      </form>

      {isLoading ? (
        <div className="flex justify-center py-10"><div className="animate-spin h-8 w-8 rounded-full border-b-2 border-blue-600" /></div>
      ) : (
        <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
          {departments.map((d) => (
            <div key={d.id} className="card flex items-start justify-between">
              <div>
                <p className="font-semibold text-slate-800">{d.name}</p>
                <p className="text-xs font-mono text-blue-600 mt-0.5">{d.code}</p>
                {d.head_name && <p className="text-sm text-slate-500 mt-1">Head: {d.head_name}</p>}
              </div>
              <span className="badge bg-green-100 text-green-700">{d.is_active ? 'Active' : 'Inactive'}</span>
            </div>
          ))}
        </div>
      )}
    </div>
  );
}
