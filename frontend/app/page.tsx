'use client';

import Link from 'next/link';

export default function Home() {
  return (
    <div className="min-h-screen flex flex-col items-center justify-center bg-gray-50 p-4">
      <div className="max-w-md w-full bg-white rounded-lg shadow-md p-8 text-center">
        <h1 className="text-3xl font-bold text-gray-900 mb-4">Welcome to Todo App</h1>
        <p className="text-gray-600 mb-6">
          Manage your tasks efficiently with our simple and intuitive interface.
        </p>
        <div className="space-y-4">
          <Link
            href="/login"
            className="block w-full py-2 px-4 bg-blue-600 hover:bg-blue-700 text-white font-medium rounded-md transition-colors"
          >
            Sign In
          </Link>
          <Link
            href="/register"
            className="block w-full py-2 px-4 bg-white border border-gray-300 hover:bg-gray-50 text-gray-700 font-medium rounded-md transition-colors"
          >
            Create Account
          </Link>
        </div>
      </div>
    </div>
  );
}