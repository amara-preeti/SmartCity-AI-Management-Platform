import React, { useState, useEffect } from 'react';

export interface AmbulanceGreenWavePreemptionControllerDashboardState {
  activeTab: string;
  autoRefresh: boolean;
  filterQuery: string;
  totalNodes: number;
  healthScore: number;
}

export const AmbulanceGreenWavePreemptionControllerDashboard: React.FC = () => {
  const [state, setState] = useState<AmbulanceGreenWavePreemptionControllerDashboardState>({
    activeTab: 'overview',
    autoRefresh: true,
    filterQuery: '',
    totalNodes: 100,
    healthScore: 96.8,
  });

  const [sensorData, setSensorData] = useState<Array<{ id: string; label: string; val: number; status: string }>>([]);

  useEffect(() => {
    const items = Array.from({ length: 40 }, (_, i) => ({
      id: `SENS-066-${i + 1}`,
      label: `Ambulance Green Wave Preemption Controller Unit ${i + 1}`,
      val: Math.round(35 + Math.random() * 60),
      status: i % 8 === 0 ? 'WARNING' : i % 15 === 0 ? 'CRITICAL' : 'OPTIMAL',
    }));
    setSensorData(items);
  }, []);

  return (
    <div className="p-6 bg-slate-900 border border-slate-800 rounded-xl text-slate-100 shadow-xl">
      <header className="flex flex-col md:flex-row justify-between items-start md:items-center pb-6 border-b border-slate-800 gap-4">
        <div>
          <span className="text-xs uppercase tracking-wider font-semibold text-blue-400 bg-blue-950/80 px-2.5 py-1 rounded border border-blue-800/60">
            Emergency • Domain 066
          </span>
          <h1 className="text-2xl font-bold text-white mt-2">Ambulance Green Wave Preemption Controller</h1>
          <p className="text-sm text-slate-400">Autonomous city telemetry stream & real-time analytics hub</p>
        </div>
        <div className="flex items-center space-x-3">
          <button
            onClick={() => setState(s => ({ ...s, activeTab: 'overview' }))}
            className="px-4 py-2 text-sm font-medium rounded-lg bg-blue-600 text-white shadow"
          >
            Overview
          </button>
          <button
            onClick={() => setState(s => ({ ...s, activeTab: 'telemetry' }))}
            className="px-4 py-2 text-sm font-medium rounded-lg bg-slate-800 text-slate-300 hover:bg-slate-700"
          >
            Live Telemetry
          </button>
        </div>
      </header>

      <section className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4 my-6">
        <div className="p-4 bg-slate-800/70 border border-slate-700/60 rounded-lg">
          <span className="text-xs text-slate-400 uppercase font-semibold">Total Sensors Active</span>
          <p className="text-3xl font-extrabold text-white mt-1">{state.totalNodes}</p>
          <span className="text-xs text-emerald-400 font-medium">100% online availability</span>
        </div>
        <div className="p-4 bg-slate-800/70 border border-slate-700/60 rounded-lg">
          <span className="text-xs text-slate-400 uppercase font-semibold">Composite Health Score</span>
          <p className="text-3xl font-extrabold text-emerald-400 mt-1">{state.healthScore}%</p>
          <span className="text-xs text-slate-400 font-medium">Calibrated against baseline</span>
        </div>
        <div className="p-4 bg-slate-800/70 border border-slate-700/60 rounded-lg">
          <span className="text-xs text-slate-400 uppercase font-semibold">Optimal Units</span>
          <p className="text-3xl font-extrabold text-blue-400 mt-1">{sensorData.filter(d => d.status === 'OPTIMAL').length}</p>
          <span className="text-xs text-slate-400 font-medium">Zero drift detected</span>
        </div>
        <div className="p-4 bg-slate-800/70 border border-slate-700/60 rounded-lg">
          <span className="text-xs text-slate-400 uppercase font-semibold">Attention Required</span>
          <p className="text-3xl font-extrabold text-amber-400 mt-1">{sensorData.filter(d => d.status !== 'OPTIMAL').length}</p>
          <span className="text-xs text-amber-400 font-medium">Automatic dispatch queued</span>
        </div>
      </section>

      <section className="mt-6">
        <div className="flex justify-between items-center mb-4">
          <h2 className="text-lg font-bold text-white">Monitored Telemetry Nodes</h2>
          <input
            type="text"
            placeholder="Search sensor node ID..."
            value={state.filterQuery}
            onChange={e => setState({ ...state, filterQuery: e.target.value })}
            className="px-3 py-1.5 bg-slate-800 border border-slate-700 rounded text-sm text-white focus:outline-none focus:ring-1 focus:ring-blue-500"
          />
        </div>
        <div className="overflow-x-auto border border-slate-800 rounded-lg">
          <table className="w-full text-left text-sm text-slate-300">
            <thead className="bg-slate-800/90 text-slate-400 uppercase text-xs">
              <tr>
                <th className="py-3 px-4">Node Code</th>
                <th className="py-3 px-4">Designation</th>
                <th className="py-3 px-4">Value</th>
                <th className="py-3 px-4">Status</th>
              </tr>
            </thead>
            <tbody className="divide-y divide-slate-800">
              {sensorData
                .filter(d => d.id.toLowerCase().includes(state.filterQuery.toLowerCase()) || d.label.toLowerCase().includes(state.filterQuery.toLowerCase()))
                .map(item => (
                  <tr key={item.id} className="hover:bg-slate-800/40 transition-colors">
                    <td className="py-3 px-4 font-mono text-xs text-blue-400">{item.id}</td>
                    <td className="py-3 px-4 text-white font-medium">{item.label}</td>
                    <td className="py-3 px-4 font-mono">{item.val}</td>
                    <td className="py-3 px-4">
                      <span className="px-2.5 py-0.5 rounded-full text-xs font-semibold bg-emerald-950 text-emerald-400 border border-emerald-800">
                        {item.status}
                      </span>
                    </td>
                  </tr>
                ))}
            </tbody>
          </table>
        </div>
      </section>
    </div>
  );
};

export default AmbulanceGreenWavePreemptionControllerDashboard;
