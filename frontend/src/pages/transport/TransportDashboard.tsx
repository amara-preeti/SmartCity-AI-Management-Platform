import { useQuery } from '@tanstack/react-query';
import { transportService } from '../../services/transportService';

export default function TransportDashboard() {
  const { data: routes, isError: routesError } = useQuery({ queryKey: ['transport-routes'], queryFn: transportService.listRoutes });
  const { data: disruptions, isError: disruptionsError } = useQuery({ queryKey: ['service-disruptions'], queryFn: transportService.listDisruptions });

  return (
    <div className="space-y-6">
      <h1 className="text-2xl font-bold text-slate-800">Public Transportation</h1>
      {(routesError || disruptionsError) && (
        <div className="bg-red-50 border border-red-200 rounded-lg px-4 py-2 text-sm text-red-700">
          Unable to load public transit status.
        </div>
      )}
      <div className="grid grid-cols-2 sm:grid-cols-3 gap-4">
        <div className="card"><p className="text-3xl font-bold text-blue-600">{routes?.length || 0}</p><p className="text-sm text-slate-500">Active Routes</p></div>
        <div className="card"><p className="text-3xl font-bold text-red-600">{disruptions?.length || 0}</p><p className="text-sm text-slate-500">Active Disruptions</p></div>
      </div>

      {disruptions && disruptions.length > 0 && (
        <div className="bg-red-50 border border-red-200 rounded-xl p-4">
          <h3 className="font-semibold text-red-800 mb-2">🚌 Service Disruptions</h3>
          {disruptions.map((d: any) => (
            <div key={d.id} className="text-sm text-red-700 py-1 border-t border-red-100 first:border-0">
              <strong>{d.title}</strong> — {d.disruption_type} (from {new Date(d.start_time).toLocaleString()})
            </div>
          ))}
        </div>
      )}

      <div className="card">
        <h3 className="font-semibold text-slate-800 mb-4">Routes</h3>
        {routes?.length === 0 ? (
          <div className="text-center py-8 text-slate-400">No transport routes configured yet</div>
        ) : (
          <div className="space-y-2">
            {routes?.map((r: any) => (
              <div key={r.id} className="flex items-center justify-between p-3 border border-slate-100 rounded-lg">
                <div>
                  <span className="font-mono text-blue-700 text-sm font-bold mr-3">{r.route_number}</span>
                  <span className="font-medium text-slate-800">{r.name}</span>
                </div>
                <span className="badge bg-blue-100 text-blue-700 capitalize">{r.route_type}</span>
              </div>
            ))}
          </div>
        )}
      </div>
    </div>
  );
}
