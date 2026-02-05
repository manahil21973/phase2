'use client';

import React from 'react';
import { useSession } from '@/components/providers/session-context';
import ProtectedRoute from '@/components/auth/ProtectedRoute';
import Header from '@/components/layout/Header';
import Sidebar from '@/components/layout/Sidebar';
import Footer from '@/components/layout/Footer';
import ErrorBoundary from '@/components/ui/ErrorBoundary';

const DashboardLayoutContent: React.FC<{ children: React.ReactNode }> = ({ children }) => {
  const { user, signOut } = useSession();

  return (
    <div className="min-h-screen bg-gray-50">
      <Header user={user} onLogout={signOut} />
      <div className="flex">
        <Sidebar />
        <main className="flex-1 pb-16 pt-6 px-4 sm:px-6 md:px-8">
          <div className="max-w-7xl mx-auto">
            <ErrorBoundary>
              {children}
            </ErrorBoundary>
          </div>
        </main>
      </div>
      <Footer />
    </div>
  );
};

const DashboardLayout: React.FC<{ children: React.ReactNode }> = ({ children }) => {
  return (
    <ProtectedRoute>
      <DashboardLayoutContent>{children}</DashboardLayoutContent>
    </ProtectedRoute>
  );
};

export default DashboardLayout;