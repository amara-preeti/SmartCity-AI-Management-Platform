import { useQuery } from '@tanstack/react-query';
import { analyticsService } from '../../services/analyticsService';
import { Link } from 'react-router-dom';
import { useAuth } from '../../hooks/useAuth';
import {
  BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer,
  PieChart, Pie, Cell, Legend
} from 'recharts';

const COLORS = ['#3b82f6', '#22c55e', '#f59e0b', '#ef4444', '#8b5cf6', '#06b6d4'];

function StatCard({ label, value, icon, color }: { label: string; value: string | number; icon: string; color: string }) {
  return (
    <div className="card flex items-start gap-4">
      <div className={`text-3xl p-3 rounded-xl ${color}`}>{icon}</div>
      <div>
        <p className="text-2xl font-bold text-slate-800">{value}</p>
        <p className="text-sm text-slate-500">{label}</p>
      </div>
    </div>
  );
}

export default function AdminDashboard() {
  const { user } = useAuth();
  const { data: stats, isLoading } = useQuery({
    queryKey: ['dashboard-stats'],
    queryFn: analyticsService.getDashboardStats,
    refetchInterval: 30000,
  });

  const { data: trend } = useQuery({
    queryKey: ['complaint-trend'],
    queryFn: () => analyticsService.getComplaintTrend(30),
  });

  if (isLoading) {
    return (
      <div className="flex items-center justify-center h-64">
        <div className="animate-spin rounded-full h-10 w-10 border-b-2 border-blue-600" />
      </div>
    );
  }

  const statusData = stats?.charts?.complaints_by_status || [];
  const categoryData = stats?.charts?.complaints_by_category?.slice(0, 5) || [];

  return (
    <div className="space-y-6">
      <div className="flex items-center justify-between">
        <div>
          <h1 className="text-2xl font-bold text-slate-800">City Administration Dashboard</h1>
          <p className="text-slate-500 text-sm mt-1">Welcome back, {user?.full_name}</p>
        </div>
        <div className="text-xs text-slate-400 bg-slate-100 px-3 py-1.5 rounded-full">
          🟢 Live — updates every 30s
        </div>
      </div>

      {/* KPI Cards */}
      <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
        <StatCard label="Total Complaints" value={stats?.complaints?.total ?? 0} icon="📋" color="bg-blue-100" />
        <StatCard label="Open Complaints" value={stats?.complaints?.open ?? 0} icon="🔔" color="bg-amber-100" />
        <StatCard label="Resolution Rate" value={`${stats?.complaints?.resolution_rate ?? 0}%`} icon="✅" color="bg-green-100" />
        <StatCard label="Active Incidents" value={stats?.incidents?.active ?? 0} icon="🚨" color="bg-red-100" />
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-4 gap-4">
        <StatCard label="Active Users" value={stats?.users?.total_active ?? 0} icon="👥" color="bg-purple-100" />
        <StatCard label="Bins Need Collection" value={stats?.waste?.bins_needing_collection ?? 0} icon="🗑️" color="bg-orange-100" />
        <div className="col-span-2 card flex items-center justify-between">
          <div>
            <p className="text-sm text-slate-500 mb-1">Quick Actions</p>
            <div className="flex gap-2 flex-wrap">
              <Link to="/complaints/create" className="btn-primary text-xs py-1.5 px-3">+ New Complaint</Link>
              <Link to="/incidents/create" className="btn-secondary text-xs py-1.5 px-3">+ New Incident</Link>
              <Link to="/reports" className="btn-secondary text-xs py-1.5 px-3">📊 Reports</Link>
            </div>
          </div>
        </div>
      </div>

      {/* Charts Row */}
      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
        {/* Complaint Trend */}
        <div className="card">
          <h3 className="font-semibold text-slate-800 mb-4">Complaints (30 days)</h3>
          {trend && trend.length > 0 ? (
            <ResponsiveContainer width="100%" height={220}>
              <BarChart data={trend} margin={{ top: 5, right: 10, left: -10, bottom: 5 }}>
                <CartesianGrid strokeDasharray="3 3" stroke="#f1f5f9" />
                <XAxis dataKey="date" tick={{ fontSize: 11 }} tickFormatter={(v) => v.slice(5)} />
                <YAxis tick={{ fontSize: 11 }} />
                <Tooltip />
                <Bar dataKey="count" fill="#3b82f6" radius={[3, 3, 0, 0]} />
              </BarChart>
            </ResponsiveContainer>
          ) : (
            <div className="h-52 flex items-center justify-center text-slate-400 text-sm">No trend data yet</div>
          )}
        </div>

        {/* By Status Pie */}
        <div className="card">
          <h3 className="font-semibold text-slate-800 mb-4">Complaints by Status</h3>
          {statusData.length > 0 ? (
            <ResponsiveContainer width="100%" height={220}>
              <PieChart>
                <Pie data={statusData} dataKey="count" nameKey="status" cx="50%" cy="50%" outerRadius={80} label={({ name, percent }) => `${name} ${(percent * 100).toFixed(0)}%`}>
                  {statusData.map((_: any, i: number) => <Cell key={i} fill={COLORS[i % COLORS.length]} />)}
                </Pie>
                <Tooltip />
              </PieChart>
            </ResponsiveContainer>
          ) : (
            <div className="h-52 flex items-center justify-center text-slate-400 text-sm">No data yet</div>
          )}
        </div>
      </div>

      {/* Category breakdown */}
      {categoryData.length > 0 && (
        <div className="card">
          <h3 className="font-semibold text-slate-800 mb-4">Top Complaint Categories</h3>
          <div className="space-y-3">
            {categoryData.map((item: any, i: number) => {
              const max = categoryData[0]?.count || 1;
              return (
                <div key={i} className="flex items-center gap-3">
                  <span className="text-xs text-slate-500 w-36 capitalize">{item.category?.replace(/_/g, ' ')}</span>
                  <div className="flex-1 bg-slate-100 rounded-full h-2.5 overflow-hidden">
                    <div
                      className="h-full rounded-full bg-blue-500 transition-all"
                      style={{ width: `${(item.count / max) * 100}%` }}
                    />
                  </div>
                  <span className="text-xs font-semibold text-slate-700 w-8 text-right">{item.count}</span>
                </div>
              );
            })}
          </div>
        </div>
      )}
    </div>
  );
}
