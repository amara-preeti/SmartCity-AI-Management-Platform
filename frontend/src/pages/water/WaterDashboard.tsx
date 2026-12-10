import { useQuery } from '@tanstack/react-query';
import { waterService } from '../../services/waterService';
import { LineChart, Line, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer } from 'recharts';

export default function WaterDashboard() {
  const { data: metersData, isError: metersError } = useQuery({ queryKey: ['water-meters'], queryFn: waterService.listMeters });
  const { data: readingsData, isLoading: readingsLoading, isError: readingsError } = useQuery({ queryKey: ['water-readings'], queryFn: () => waterService.listReadings({ page: 1, page_size: 30 }) });

  const readings = readingsData?.items || [];
  const anomalies = readings.filter((r: any) => r.is_anomaly);
  const scoredReadings = readings.filter((r: any) => typeof r.quality_score === 'number');
  const avgQuality = scoredReadings.length
    ? (scoredReadings.reduce((acc: number, r: any) => acc + r.quality_score, 0) / scoredReadings.length).toFixed(1)
    : '—';

  const chartData = readings.slice(0, 20).reverse().map((r: any) => ({
    time: new Date(r.recorded_at).toLocaleDateString(),
    consumption: r.consumption_liters,
    quality: r.quality_score,
  }));

  return (
    <div className="space-y-6">
      <h1 className="text-2xl font-bold text-slate-800">Water Management</h1>
      {(metersError || readingsError) && (
        <div className="bg-red-50 border border-red-200 rounded-lg px-4 py-2 text-sm text-red-700">
          Unable to load live water telemetry.
        </div>
      )}
      {readingsLoading && <p className="text-xs text-slate-400">Loading telemetry...</p>}
      <div className="grid grid-cols-2 sm:grid-cols-4 gap-4">
        <div className="card"><p className="text-3xl font-bold text-blue-600">{metersData?.length || 0}</p><p className="text-sm text-slate-500">Active Meters</p></div>
        <div className="card"><p className="text-3xl font-bold text-slate-800">{readings.length}</p><p className="text-sm text-slate-500">Recent Readings</p></div>
        <div className="card"><p className="text-3xl font-bold text-red-600">{anomalies.length}</p><p className="text-sm text-slate-500">Anomalies Detected</p></div>
        <div className="card"><p className="text-3xl font-bold text-green-600">{avgQuality}</p><p className="text-sm text-slate-500">Avg Quality Score</p></div>
      </div>
      {anomalies.length > 0 && (
        <div className="bg-red-50 border border-red-200 rounded-xl p-4">
          <h3 className="font-semibold text-red-800 mb-2">⚠️ {anomalies.length} anomalous readings detected</h3>
          <p className="text-sm text-red-700">Review these readings for potential leaks or meter faults.</p>
        </div>
      )}
      <div className="card">
        <h3 className="font-semibold text-slate-800 mb-4">Consumption Trend (last 20 readings)</h3>
        {chartData.length > 0 ? (
          <ResponsiveContainer width="100%" height={220}>
            <LineChart data={chartData}>
              <CartesianGrid strokeDasharray="3 3" stroke="#f1f5f9" />
              <XAxis dataKey="time" tick={{ fontSize: 10 }} />
              <YAxis tick={{ fontSize: 10 }} />
              <Tooltip />
              <Line type="monotone" dataKey="consumption" stroke="#3b82f6" strokeWidth={2} dot={false} name="Liters" />
            </LineChart>
          </ResponsiveContainer>
        ) : (
          <div className="h-52 flex items-center justify-center text-slate-400">No readings data yet</div>
        )}
      </div>
    </div>
  );
}
