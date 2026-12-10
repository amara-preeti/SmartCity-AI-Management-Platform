import { useQuery } from '@tanstack/react-query';
import { wasteService } from '../../services/wasteService';
import { BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer } from 'recharts';
import { Link } from 'react-router-dom';

export default function WasteDashboard() {
  const { data: binsData, isLoading: binsLoading, isError: binsError } = useQuery({ queryKey: ['waste-bins'], queryFn: () => wasteService.listBins({ page: 1, page_size: 100 }) });
  const { data: routes, isError: routesError } = useQuery({ queryKey: ['waste-routes'], queryFn: wasteService.listRoutes });

  const bins = binsData?.items || [];
  const needCollection = bins.filter((b: any) => b.fill_level_percent >= 80);
  const avgFill = bins.length ? Math.round(bins.reduce((s: number, b: any) => s + b.fill_level_percent, 0) / bins.length) : 0;

  // Distribution chart
  const fillRanges = [
    { label: '0-25%', count: bins.filter((b: any) => b.fill_level_percent < 25).length },
    { label: '25-50%', count: bins.filter((b: any) => b.fill_level_percent >= 25 && b.fill_level_percent < 50).length },
    { label: '50-75%', count: bins.filter((b: any) => b.fill_level_percent >= 50 && b.fill_level_percent < 75).length },
    { label: '75-100%', count: bins.filter((b: any) => b.fill_level_percent >= 75).length },
  ];

  return (
    <div className="space-y-6">
      <div className="flex items-center justify-between">
        <h1 className="text-2xl font-bold text-slate-800">Waste Management</h1>
        <Link to="/waste/map" className="btn-secondary text-sm">🗺️ Map View</Link>
      </div>

      {(binsError || routesError) && (
        <div className="bg-red-50 border border-red-200 rounded-lg px-4 py-2 text-sm text-red-700">
          Unable to load waste bin telemetry.
        </div>
      )}
      {binsLoading && <p className="text-xs text-slate-400">Loading waste telemetry...</p>}

      <div className="grid grid-cols-2 sm:grid-cols-4 gap-4">
        <div className="card"><p className="text-3xl font-bold text-slate-800">{bins.length}</p><p className="text-sm text-slate-500">Total Bins</p></div>
        <div className="card"><p className="text-3xl font-bold text-red-600">{needCollection.length}</p><p className="text-sm text-slate-500">Need Collection</p></div>
        <div className="card"><p className="text-3xl font-bold text-blue-600">{avgFill}%</p><p className="text-sm text-slate-500">Avg Fill Level</p></div>
        <div className="card"><p className="text-3xl font-bold text-slate-800">{routes?.length || 0}</p><p className="text-sm text-slate-500">Active Routes</p></div>
      </div>

      {needCollection.length > 0 && (
        <div className="bg-red-50 border border-red-200 rounded-xl p-4">
          <h3 className="font-semibold text-red-800 mb-2">🚨 {needCollection.length} bins require immediate collection</h3>
          <div className="space-y-1 max-h-40 overflow-y-auto">
            {needCollection.slice(0, 10).map((b: any) => (
              <div key={b.id} className="flex items-center justify-between text-sm">
                <span className="text-red-700">{b.bin_code} — {b.address}</span>
                <span className="font-bold text-red-800">{b.fill_level_percent}%</span>
              </div>
            ))}
          </div>
        </div>
      )}

      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
        <div className="card">
          <h3 className="font-semibold text-slate-800 mb-4">Fill Level Distribution</h3>
          <ResponsiveContainer width="100%" height={200}>
            <BarChart data={fillRanges}>
              <CartesianGrid strokeDasharray="3 3" stroke="#f1f5f9" />
              <XAxis dataKey="label" tick={{ fontSize: 11 }} />
              <YAxis tick={{ fontSize: 11 }} />
              <Tooltip />
              <Bar dataKey="count" fill="#22c55e" radius={[3, 3, 0, 0]} />
            </BarChart>
          </ResponsiveContainer>
        </div>
        <div className="card">
          <h3 className="font-semibold text-slate-800 mb-4">Bins by Fill Level</h3>
          <div className="space-y-3">
            {bins.slice(0, 8).map((b: any) => (
              <div key={b.id} className="flex items-center gap-3">
                <span className="text-xs text-slate-500 w-24 truncate">{b.bin_code}</span>
                <div className="flex-1 bg-slate-100 rounded-full h-3 overflow-hidden">
                  <div className={`h-full rounded-full transition-all ${b.fill_level_percent >= 80 ? 'bg-red-500' : b.fill_level_percent >= 60 ? 'bg-yellow-500' : 'bg-green-500'}`}
                    style={{ width: `${b.fill_level_percent}%` }} />
                </div>
                <span className="text-xs font-semibold w-10 text-right">{b.fill_level_percent}%</span>
              </div>
            ))}
          </div>
        </div>
      </div>
    </div>
  );
}
