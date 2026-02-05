import { NextRequest, NextResponse } from 'next/server';

export function middleware(request: NextRequest) {
  // Define protected routes that require authentication
  const protectedPaths = [
    '/dashboard',
    '/dashboard/',
    '/dashboard/*', // Protect all subroutes under dashboard
    // Add more protected paths as needed
  ];

  // Check if the current path is protected
  const isProtectedPath = protectedPaths.some(path =>
    request.nextUrl.pathname === path || request.nextUrl.pathname.startsWith(path + '/')
  );

  if (isProtectedPath) {
    // Get the token from cookies, Authorization header, or fallback to checking localStorage availability
    // Note: Next.js middleware runs server-side, so localStorage isn't accessible here
    // We rely on cookies or Authorization header sent by the browser
    const token = request.cookies.get('auth_token')?.value ||
                  request.cookies.get('access_token')?.value ||
                  request.headers.get('authorization')?.replace('Bearer ', '');

    if (!token) {
      // Redirect to login if no token is found
      const loginUrl = new URL('/login', request.url);
      loginUrl.searchParams.set('callbackUrl', request.nextUrl.pathname + request.nextUrl.search);
      return NextResponse.redirect(loginUrl);
    }

    // For basic validation, we'll just check if the token exists
    // A full JWT validation would require external libraries
    // For now, we'll assume if the token exists it's valid
    // In a production environment, you'd want to verify the JWT properly
  }

  // For non-protected routes, allow the request to proceed
  return NextResponse.next();
}

// Configure which paths the middleware should run on
export const config = {
  matcher: [
    /*
     * Match all request paths except for the ones starting with:
     * - api (API routes)
     * - _next/static (static files)
     * - _next/image (image optimization files)
     * - favicon.ico (favicon file)
     */
    '/((?!api|_next/static|_next/image|favicon.ico).*)',
    // Specifically protect dashboard routes
    '/dashboard/:path*'
  ],
};