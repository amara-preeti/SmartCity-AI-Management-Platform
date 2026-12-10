import { Link } from 'react-router-dom';
import { useQuery } from '@tanstack/react-query';
import { useAuth } from '../../hooks/useAuth';
import { notificationService } from '../../services/notificationService';

export default function Header() {
  const { user } = useAuth();
  const { data: unreadData } = useQuery({
    queryKey: ['notifications-unread-count'],
    queryFn: notificationService.getUnreadCount,
    enabled: Boolean(user),
    refetchInterval: 30000,
  });
  const unreadCount = unreadData?.unread_count || 0;

  return (
    <header className="bg-white border-b border-slate-200 px-6 py-4 flex items-center justify-between flex-shrink-0">
      <div>
        <p className="text-lg font-semibold text-slate-800 capitalize">
          {user?.role === 'admin' ? 'Administration' : user?.role === 'officer' ? 'Officer Console' : user?.role === 'emergency' ? 'Emergency Response' : 'Citizen Portal'}
        </p>
      </div>
      <div className="flex items-center gap-4">
        <Link to="/notifications" aria-label="Notifications" className="relative p-2 text-slate-400 hover:text-slate-600 rounded-lg hover:bg-slate-100 transition-colors">
          <svg className="w-5 h-5" fill="none" viewBox="0 0 24 24" stroke="currentColor">
            <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M15 17h5l-1.405-1.405A2.032 2.032 0 0118 14.158V11a6.002 6.002 0 00-4-5.659V5a2 2 0 10-4 0v.341C7.67 6.165 6 8.388 6 11v3.159c0 .538-.214 1.055-.595 1.436L4 17h5m6 0v1a3 3 0 11-6 0v-1m6 0H9" />
          </svg>
          {unreadCount > 0 && (
            <span className="absolute -top-0.5 -right-0.5 inline-flex items-center justify-center px-1.5 py-0.5 text-[10px] font-bold leading-none text-white bg-red-600 rounded-full">
              {unreadCount > 99 ? '99+' : unreadCount}
            </span>
          )}
        </Link>
        <Link to="/profile" className="flex items-center gap-2 text-sm text-slate-600 hover:text-slate-900">
          <div className="w-8 h-8 rounded-full bg-blue-500 flex items-center justify-center text-white text-xs font-bold">
            {user?.full_name?.charAt(0).toUpperCase() || '?'}
          </div>
          <span className="hidden sm:block font-medium">{user?.full_name}</span>
        </Link>
      </div>
    </header>
  );
}
