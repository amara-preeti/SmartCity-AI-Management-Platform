import React, { useState } from 'react';
import toast from 'react-hot-toast';

export default function SystemSettings() {
  const [rateLimitPerMin, setRateLimitPerMin] = useState(100);
  const [maxUploadMb, setMaxUploadMb] = useState(10);
  const [aiAutoClassify, setAiAutoClassify] = useState(true);
  const [emailAlerts, setEmailAlerts] = useState(false);

  const handleSave = (e: React.FormEvent) => {
    e.preventDefault();
    localStorage.setItem(
      'smartcity_admin_settings',
      JSON.stringify({ rateLimitPerMin, maxUploadMb, aiAutoClassify, emailAlerts })
    );
    toast.success('System settings saved');
  };

  return (
    <div className="max-w-2xl space-y-6">
      <h1 className="text-2xl font-bold text-slate-800">System Settings</h1>
      <form onSubmit={handleSave} className="card space-y-5">
        <div>
          <label className="label">API Rate Limit (requests / min)</label>
          <input
            type="number"
            min={10}
            max={10000}
            value={rateLimitPerMin}
            onChange={(e) => setRateLimitPerMin(Number(e.target.value))}
            className="input-field"
          />
        </div>
        <div>
          <label className="label">Max Attachment Size (MB)</label>
          <input
            type="number"
            min={1}
            max={100}
            value={maxUploadMb}
            onChange={(e) => setMaxUploadMb(Number(e.target.value))}
            className="input-field"
          />
        </div>
        <label className="flex items-center gap-3 text-sm text-slate-700">
          <input
            type="checkbox"
            checked={aiAutoClassify}
            onChange={(e) => setAiAutoClassify(e.target.checked)}
          />
          Enable AI Auto-Classification for incoming complaints
        </label>
        <label className="flex items-center gap-3 text-sm text-slate-700">
          <input
            type="checkbox"
            checked={emailAlerts}
            onChange={(e) => setEmailAlerts(e.target.checked)}
          />
          Enable SMTP Email Notifications
        </label>
        <button type="submit" className="btn-primary text-sm">Save Configuration</button>
      </form>
    </div>
  );
}
