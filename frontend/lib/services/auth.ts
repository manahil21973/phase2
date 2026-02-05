// Better Auth is typically used with React hooks and context
// For this service approach, we'll need to make direct API calls
// until we refactor to use React hooks properly

export interface User {
  id: string;
  email: string;
  name?: string;
  createdAt: string;
  updatedAt: string;
  isActive?: boolean;
}

export interface Session {
  user: User;
  expires: string;
  accessToken: string;
}

export interface RegisterData {
  email: string;
  password: string;
  name?: string;
}

export interface LoginData {
  email: string;
  password: string;
}

export interface ApiResponse<T> {
  success: boolean;
  data?: T;
  error?: {
    message: string;
    code: string;
  };
}

// Register a new user using Backend API
export const register = async (userData: RegisterData): Promise<ApiResponse<{ user: User; session: Session }>> => {
  try {
    const response = await fetch(`${process.env.NEXT_PUBLIC_API_BASE_URL || 'http://localhost:8000'}${process.env.NEXT_PUBLIC_API_V1_PREFIX || '/api/v1'}/auth/register`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify({
        email: userData.email,
        password: userData.password,
        name: userData.name,
      }),
    });

    const data = await response.json();

    if (!response.ok) {
      return {
        success: false,
        error: {
          message: data.detail || 'Registration failed',
          code: 'REGISTER_ERROR',
        },
      };
    }

    if (data.user && data.access_token) {
      // Store tokens consistently with session context expectations
      localStorage.setItem('auth_token', data.access_token);  // Main token for session context
      localStorage.setItem('access_token', data.access_token);  // Also store as access_token for backward compatibility
      if (data.refresh_token) {
        localStorage.setItem('refresh_token', data.refresh_token);
      }
      if (data.user) {
        localStorage.setItem('current_user', JSON.stringify(data.user));
      }

      // Also set cookies for Next.js middleware
      document.cookie = `auth_token=${data.access_token}; path=/; max-age=1800; SameSite=Strict`; // 30 minutes
      if (data.refresh_token) {
        document.cookie = `refresh_token=${data.refresh_token}; path=/; max-age=2592000; SameSite=Strict`; // 30 days
      }

      return {
        success: true,
        data: {
          user: {
            id: data.user.id,
            email: data.user.email,
            name: data.user.name,
            createdAt: data.user.createdAt || new Date().toISOString(),
            updatedAt: data.user.updatedAt || new Date().toISOString(),
          },
          session: {
            user: {
              id: data.user.id,
              email: data.user.email,
              name: data.user.name,
              createdAt: data.user.createdAt || new Date().toISOString(),
              updatedAt: data.user.updatedAt || new Date().toISOString(),
            },
            expires: new Date(Date.now() + 30 * 60 * 1000).toISOString(), // 30 minutes from now
            accessToken: data.access_token,
          }
        }
      };
    }

    return {
      success: false,
      error: {
        message: 'Registration failed - no session returned',
        code: 'REGISTER_ERROR',
      },
    };
  } catch (error: any) {
    return {
      success: false,
      error: {
        message: error.message || 'Registration failed',
        code: 'REGISTER_ERROR',
      },
    };
  }
};

// Login user using Backend API
export const login = async (credentials: LoginData): Promise<ApiResponse<{ user: User; session: Session }>> => {
  try {
    const response = await fetch(`${process.env.NEXT_PUBLIC_API_BASE_URL || 'http://localhost:8000'}${process.env.NEXT_PUBLIC_API_V1_PREFIX || '/api/v1'}/auth/login`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify({
        email: credentials.email,
        password: credentials.password,
      }),
    });

    const data = await response.json();

    if (!response.ok) {
      return {
        success: false,
        error: {
          message: data.detail || 'Login failed',
          code: 'LOGIN_ERROR',
        },
      };
    }

    if (data.user && data.access_token) {
      // Store tokens consistently with session context expectations
      localStorage.setItem('auth_token', data.access_token);  // Main token for session context
      localStorage.setItem('access_token', data.access_token);  // Also store as access_token for backward compatibility
      if (data.refresh_token) {
        localStorage.setItem('refresh_token', data.refresh_token);
      }
      if (data.user) {
        localStorage.setItem('current_user', JSON.stringify(data.user));
      }

      // Also set cookies for Next.js middleware
      document.cookie = `auth_token=${data.access_token}; path=/; max-age=1800; SameSite=Strict`; // 30 minutes
      if (data.refresh_token) {
        document.cookie = `refresh_token=${data.refresh_token}; path=/; max-age=2592000; SameSite=Strict`; // 30 days
      }

      return {
        success: true,
        data: {
          user: {
            id: data.user.id,
            email: data.user.email,
            name: data.user.name,
            createdAt: data.user.createdAt || new Date().toISOString(),
            updatedAt: data.user.updatedAt || new Date().toISOString(),
          },
          session: {
            user: {
              id: data.user.id,
              email: data.user.email,
              name: data.user.name,
              createdAt: data.user.createdAt || new Date().toISOString(),
              updatedAt: data.user.updatedAt || new Date().toISOString(),
            },
            expires: new Date(Date.now() + 30 * 60 * 1000).toISOString(), // 30 minutes from now
            accessToken: data.access_token,
          }
        }
      };
    }

    return {
      success: false,
      error: {
        message: 'Login failed - no session returned',
        code: 'LOGIN_ERROR',
      },
    };
  } catch (error: any) {
    return {
      success: false,
      error: {
        message: error.message || 'Login failed',
        code: 'LOGIN_ERROR',
      },
    };
  }
};

