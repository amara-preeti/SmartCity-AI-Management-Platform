import { useQuery } from '@tanstack/react-query';
import { energyService } from '../../services/energyService';
import { AreaChart, Area, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer } from 'recharts';

export default function EnergyDashboard() {
  const { data: meters, isError: metersError } = useQuery({ queryKey: ['energy-meters'], queryFn: energyService.listMeters });
  const { data: readingsData, isError: readingsError } = useQuery({ queryKey: ['energy-readings'], queryFn: () => energyService.listReadings({ page: 1, page_size: 30 }) });

  const readings = readingsData?.items || [];
  const anomalies = readings.filter((r: any) => r.is_anomaly);
  const peakReadings = readings.filter((r: any) => r.is_peak_period);
  const totalKwh = readings.reduce((s: number, r: any) => s + (r.consumption_kwh || 0), 0).toFixed(1);

  const chartData = readings.slice(0, 24).reverse().map((r: any) => ({
    time: new Date(r.recorded_at).toLocaleString(),
    kwh: r.consumption_kwh,
    demand: r.demand_kw,
  }));

  return (
    <div className="space-y-6">
      <h1 className="text-2xl font-bold text-slate-800">Energy Management</h1>
      {(metersError || readingsError) && (
        <div className="bg-red-50 border border-red-200 rounded-lg px-4 py-2 text-sm text-red-700">
          Unable to load energy telemetry.
        </div>
      )}
      <div className="grid grid-cols-2 sm:grid-cols-4 gap-4">
        <div className="card"><p className="text-3xl font-bold text-yellow-600">{meters?.length || 0}</p><p className="text-sm text-slate-500">Active Meters</p></div>
        <div className="card"><p className="text-3xl font-bold text-slate-800">{totalKwh}</p><p className="text-sm text-slate-500">Total kWh (recent)</p></div>
        <div className="card"><p className="text-3xl font-bold text-orange-600">{peakReadings.length}</p><p className="text-sm text-slate-500">Peak Period Readings</p></div>
        <div className="card"><p className="text-3xl font-bold text-red-600">{anomalies.length}</p><p className="text-sm text-slate-500">Anomalies</p></div>
      </div>
      <div className="card">
        <h3 className="font-semibold text-slate-800 mb-4">Energy Consumption Trend</h3>
        {chartData.length > 0 ? (
          <ResponsiveContainer width="100%" height={220}>
            <AreaChart data={chartData}>
              <CartesianGrid strokeDasharray="3 3" stroke="#f1f5f9" />
              <XAxis dataKey="time" tick={{ fontSize: 9 }} />
              <YAxis tick={{ fontSize: 10 }} />
              <Tooltip />
              <Area type="monotone" dataKey="kwh" stroke="#f59e0b" fill="#fef3c7" strokeWidth={2} name="kWh" />
            </AreaChart>
          </ResponsiveContainer>
        ) : (
          <div className="h-52 flex items-center justify-center text-slate-400">No energy readings yet</div>
        )}
      </div>
    </div>
  );
}
