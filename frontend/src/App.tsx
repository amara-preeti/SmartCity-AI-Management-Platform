import React, { Suspense, lazy } from 'react';
import { Routes, Route, Navigate } from 'react-router-dom';
import { AuthProvider } from './context/AuthContext';
import { ErrorBoundary } from './components/common/ErrorBoundary';
import { useAuth } from './hooks/useAuth';
import Layout from './components/layout/Layout';
import AuthLayout from './components/layout/AuthLayout';

// Auth Pages
import LoginPage from './pages/auth/LoginPage';
import RegisterPage from './pages/auth/RegisterPage';
import ForgotPasswordPage from './pages/auth/ForgotPasswordPage';
import ResetPasswordPage from './pages/auth/ResetPasswordPage';

// Dashboard Pages
import CitizenDashboard from './pages/dashboard/CitizenDashboard';
const AdminDashboard = lazy(() => import('./pages/dashboard/AdminDashboard'));
import OfficerDashboard from './pages/dashboard/OfficerDashboard';
import EmergencyDashboard from './pages/dashboard/EmergencyDashboard';

// Complaint Pages
import ComplaintListPage from './pages/complaints/ComplaintListPage';
import ComplaintCreatePage from './pages/complaints/ComplaintCreatePage';
import ComplaintDetailPage from './pages/complaints/ComplaintDetailPage';
import ComplaintEditPage from './pages/complaints/ComplaintEditPage';

// Traffic Pages
const TrafficDashboard = lazy(() => import('./pages/traffic/TrafficDashboard'));
import TrafficIncidents from './pages/traffic/TrafficIncidents';

// Waste Pages
import WasteDashboard from './pages/waste/WasteDashboard';
const WasteBinMap = lazy(() => import('./pages/waste/WasteBinMap'));

// Water Pages
import WaterDashboard from './pages/water/WaterDashboard';

// Energy Pages
import EnergyDashboard from './pages/energy/EnergyDashboard';

// Environment Pages
import EnvironmentDashboard from './pages/environment/EnvironmentDashboard';

// Transport Pages
import TransportDashboard from './pages/transport/TransportDashboard';

// Incident Pages
import IncidentListPage from './pages/incidents/IncidentListPage';
import IncidentCreatePage from './pages/incidents/IncidentCreatePage';
import IncidentDetailPage from './pages/incidents/IncidentDetailPage';

// Admin Pages
const UserManagement = lazy(() => import('./pages/admin/UserManagement'));
import DepartmentManagement from './pages/admin/DepartmentManagement';
import SystemSettings from './pages/admin/SystemSettings';
import AuditLogs from './pages/admin/AuditLogs';

// Other Pages
import NotificationCenter from './pages/notifications/NotificationCenter';
const ReportsPage = lazy(() => import('./pages/reports/ReportsPage'));
import ProfilePage from './pages/profile/ProfilePage';
import NotFoundPage from './pages/NotFoundPage';
import { UserRole } from './types';

interface ProtectedRouteProps {
  children: React.ReactNode;
  allowedRoles?: UserRole[];
}

function ProtectedRoute({ children, allowedRoles }: ProtectedRouteProps) {
  const { user, isAuthenticated, isLoading } = useAuth();

  if (isLoading) {
    return (
      <div className="min-h-screen flex items-center justify-center bg-slate-50">
        <div className="animate-spin rounded-full h-10 w-10 border-b-2 border-primary-600" />
      </div>
    );
  }

  if (!isAuthenticated) {
    return <Navigate to="/login" replace />;
  }

  if (allowedRoles && user && !allowedRoles.includes(user.role)) {
    return <Navigate to="/dashboard" replace />;
  }

  return <>{children}</>;
}

function DashboardRedirect() {
  const { user } = useAuth();

  const dashboardMap: Record<UserRole, string> = {
    citizen: '/dashboard/citizen',
    admin: '/dashboard/admin',
    officer: '/dashboard/officer',
    emergency: '/dashboard/emergency',
  };

  if (!user) return <Navigate to="/login" replace />;
  return <Navigate to={dashboardMap[user.role] || '/dashboard/citizen'} replace />;
}

