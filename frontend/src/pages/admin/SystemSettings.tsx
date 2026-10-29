export default function SystemSettings() {
  return (
    <div className="space-y-4">
      <h1 className="text-2xl font-bold text-slate-800">System Settings</h1>
      <div className="card text-center py-12 text-slate-400">
        <p className="text-3xl mb-3">⚙️</p>
        <p className="font-medium">Platform configuration</p>
        <p className="text-sm">SMTP, notification templates, rate limits, and system configuration</p>
      </div>
    </div>
  );
}
