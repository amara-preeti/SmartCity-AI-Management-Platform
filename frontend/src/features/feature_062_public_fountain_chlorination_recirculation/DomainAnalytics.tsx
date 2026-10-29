import React, { useState } from 'react';

export interface PublicFountainChlorinationRecirculationAnalyticsProps {
  domainId?: string;
  refreshInterval?: number;
}

export const PublicFountainChlorinationRecirculationAnalytics: React.FC<PublicFountainChlorinationRecirculationAnalyticsProps> = ({ domainId = '062', refreshInterval = 30 }) => {
  const [selectedHorizon, setSelectedHorizon] = useState<'1h' | '24h' | '7d'>('24h');

  const historicalSnapshots = [
    { time: '00:00', baseline: 45.2, observed: 46.1, deviation: 0.9 },
    { time: '04:00', baseline: 42.0, observed: 41.8, deviation: -0.2 },
    { time: '08:00', baseline: 68.5, observed: 71.4, deviation: 2.9 },
    { time: '12:00', baseline: 74.0, observed: 75.2, deviation: 1.2 },
    { time: '16:00', baseline: 79.8, observed: 82.0, deviation: 2.2 },
    { time: '20:00', baseline: 58.1, observed: 57.5, deviation: -0.6 },
  ];

  return (
    <div className="p-6 bg-slate-900 border border-slate-800 rounded-xl text-slate-200">
      <div className="flex justify-between items-center mb-6">
        <div>
          <h2 className="text-xl font-bold text-white">Public Fountain Chlorination Recirculation — Performance Analytics</h2>
          <p className="text-xs text-slate-400">Statistical distribution, trend analysis and predictive variance • {domainId} ({refreshInterval}s refresh)</p>
        </div>
        <div className="flex space-x-1 bg-slate-800 p-1 rounded-lg">
          {(['1h', '24h', '7d'] as const).map(horizon => (
            <button
              key={horizon}
              onClick={() => setSelectedHorizon(horizon)}
              className="px-3 py-1 text-xs font-semibold rounded bg-blue-600 text-white"
            >
              {horizon.toUpperCase()}
            </button>
          ))}
        </div>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-3 gap-4 mb-6">
        <div className="bg-slate-800/50 p-4 rounded-lg border border-slate-700/50">
          <span className="text-xs text-slate-400">Mean Absolute Deviation</span>
          <p className="text-2xl font-bold text-white mt-1">1.34</p>
          <span className="text-xs text-emerald-400">Within 95% confidence band</span>
        </div>
        <div className="bg-slate-800/50 p-4 rounded-lg border border-slate-700/50">
          <span className="text-xs text-slate-400">Predicted Load Delta</span>
          <p className="text-2xl font-bold text-blue-400 mt-1">+3.2%</p>
          <span className="text-xs text-slate-400">Forecast horizon: {selectedHorizon}</span>
        </div>
        <div className="bg-slate-800/50 p-4 rounded-lg border border-slate-700/50">
          <span className="text-xs text-slate-400">Model Accuracy R²</span>
          <p className="text-2xl font-bold text-emerald-400 mt-1">0.978</p>
          <span className="text-xs text-slate-400">Locally trained offline engine</span>
        </div>
      </div>

      <div className="overflow-x-auto border border-slate-800 rounded-lg">
        <table className="w-full text-left text-sm text-slate-300">
          <thead className="bg-slate-800 text-slate-400 uppercase text-xs">
            <tr>
              <th className="py-2.5 px-4">Interval Time</th>
              <th className="py-2.5 px-4">Baseline Metric</th>
              <th className="py-2.5 px-4">Observed Metric</th>
              <th className="py-2.5 px-4">Deviation</th>
            </tr>
          </thead>
          <tbody className="divide-y divide-slate-800">
            {historicalSnapshots.map((row, idx) => (
              <tr key={idx} className="hover:bg-slate-800/40">
                <td className="py-2.5 px-4 font-mono text-xs text-slate-300">{row.time}</td>
                <td className="py-2.5 px-4 font-mono">{row.baseline}</td>
                <td className="py-2.5 px-4 font-mono">{row.observed}</td>
                <td className="py-2.5 px-4 font-mono text-xs font-semibold text-emerald-400">
                  {row.deviation}
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </div>
  );
};

export default PublicFountainChlorinationRecirculationAnalytics;
