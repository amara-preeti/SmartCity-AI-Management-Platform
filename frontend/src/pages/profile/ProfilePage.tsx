import { useAuth } from '../../hooks/useAuth';
import { useState } from 'react';

export default function ProfilePage() {
  const { user } = useAuth();
  const [saved, setSaved] = useState(false);

  return (
    <div className="max-w-2xl mx-auto space-y-6">
      <h1 className="text-2xl font-bold text-slate-800">My Profile</h1>
      <div className="card">
        <div className="flex items-center gap-4 mb-6">
          <div className="w-16 h-16 rounded-full bg-blue-500 flex items-center justify-center text-white text-2xl font-bold">
            {user?.full_name?.charAt(0).toUpperCase()}
          </div>
          <div>
            <p className="text-lg font-bold text-slate-800">{user?.full_name}</p>
            <p className="text-slate-500 text-sm">{user?.email}</p>
            <span className="badge bg-blue-100 text-blue-700 capitalize mt-1">{user?.role}</span>
          </div>
        </div>
        <div className="space-y-4">
          <div><label className="label">Full Name</label><input className="input-field" defaultValue={user?.full_name} /></div>
          <div><label className="label">Email</label><input className="input-field" defaultValue={user?.email} disabled /></div>
          <div><label className="label">Role</label><input className="input-field" defaultValue={user?.role} disabled /></div>
        </div>
        <div className="flex gap-3 mt-6">
          <button onClick={() => setSaved(true)} className="btn-primary text-sm">Save Changes</button>
          {saved && <p className="text-green-600 text-sm self-center">✅ Changes saved</p>}
        </div>
      </div>
      <div className="card">
        <h3 className="font-semibold text-slate-800 mb-4">Change Password</h3>
        <div className="space-y-4">
          <div><label className="label">Current Password</label><input type="password" className="input-field" /></div>
          <div><label className="label">New Password</label><input type="password" className="input-field" /></div>
          <div><label className="label">Confirm New Password</label><input type="password" className="input-field" /></div>
        </div>
        <button className="btn-primary mt-4 text-sm">Update Password</button>
      </div>
    </div>
  );
}