// Get current session using Backend API
export const getSession = async (): Promise<ApiResponse<{ user: User; session: { expires: string } }>> => {
  try {
    // Look for auth_token first (as expected by session context), fallback to access_token
    const token = localStorage.getItem('auth_token') || localStorage.getItem('access_token');
    console.log('Getting session, token found:', !!token);

    if (!token) {
      return {
        success: false,
        error: {
          message: 'No active session',
          code: 'NO_ACTIVE_SESSION',
        },
      };
    }

    const apiUrl = `${process.env.NEXT_PUBLIC_API_BASE_URL || 'http://localhost:8000'}${process.env.NEXT_PUBLIC_API_V1_PREFIX || '/api/v1'}/auth/me`;
    console.log('Fetching session from:', apiUrl);

    const response = await fetch(apiUrl, {
      method: 'GET',
      headers: {
        'Authorization': `Bearer ${token}`,
        'Content-Type': 'application/json',
      },
    });

    console.log('Session response status:', response.status);

    const data = await response.json();
    console.log('Session response data:', data);

    if (!response.ok) {
      // If the token is invalid/expired, remove it from storage
      if (response.status === 401) {
        localStorage.removeItem('access_token');
        localStorage.removeItem('refresh_token');
        localStorage.removeItem('current_user');
        console.log('Removed expired/invalid tokens from storage');
      }

      return {
        success: false,
        error: {
          message: data.detail || 'Failed to get session',
          code: 'SESSION_ERROR',
        },
      };
    }

    console.log('Session retrieved successfully:', data.user);

    return {
      success: true,
      data: {
        user: {
          id: data.user.id,
          email: data.user.email,
          name: data.user.name,
          createdAt: data.user.createdAt,
          updatedAt: data.user.updatedAt,
        },
        session: {
          expires: new Date(Date.now() + 30 * 60 * 1000).toISOString() // 30 minutes from now
        }
      }
    };
  } catch (error: any) {
    console.error('Error getting session:', error);
    return {
      success: false,
      error: {
        message: error.message || 'Failed to get session',
        code: 'SESSION_ERROR',
      },
    };
  }
};

// Logout user using Backend API
export const logout = async (): Promise<ApiResponse<{}>> => {
  try {
    const response = await fetch(`${process.env.NEXT_PUBLIC_API_BASE_URL || 'http://localhost:8000'}${process.env.NEXT_PUBLIC_API_V1_PREFIX || '/api/v1'}/auth/logout`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
    });

    if (!response.ok) {
      // Even if the logout API call fails, we'll consider it successful
      // and clear local data
      console.warn('Logout API call failed, but clearing local data anyway');
    }

    // Clear all stored tokens
    localStorage.removeItem('auth_token');
    localStorage.removeItem('access_token');  // Remove both token names for consistency
    localStorage.removeItem('refresh_token');
    localStorage.removeItem('current_user');

    // Also clear cookies
    document.cookie = 'auth_token=; path=/; expires=Thu, 01 Jan 1970 00:00:01 GMT;';
    document.cookie = 'refresh_token=; path=/; expires=Thu, 01 Jan 1970 00:00:01 GMT;';

    return {
      success: true,
    };
  } catch (error: any) {
    // Still clear all tokens even if there's an error
    localStorage.removeItem('auth_token');
    localStorage.removeItem('access_token');  // Remove both token names for consistency
    localStorage.removeItem('refresh_token');
    localStorage.removeItem('current_user');

    // Also clear cookies
    document.cookie = 'auth_token=; path=/; expires=Thu, 01 Jan 1970 00:00:01 GMT;';
    document.cookie = 'refresh_token=; path=/; expires=Thu, 01 Jan 1970 00:00:01 GMT;';

    return {
      success: false,
      error: {
        message: error.message || 'Logout failed',
        code: 'LOGOUT_ERROR',
      },
    };
  }
};