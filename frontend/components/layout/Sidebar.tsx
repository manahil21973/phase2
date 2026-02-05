import React from 'react';
import Link from 'next/link';
import { usePathname, useSearchParams } from 'next/navigation';

const Sidebar: React.FC = () => {
  const pathname = usePathname();
  const searchParams = useSearchParams();

  // Get the filter parameter from the URL
  const filter = searchParams.get('filter');

  // Determine active states based on pathname and filter
  const isDashboard = pathname === '/dashboard';
  const isAllTasksActive = isDashboard && !filter;
  const isPendingActive = isDashboard && filter === 'pending';
  const isCompletedActive = isDashboard && filter === 'completed';
  const isCreate = pathname.includes('/dashboard/create');

  return (
    <aside className="w-64 bg-white border-r border-gray-200 h-full min-h-screen hidden md:block">
      <div className="p-4">
        <nav>
          <ul className="space-y-1">
            <li>
              <Link
                href="/dashboard"
                className={`block px-4 py-3 rounded-lg text-sm font-medium transition-colors duration-200 ${
                  isAllTasksActive
                    ? 'bg-blue-50 text-blue-700 border-l-4 border-blue-500'
                    : 'text-gray-700 hover:bg-gray-50 hover:text-gray-900'
                }`}
              >
                <div className="flex items-center">
                  <svg className="h-5 w-5 mr-3" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                    <path strokeLinecap="round" strokeLinejoin="round" strokeWidth="2" d="M9 5H7a2 2 0 00-2 2v12a2 2 0 002 2h10a2 2 0 002-2V7a2 2 0 00-2-2h-2M9 5a2 2 0 002 2h2a2 2 0 002-2M9 5a2 2 0 012-2h2a2 2 0 012 2" />
                  </svg>
                  All Tasks
                </div>
              </Link>
            </li>
            <li>
              <Link
                href="/dashboard?filter=pending"
                className={`block px-4 py-3 rounded-lg text-sm font-medium transition-colors duration-200 ${
                  isPendingActive
                    ? 'bg-blue-50 text-blue-700 border-l-4 border-blue-500'
                    : 'text-gray-700 hover:bg-gray-50 hover:text-gray-900'
                }`}
              >
                <div className="flex items-center">
                  <svg className="h-5 w-5 mr-3" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                    <path strokeLinecap="round" strokeLinejoin="round" strokeWidth="2" d="M12 8v4l3 3m6-3a9 9 0 11-18 0 9 9 0 0118 0z" />
                  </svg>
                  Pending
                </div>
              </Link>
            </li>
            <li>
              <Link
                href="/dashboard?filter=completed"
                className={`block px-4 py-3 rounded-lg text-sm font-medium transition-colors duration-200 ${
                  isCompletedActive
                    ? 'bg-blue-50 text-blue-700 border-l-4 border-blue-500'
                    : 'text-gray-700 hover:bg-gray-50 hover:text-gray-900'
                }`}
              >
                <div className="flex items-center">
                  <svg className="h-5 w-5 mr-3" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                    <path strokeLinecap="round" strokeLinejoin="round" strokeWidth="2" d="M9 12l2 2 4-4m6 2a9 9 0 11-18 0 9 9 0 0118 0z" />
                  </svg>
                  Completed
                </div>
              </Link>
            </li>
            <li className="mt-8 pt-6 border-t border-gray-200">
              <Link
                href="/dashboard/create"
                className={`block px-4 py-3 rounded-lg text-sm font-medium transition-colors duration-200 ${
                  isCreate
                    ? 'bg-blue-50 text-blue-700 border-l-4 border-blue-500'
                    : 'text-gray-700 hover:bg-gray-50 hover:text-gray-900'
                }`}
              >
                <div className="flex items-center">
                  <svg className="h-5 w-5 mr-3" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                    <path strokeLinecap="round" strokeLinejoin="round" strokeWidth="2" d="M12 6v6m0 0v6m0-6h6m-6 0H6" />
                  </svg>
                  + New Task
                </div>
              </Link>
            </li>
          </ul>
        </nav>
      </div>
    </aside>
  );
};

export default Sidebar;