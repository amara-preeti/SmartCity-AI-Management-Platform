import { useQuery } from '@tanstack/react-query';
import { trafficService } from '../../services/trafficService';
import { AreaChart, Area, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer, BarChart, Bar } from 'recharts';
import { Link } from 'react-router-dom';

const congestionColor: Record<string, string> = {
  free_flow: 'bg-green-100 text-green-700',
  light: 'bg-lime-100 text-lime-700',
  moderate: 'bg-yellow-100 text-yellow-700',
  heavy: 'bg-orange-100 text-orange-700',
  standstill: 'bg-red-100 text-red-700',
};

export default function TrafficDashboard() {
  const { data: observations } = useQuery({
    queryKey: ['traffic-observations'],
    queryFn: () => trafficService.listObservations({ page: 1, page_size: 20 }),
    refetchInterval: 60000,
  });
  const { data: alerts } = useQuery({
    queryKey: ['traffic-alerts'],
    queryFn: trafficService.listAlerts,
  });
  const { data: incidents } = useQuery({
    queryKey: ['traffic-incidents'],
    queryFn: () => trafficService.listIncidents({ is_resolved: false }),
  });

  const items = observations?.items || [];

  // Aggregate for chart
  const chartData = items.slice(0, 12).reverse().map((o: any) => ({
    time: new Date(o.recorded_at).toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' }),
    score: o.congestion_score,
    vehicles: o.vehicle_count,
    location: o.location_name,
  }));

  return (
    <div className="space-y-6">
      <div className="flex items-center justify-between">
        <h1 className="text-2xl font-bold text-slate-800">Traffic Management</h1>
        <Link to="/traffic/incidents" className="btn-secondary text-sm">🚦 Incidents</Link>
      </div>

      <p className="text-xs bg-amber-50 border border-amber-200 text-amber-700 rounded-lg px-3 py-2">
        ⚠️ Demo mode: This dashboard uses sample/manually imported traffic data. Live sensor feeds require additional hardware configuration.
      </p>

      {/* Alert strip */}
      {alerts && alerts.length > 0 && (
        <div className="space-y-2">
          {alerts.map((alert: any) => (
            <div key={alert.id} className={`rounded-lg px-4 py-2.5 text-sm flex items-center gap-2 ${alert.severity === 'critical' ? 'bg-red-100 text-red-800' : 'bg-amber-100 text-amber-800'}`}>
              <span>🚨</span>
              <strong>{alert.location_name}:</strong> {alert.message}
            </div>
          ))}
        </div>
      )}

      {/* Stats row */}
      <div className="grid grid-cols-2 sm:grid-cols-4 gap-4">
        <div className="card"><p className="text-3xl font-bold text-slate-800">{items.length}</p><p className="text-sm text-slate-500">Observation Points</p></div>
        <div className="card"><p className="text-3xl font-bold text-orange-600">{items.filter((o: any) => ['heavy','standstill'].includes(o.congestion_level)).length}</p><p className="text-sm text-slate-500">Heavy Congestion</p></div>
        <div className="card"><p className="text-3xl font-bold text-red-600">{incidents?.length || 0}</p><p className="text-sm text-slate-500">Active Incidents</p></div>
        <div className="card"><p className="text-3xl font-bold text-blue-600">{alerts?.length || 0}</p><p className="text-sm text-slate-500">Active Alerts</p></div>
      </div>

      {/* Charts */}
      {chartData.length > 0 ? (
        <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
          <div className="card">
            <h3 className="font-semibold text-slate-800 mb-4">Congestion Score Trend</h3>
            <ResponsiveContainer width="100%" height={200}>
              <AreaChart data={chartData}>
                <CartesianGrid strokeDasharray="3 3" stroke="#f1f5f9" />
                <XAxis dataKey="time" tick={{ fontSize: 10 }} />
                <YAxis domain={[0, 100]} tick={{ fontSize: 10 }} />
                <Tooltip />
                <Area type="monotone" dataKey="score" stroke="#f59e0b" fill="#fef3c7" strokeWidth={2} />
              </AreaChart>
            </ResponsiveContainer>
          </div>
          <div className="card">
            <h3 className="font-semibold text-slate-800 mb-4">Vehicle Count by Location</h3>
            <ResponsiveContainer width="100%" height={200}>
              <BarChart data={chartData.slice(0, 8)}>
                <CartesianGrid strokeDasharray="3 3" stroke="#f1f5f9" />
                <XAxis dataKey="location" tick={{ fontSize: 9 }} />
                <YAxis tick={{ fontSize: 10 }} />
                <Tooltip />
                <Bar dataKey="vehicles" fill="#3b82f6" radius={[3, 3, 0, 0]} />
              </BarChart>
            </ResponsiveContainer>
          </div>
        </div>
      ) : (
        <div className="card text-center py-10 text-slate-400">
          <p className="text-3xl mb-3">📊</p>
          <p className="font-medium">No traffic data yet</p>
          <p className="text-sm">Import CSV data or add observations to see charts</p>
        </div>
      )}

      {/* Observations table */}
      <div className="card p-0 overflow-hidden">
        <div className="px-6 py-4 border-b border-slate-200">
          <h3 className="font-semibold text-slate-800">Recent Observations</h3>
        </div>
        {items.length === 0 ? (
          <div className="py-10 text-center text-slate-400">No observations recorded yet</div>
        ) : (
          <table className="w-full text-sm">
            <thead className="bg-slate-50">
              <tr>
                <th className="text-left px-6 py-3 font-semibold text-slate-600">Location</th>
                <th className="text-left px-4 py-3 font-semibold text-slate-600">Congestion</th>
                <th className="text-left px-4 py-3 font-semibold text-slate-600">Vehicles</th>
                <th className="text-left px-4 py-3 font-semibold text-slate-600">Speed (km/h)</th>
                <th className="text-left px-4 py-3 font-semibold text-slate-600">Time</th>
              </tr>
            </thead>
            <tbody className="divide-y divide-slate-100">
              {items.map((o: any) => (
                <tr key={o.id} className="hover:bg-slate-50">
                  <td className="px-6 py-3 font-medium text-slate-800">{o.location_name}</td>
                  <td className="px-4 py-3"><span className={`badge ${congestionColor[o.congestion_level] || ''}`}>{o.congestion_level?.replace(/_/g, ' ')}</span></td>
                  <td className="px-4 py-3">{o.vehicle_count}</td>
                  <td className="px-4 py-3">{o.average_speed_kmh ?? '—'}</td>
                  <td className="px-4 py-3 text-slate-400">{new Date(o.recorded_at).toLocaleString()}</td>
                </tr>
              ))}
            </tbody>
          </table>
        )}
      </div>
    </div>
  );
}
