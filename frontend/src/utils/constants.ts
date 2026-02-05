// API Constants
export const API_BASE_URL = process.env.NEXT_PUBLIC_API_BASE_URL || 'http://localhost:8000';
export const API_V1_PREFIX = process.env.NEXT_PUBLIC_API_V1_PREFIX || '/api/v1';
export const AUTH_ENDPOINTS = {
  REGISTER: `${API_V1_PREFIX}/auth/register`,
  LOGIN: `${API_V1_PREFIX}/auth/login`,
  LOGOUT: `${API_V1_PREFIX}/auth/logout`,
  ME: `${API_V1_PREFIX}/auth/me`,
  REFRESH: `${API_V1_PREFIX}/auth/refresh`
};
export const PROTECTED_ENDPOINTS = {
  TODOS: `${API_V1_PREFIX}/tasks`
};
