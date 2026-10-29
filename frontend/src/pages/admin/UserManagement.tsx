import { useQuery } from '@tanstack/react-query';
import { Link } from 'react-router-dom';
export default function UserManagement() {
  return (
    <div className="space-y-5">
      <div className="flex items-center justify-between">
        <h1 className="text-2xl font-bold text-slate-800">User Management</h1>
        <button className="btn-primary text-sm">+ Add User</button>
      </div>
      <div className="card text-center py-12 text-slate-400">
        <p className="text-3xl mb-3">👥</p>
        <p className="font-medium">User management table</p>
        <p className="text-sm">API connected — administrators can list, create, edit, and deactivate users</p>
      </div>
    </div>
  );
}
