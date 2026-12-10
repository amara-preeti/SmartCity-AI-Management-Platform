import { useQuery } from '@tanstack/react-query';
import { environmentService } from '../../services/environmentService';
import { LineChart, Line, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer } from 'recharts';

function AQIBadge({ aqi }: { aqi: number }) {
  let label = 'Good', color = 'bg-green-100 text-green-700';
  if (aqi > 50) { label = 'Moderate'; color = 'bg-yellow-100 text-yellow-700'; }
  if (aqi > 100) { label = 'Unhealthy'; color = 'bg-orange-100 text-orange-700'; }
  if (aqi > 150) { label = 'Very Unhealthy'; color = 'bg-red-100 text-red-700'; }
  if (aqi > 200) { label = 'Hazardous'; color = 'bg-purple-100 text-purple-700'; }
  return <span className={`badge ${color}`}>{label} (AQI: {aqi})</span>;
}

export default function EnvironmentDashboard() {
  const { data: sensors, isError: sensorsError } = useQuery({ queryKey: ['env-sensors'], queryFn: environmentService.listSensors });
  const { data: aqData, isLoading: aqLoading, isError: aqError } = useQuery({ queryKey: ['air-quality'], queryFn: () => environmentService.listAirQuality({ page: 1, page_size: 30 }) });

  const readings = aqData?.items || [];
  const latestAqi = readings[0]?.aqi || 0;
  const chartData = readings.slice(0, 15).reverse().map((r: any) => ({
    time: new Date(r.recorded_at).toLocaleDateString(),
    aqi: r.aqi,
    pm25: r.pm25,
    temperature: r.temperature_c,
  }));

  return (
    <div className="space-y-6">
      <h1 className="text-2xl font-bold text-slate-800">Environmental Monitoring</h1>
      {(sensorsError || aqError) && (
        <div className="bg-red-50 border border-red-200 rounded-lg px-4 py-2 text-sm text-red-700">
          Unable to load air quality sensor telemetry.
        </div>
      )}
      {aqLoading && <p className="text-xs text-slate-400">Loading environmental telemetry...</p>}
      <div className="grid grid-cols-2 sm:grid-cols-4 gap-4">
        <div className="card"><p className="text-3xl font-bold text-green-600">{sensors?.length || 0}</p><p className="text-sm text-slate-500">Active Sensors</p></div>
        <div className="card col-span-2">
          <p className="text-sm text-slate-500 mb-1">Current Air Quality</p>
          {latestAqi > 0 ? <AQIBadge aqi={latestAqi} /> : <span className="text-slate-400 text-sm">No data</span>}
        </div>
        <div className="card"><p className="text-3xl font-bold text-blue-600">{readings.length}</p><p className="text-sm text-slate-500">Readings (recent)</p></div>
      </div>
      <div className="card">
        <h3 className="font-semibold text-slate-800 mb-4">AQI Trend</h3>
        {chartData.length > 0 ? (
          <ResponsiveContainer width="100%" height={220}>
            <LineChart data={chartData}>
              <CartesianGrid strokeDasharray="3 3" stroke="#f1f5f9" />
              <XAxis dataKey="time" tick={{ fontSize: 10 }} />
              <YAxis tick={{ fontSize: 10 }} />
              <Tooltip />
              <Line type="monotone" dataKey="aqi" stroke="#22c55e" strokeWidth={2} dot={false} name="AQI" />
              <Line type="monotone" dataKey="pm25" stroke="#ef4444" strokeWidth={1.5} dot={false} name="PM2.5" />
            </LineChart>
          </ResponsiveContainer>
        ) : (
          <div className="h-52 flex items-center justify-center text-slate-400">No environmental data yet</div>
        )}
      </div>
    </div>
  );
}