function App() {
  return (
    <ErrorBoundary>
      <AuthProvider>
      <Suspense fallback={<div className="min-h-screen flex items-center justify-center"><div className="animate-spin rounded-full h-10 w-10 border-b-2 border-blue-600" /></div>}>
        <Routes>
        {/* Public Auth Routes */}
        <Route element={<AuthLayout />}>
          <Route path="/login" element={<LoginPage />} />
          <Route path="/register" element={<RegisterPage />} />
          <Route path="/forgot-password" element={<ForgotPasswordPage />} />
          <Route path="/reset-password" element={<ResetPasswordPage />} />
        </Route>

        {/* Protected Application Routes */}
        <Route
          element={
            <ProtectedRoute>
              <Layout />
            </ProtectedRoute>
          }
        >
          {/* Dashboard Routes */}
          <Route path="/dashboard" element={<DashboardRedirect />} />
          <Route
            path="/dashboard/citizen"
            element={
              <ProtectedRoute allowedRoles={['citizen', 'admin']}>
                <CitizenDashboard />
              </ProtectedRoute>
            }
          />
          <Route
            path="/dashboard/admin"
            element={
              <ProtectedRoute allowedRoles={['admin']}>
                <AdminDashboard />
              </ProtectedRoute>
            }
          />
          <Route
            path="/dashboard/officer"
            element={
              <ProtectedRoute allowedRoles={['officer', 'admin']}>
                <OfficerDashboard />
              </ProtectedRoute>
            }
          />
          <Route
            path="/dashboard/emergency"
            element={
              <ProtectedRoute allowedRoles={['emergency', 'admin']}>
                <EmergencyDashboard />
              </ProtectedRoute>
            }
          />

          {/* Complaint Routes */}
          <Route path="/complaints" element={<ComplaintListPage />} />
          <Route path="/complaints/create" element={<ComplaintCreatePage />} />
          <Route path="/complaints/:id" element={<ComplaintDetailPage />} />
          <Route path="/complaints/:id/edit" element={<ComplaintEditPage />} />

          {/* Traffic Routes */}
          <Route path="/traffic" element={<TrafficDashboard />} />
          <Route path="/traffic/incidents" element={<TrafficIncidents />} />

          {/* Waste Routes */}
          <Route path="/waste" element={<WasteDashboard />} />
          <Route path="/waste/map" element={<WasteBinMap />} />

          {/* Water Routes */}
          <Route path="/water" element={<WaterDashboard />} />

          {/* Energy Routes */}
          <Route path="/energy" element={<EnergyDashboard />} />

          {/* Environment Routes */}
          <Route path="/environment" element={<EnvironmentDashboard />} />

          {/* Transport Routes */}
          <Route path="/transport" element={<TransportDashboard />} />

          {/* Incident Routes */}
          <Route path="/incidents" element={<IncidentListPage />} />
          <Route path="/incidents/create" element={<IncidentCreatePage />} />
          <Route path="/incidents/:id" element={<IncidentDetailPage />} />

          {/* Admin Routes */}
          <Route
            path="/admin/users"
            element={
              <ProtectedRoute allowedRoles={['admin']}>
                <UserManagement />
              </ProtectedRoute>
            }
          />
          <Route
            path="/admin/departments"
            element={
              <ProtectedRoute allowedRoles={['admin']}>
                <DepartmentManagement />
              </ProtectedRoute>
            }
          />
          <Route
            path="/admin/settings"
            element={
              <ProtectedRoute allowedRoles={['admin']}>
                <SystemSettings />
              </ProtectedRoute>
            }
          />
          <Route
            path="/admin/audit-logs"
            element={
              <ProtectedRoute allowedRoles={['admin']}>
                <AuditLogs />
              </ProtectedRoute>
            }
          />

          {/* Other Routes */}
          <Route path="/notifications" element={<NotificationCenter />} />
          <Route path="/reports" element={<ReportsPage />} />
          <Route path="/profile" element={<ProfilePage />} />
        </Route>

        {/* Root redirect */}
        <Route path="/" element={<Navigate to="/dashboard" replace />} />

        {/* 404 */}
        <Route path="*" element={<NotFoundPage />} />
        </Routes>
      </Suspense>
      </AuthProvider>
    </ErrorBoundary>
  );
}

export default App;
