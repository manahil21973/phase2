'use client';

import React, { createContext, useContext, useState, useEffect, ReactNode } from 'react';

// Define User interface based on the authentication spec
export interface User {
  id: string;
  email: string;
  name?: string;
  createdAt: string;
  updatedAt: string;
  isActive?: boolean;
}

interface SessionContextType {
  user: User | null;
  isLoading: boolean;
  isAuthenticated: boolean;
  signIn: (userData: User, token: string) => void;
  signOut: () => Promise<void>;
  refreshSession: () => Promise<void>;
}

const SessionContext = createContext<SessionContextType | undefined>(undefined);

interface SessionProviderProps {
  children: ReactNode;
}

export const SessionProvider: React.FC<SessionProviderProps> = ({ children }) => {
  const [user, setUser] = useState<User | null>(null);
  const [isLoading, setIsLoading] = useState<boolean>(true);

  useEffect(() => {
    let isCancelled = false; // Flag to prevent state updates after unmount

    const initializeSession = async () => {
      if (isCancelled) return; // Early return if component is unmounted
      
      try {
        // Check if there's a stored token and user data in localStorage
        let storedToken = localStorage.getItem('auth_token');
        let storedUserStr = localStorage.getItem('current_user');

        // If not in localStorage, try to get from cookies
        if (!storedToken && !isCancelled) {
          const cookies = document.cookie.split(';');
          for (let cookie of cookies) {
            const [name, value] = cookie.trim().split('=');
            if (name === 'auth_token') {
              storedToken = value;
              // If found in cookies but not localStorage, sync it
              if (!isCancelled) {
                localStorage.setItem('auth_token', value);
              }
              break;
            }
          }
        }

        if (!storedUserStr && storedToken && !isCancelled) {
          // If we have a token but no user data, try to get user data from the API
          try {
            const response = await fetch(`${process.env.NEXT_PUBLIC_API_BASE_URL || 'http://localhost:8000'}${process.env.NEXT_PUBLIC_API_V1_PREFIX || '/api/v1'}/auth/me`, {
              method: 'GET',
              headers: {
                'Content-Type': 'application/json',
                'Authorization': `Bearer ${storedToken}`
              },
            });

            if (response.ok && !isCancelled) {
              const data = await response.json();
              storedUserStr = JSON.stringify(data.user);
              localStorage.setItem('current_user', storedUserStr);
            }
          } catch (error) {
            console.error('Error fetching user data:', error);
          }
        }

        if (storedToken && storedUserStr && !isCancelled) {
          try {
            // In a real implementation, we would validate the JWT token here
            // For now, we'll just restore the user from localStorage if available
            const storedUser: User = JSON.parse(storedUserStr);

            // Check if token is still valid by decoding and checking expiration
            const isValid = await validateToken(storedToken);
            if (isValid && !isCancelled) {
              setUser(storedUser);
              
              // Ensure token is also in cookies for middleware
              document.cookie = `auth_token=${storedToken}; path=/; max-age=1800; SameSite=Strict`;
            } else if (!isCancelled) {
              // Token is expired, clear it
              localStorage.removeItem('auth_token');
              localStorage.removeItem('current_user');
              document.cookie = 'auth_token=; path=/; expires=Thu, 01 Jan 1970 00:01:01 GMT;';
            }
          } catch (error) {
            console.error('Error restoring session:', error);
            if (!isCancelled) {
              localStorage.removeItem('auth_token');
              localStorage.removeItem('current_user');
              document.cookie = 'auth_token=; path=/; expires=Thu, 01 Jan 1970 00:01:01 GMT;';
            }
          }
        }
      } finally {
        if (!isCancelled) {
          setIsLoading(false);
        }
      }
    };

    // Use setTimeout to avoid blocking the render
    const timer = setTimeout(() => {
      if (!isCancelled) {
        initializeSession();
      }
    }, 0);

    // Cleanup function
    return () => {
      isCancelled = true;
      clearTimeout(timer);
    };
  }, []); // Empty dependency array to run only once

  // Helper function to validate JWT token
  const validateToken = async (token: string): Promise<boolean> => {
    try {
      // Decode the token to check expiration
      const tokenParts = token.split('.');
      if (tokenParts.length !== 3) {
        return false;
      }

      const payload = JSON.parse(atob(tokenParts[1]));
      const currentTime = Math.floor(Date.now() / 1000);

      // Check if token is expired
      return payload.exp > currentTime;
    } catch (error) {
      console.error('Error validating token:', error);
      return false;
    }
  };

  const signIn = (userData: User, token: string) => {
    // Store both user data and JWT token in localStorage for persistence
    localStorage.setItem('current_user', JSON.stringify(userData));
    localStorage.setItem('auth_token', token);

    // Also store in cookies for Next.js middleware
    document.cookie = `auth_token=${token}; path=/; max-age=1800; SameSite=Strict`; // 30 minutes

    // Update the React state to trigger re-renders
    setUser(userData);
  };

  const signOut = async () => {
    setUser(null);
    localStorage.removeItem('auth_token');
    localStorage.removeItem('current_user');
    // Additional cleanup could include clearing any other stored data
    localStorage.removeItem('refresh_token');
    
    // Also clear cookies
    document.cookie = 'auth_token=; path=/; expires=Thu, 01 Jan 1970 00:00:01 GMT;';
  };

  const refreshSession = async () => {
    let storedToken = localStorage.getItem('auth_token');
    let storedUserStr = localStorage.getItem('current_user');

    // If not in localStorage, try to get from cookies
    if (!storedToken) {
      const cookies = document.cookie.split(';');
      for (let cookie of cookies) {
        const [name, value] = cookie.trim().split('=');
        if (name === 'auth_token') {
          storedToken = value;
          // If found in cookies but not localStorage, sync it
          localStorage.setItem('auth_token', value);
          break;
        }
      }
    }

    if (storedToken && storedUserStr) {
      try {
        const isValid = await validateToken(storedToken);
        if (isValid) {
          const storedUser: User = JSON.parse(storedUserStr);
          setUser(storedUser);
          
          // Ensure token is also in cookies for middleware
          document.cookie = `auth_token=${storedToken}; path=/; max-age=1800; SameSite=Strict`;
        } else {
          // Token is expired, clear session
          setUser(null);
          localStorage.removeItem('auth_token');
          localStorage.removeItem('current_user');
          localStorage.removeItem('refresh_token');
          document.cookie = 'auth_token=; path=/; expires=Thu, 01 Jan 1970 00:00:01 GMT;';
        }
      } catch (error) {
        console.error('Error refreshing session:', error);
        setUser(null);
      }
    } else {
      setUser(null);
    }
  };

  const value: SessionContextType = {
    user,
    isLoading,
    isAuthenticated: !!user,
    signIn,
    signOut,
    refreshSession,
  };

  return (
    <SessionContext.Provider value={value}>
      {children}
    </SessionContext.Provider>
  );
};

export const useSession = () => {
  const context = useContext(SessionContext);
  if (!context) {
    throw new Error('useSession must be used within a SessionProvider');
  }
  return context;
};