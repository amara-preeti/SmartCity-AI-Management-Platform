import React, { useState, useEffect } from 'react';
import toast from 'react-hot-toast';
import { useAuth } from '../../hooks/useAuth';
import { authService } from '../../services/authService';

export default function ProfilePage() {
  const { user, refreshUser } = useAuth();
  const [fullName, setFullName] = useState(user?.full_name || '');
  const [phone, setPhone] = useState(user?.phone || '');
  const [savingProfile, setSavingProfile] = useState(false);
  const [saved, setSaved] = useState(false);

  const [currentPassword, setCurrentPassword] = useState('');
  const [newPassword, setNewPassword] = useState('');
  const [confirmPassword, setConfirmPassword] = useState('');
  const [savingPassword, setSavingPassword] = useState(false);

  useEffect(() => {
    setFullName(user?.full_name || '');
    setPhone(user?.phone || '');
  }, [user]);

  const handleSaveProfile = async (e: React.FormEvent) => {
    e.preventDefault();
    setSavingProfile(true);
    setSaved(false);
    try {
      await authService.updateProfile({ full_name: fullName.trim(), phone: phone.trim() || undefined });
      await refreshUser();
      setSaved(true);
      toast.success('Profile updated');
    } catch {
      toast.error('Failed to update profile');
    } finally {
      setSavingProfile(false);
    }
  };

  const handleChangePassword = async (e: React.FormEvent) => {
    e.preventDefault();
    if (newPassword !== confirmPassword) {
      toast.error('New passwords do not match');
      return;
    }
    setSavingPassword(true);
    try {
      await authService.changePassword(currentPassword, newPassword);
      setCurrentPassword('');
      setNewPassword('');
      setConfirmPassword('');
      toast.success('Password updated successfully');
    } catch {
      toast.error('Failed to update password');
    } finally {
      setSavingPassword(false);
    }
  };

  return (
    <div className="max-w-2xl mx-auto space-y-6">
      <h1 className="text-2xl font-bold text-slate-800">My Profile</h1>
      <form onSubmit={handleSaveProfile} className="card">
        <div className="flex items-center gap-4 mb-6">
          <div className="w-16 h-16 rounded-full bg-blue-500 flex items-center justify-center text-white text-2xl font-bold">
            {user?.full_name?.charAt(0).toUpperCase() || '?'}
          </div>
          <div>
            <p className="text-lg font-bold text-slate-800">{user?.full_name}</p>
            <p className="text-slate-500 text-sm">{user?.email}</p>
            <span className="badge bg-blue-100 text-blue-700 capitalize mt-1">{user?.role}</span>
          </div>
        </div>
        <div className="space-y-4">
          <div>
            <label className="label">Full Name</label>
            <input className="input-field" value={fullName} onChange={(e) => setFullName(e.target.value)} required minLength={2} />
          </div>
          <div>
            <label className="label">Phone</label>
            <input className="input-field" value={phone} onChange={(e) => setPhone(e.target.value)} placeholder="+1 555-0100" />
          </div>
          <div><label className="label">Email</label><input className="input-field" value={user?.email || ''} disabled /></div>
          <div><label className="label">Role</label><input className="input-field" value={user?.role || ''} disabled /></div>
        </div>
        <div className="flex gap-3 mt-6">
          <button type="submit" disabled={savingProfile} className="btn-primary text-sm">
            {savingProfile ? 'Saving...' : 'Save Changes'}
          </button>
          {saved && <p className="text-green-600 text-sm self-center">Changes saved</p>}
        </div>
      </form>
      <form onSubmit={handleChangePassword} className="card">
        <h3 className="font-semibold text-slate-800 mb-4">Change Password</h3>
        <div className="space-y-4">
          <div><label className="label">Current Password</label><input type="password" required value={currentPassword} onChange={(e) => setCurrentPassword(e.target.value)} className="input-field" /></div>
          <div><label className="label">New Password</label><input type="password" required minLength={8} value={newPassword} onChange={(e) => setNewPassword(e.target.value)} className="input-field" /></div>
          <div><label className="label">Confirm New Password</label><input type="password" required minLength={8} value={confirmPassword} onChange={(e) => setConfirmPassword(e.target.value)} className="input-field" /></div>
        </div>
        <button type="submit" disabled={savingPassword} className="btn-primary mt-4 text-sm">
          {savingPassword ? 'Updating...' : 'Update Password'}
        </button>
      </form>
    </div>
  );
}
