import { useQuery } from '@tanstack/react-query';
import { reportService } from '../../services/reportService';
import { useState } from 'react';

export default function ReportsPage() {
  const [reportType, setReportType] = useState('complaints');
  const { data, isLoading, refetch } = useQuery({
    queryKey: ['report', reportType],
    queryFn: () => reportService.getSummary(reportType),
    enabled: false,
  });

  return (
    <div className="space-y-6">
      <h1 className="text-2xl font-bold text-slate-800">Reports & Analytics</h1>
      <div className="card space-y-4">
        <div className="flex flex-wrap gap-3 items-end">
          <div>
            <label className="label">Report Type</label>
            <select value={reportType} onChange={(e) => setReportType(e.target.value)} className="input-field max-w-xs">
              <option value="complaints">Complaints Summary</option>
              <option value="traffic">Traffic Summary</option>
              <option value="waste">Waste Management</option>
            </select>
          </div>
          <button onClick={() => refetch()} disabled={isLoading} className="btn-primary text-sm py-2">
            {isLoading ? 'Generating...' : '📊 Generate Report'}
          </button>
          <button
            type="button"
            onClick={async () => {
              const blob = await reportService.exportCsv(reportType);
              const url = URL.createObjectURL(blob);
              const link = document.createElement('a');
              link.href = url;
              link.download = `${reportType}_report.csv`;
              link.click();
              URL.revokeObjectURL(url);
            }}
            className="btn-secondary text-sm py-2"
          >
            Export CSV
          </button>
        </div>
      </div>

      {data && (
        <div className="card">
          <h3 className="font-semibold text-slate-800 mb-4 capitalize">{data.report_type} Report</h3>
          {data.by_status && (
            <div className="mb-4">
              <p className="text-sm font-medium text-slate-600 mb-2">By Status</p>
              <div className="grid grid-cols-2 sm:grid-cols-3 gap-3">
                {Object.entries(data.by_status).map(([status, count]: [string, any]) => (
                  <div key={status} className="bg-slate-50 rounded-lg p-3">
                    <p className="text-lg font-bold text-slate-800">{count}</p>
                    <p className="text-xs text-slate-500 capitalize">{status.replace(/_/g, ' ')}</p>
                  </div>
                ))}
              </div>
            </div>
          )}
          {data.by_category && (
            <div>
              <p className="text-sm font-medium text-slate-600 mb-2">By Category</p>
              <div className="space-y-2">
                {Object.entries(data.by_category).sort((a: any, b: any) => b[1] - a[1]).map(([cat, count]: [string, any]) => (
                  <div key={cat} className="flex items-center justify-between text-sm">
                    <span className="text-slate-600 capitalize">{cat.replace(/_/g, ' ')}</span>
                    <span className="font-bold text-slate-800">{count}</span>
                  </div>
                ))}
              </div>
            </div>
          )}
        </div>
      )}
    </div>
  );
}
