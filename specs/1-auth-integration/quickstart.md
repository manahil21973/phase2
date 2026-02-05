# Quickstart Guide: Authentication and Integration for Todo Full-Stack Web Application

## Overview
This guide provides a quick introduction to implementing the authentication and integration features for the Todo application using Better Auth and JWT-based communication.

## Prerequisites
- Node.js 18+ installed
- Python 3.11+ installed
- Better Auth configured and running
- PostgreSQL database setup

## Architecture Overview

### Authentication Flow
```
1. User visits login page
2. User enters credentials
3. Frontend sends login request to Better Auth
4. Better Auth validates credentials
5. Better Auth issues JWT token
6. Frontend stores token securely
7. Frontend includes token in API requests
8. Backend validates token and processes request
```

## Implementation Steps

### 1. Backend Setup (FastAPI)

#### Configure JWT Validation
```python
# Add JWT validation middleware
from fastapi import Request, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from jose import JWTError, jwt
import os

# Initialize security
security = HTTPBearer()

# JWT validation function
def validate_token(token: str) -> dict:
    try:
        payload = jwt.decode(
            token,
            os.getenv("JWT_SECRET_KEY"),
            algorithms=["HS256"]
        )
        return payload
    except JWTError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Could not validate credentials"
        )

# Dependency to get current user
async def get_current_user(request: Request) -> dict:
    credentials: HTTPAuthorizationCredentials = await security(request)
    return validate_token(credentials.credentials)
```

#### Protect API Endpoints
```python
from fastapi import Depends

@app.get("/api/protected-endpoint")
async def protected_endpoint(user: dict = Depends(get_current_user)):
    return {"message": "This is a protected endpoint", "user": user}
```

### 2. Frontend Setup (Next.js)

#### Create Session Context
```typescript
// components/providers/session-context.tsx
import { createContext, useContext, ReactNode } from 'react';

interface User {
  id: string;
  email: string;
  name?: string;
}

interface SessionContextType {
  user: User | null;
  isLoading: boolean;
  isAuthenticated: boolean;
  signIn: (userData: User, token: string) => void;
  signOut: () => void;
}

const SessionContext = createContext<SessionContextType | undefined>(undefined);

export const SessionProvider = ({ children }: { children: ReactNode }) => {
  // Implementation here
};

export const useSession = () => {
  const context = useContext(SessionContext);
  if (!context) {
    throw new Error('useSession must be used within a SessionProvider');
  }
  return context;
};
```

#### Implement Authentication API Client
```typescript
// lib/api-client.ts
class ApiClient {
  private token: string | null = null;

  setToken(token: string) {
    this.token = token;
  }

  async request(url: string, options: RequestInit = {}) {
    const headers = {
      'Content-Type': 'application/json',
      ...(this.token && { 'Authorization': `Bearer ${this.token}` }),
      ...options.headers,
    };

    const response = await fetch(url, {
      ...options,
      headers,
    });

    if (response.status === 401) {
      // Handle unauthorized access
      // e.g., redirect to login
    }

    return response;
  }
}

export const apiClient = new ApiClient();
```

### 3. Next.js Middleware for Route Protection
```typescript
// middleware.ts
import { NextRequest, NextResponse } from 'next/server';
import { jwtVerify } from 'jose';

export async function middleware(request: NextRequest) {
  // Check if the route is protected
  if (request.nextUrl.pathname.startsWith('/dashboard')) {
    const token = request.cookies.get('auth_token')?.value;

    if (!token) {
      return NextResponse.redirect(new URL('/login', request.url));
    }

    try {
      await jwtVerify(
        token,
        new TextEncoder().encode(process.env.JWT_SECRET)
      );
    } catch {
      return NextResponse.redirect(new URL('/login', request.url));
    }
  }

  return NextResponse.next();
}

export const config = {
  matcher: ['/dashboard/:path*', '/api/:path*'],
};
```

## Key Integration Points

### 1. Token Storage Strategy
- Store JWT in memory for maximum security
- Implement token refresh with background process
- Handle page refresh by attempting silent refresh

### 2. Session Management
- Centralized session state with React Context
- Automatic token attachment to API requests
- Graceful handling of token expiration

### 3. Error Handling
- Intercept 401 responses and redirect to login
- Display user-friendly error messages
- Preserve intended destination on authentication redirects

## Testing the Integration

### 1. Registration Flow
```bash
curl -X POST http://localhost:8000/api/auth/register \
  -H "Content-Type: application/json" \
  -d '{"email": "test@example.com", "password": "password123", "name": "Test User"}'
```

### 2. Login Flow
```bash
curl -X POST http://localhost:8000/api/auth/login \
  -H "Content-Type: application/json" \
  -d '{"email": "test@example.com", "password": "password123"}'
```

### 3. Protected Resource Access
```bash
curl -X GET http://localhost:8000/api/auth/me \
  -H "Authorization: Bearer YOUR_JWT_TOKEN_HERE"
```

## Common Issues and Solutions

### Token Expiration
- Implement automatic token refresh before expiration
- Fall back to login screen after extended inactivity
- Store refresh tokens securely if using them

### Cross-Origin Requests
- Configure CORS properly in FastAPI
- Include credentials in frontend requests if needed
- Verify that authentication headers are sent correctly

### Session Persistence
- Consider using httpOnly cookies for additional security
- Implement proper logout functionality
- Clear all session data on logout

## Security Best Practices

1. Use HTTPS for all authentication requests
2. Validate JWT tokens on every protected request
3. Set appropriate expiration times for tokens
4. Never log JWT tokens or sensitive credentials
5. Implement rate limiting for authentication endpoints
6. Use strong, randomly generated JWT secrets

## Next Steps

1. Complete the full authentication flow implementation
2. Add comprehensive error handling
3. Implement user profile management
4. Add password reset functionality
5. Set up proper logging and monitoring