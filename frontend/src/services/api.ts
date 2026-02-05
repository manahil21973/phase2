// API client with interceptors
import axios, { AxiosInstance, AxiosRequestConfig, AxiosResponse } from 'axios';
import { API_BASE_URL, API_V1_PREFIX } from '../utils/constants';
import { TokenService } from './token';
import { RefreshTokenRequest } from '../types/auth';

class ApiClient {
  private client: AxiosInstance;
  private refreshTokenPromise: Promise<AxiosResponse> | null = null;

  constructor() {
    this.client = axios.create({
      baseURL: API_BASE_URL,  // Base URL is already configured with the proper path
      timeout: 10000,
      headers: {
        'Content-Type': 'application/json',
      },
    });

    // Request interceptor to add auth token
    this.client.interceptors.request.use(
      (config) => {
        const accessToken = TokenService.getAccessToken();
        if (accessToken) {
          config.headers!.Authorization = `Bearer ${accessToken}`;
        }
        return config;
      },
      (error) => {
        return Promise.reject(error);
      }
    );

    // Response interceptor to handle 401 and token refresh
    this.client.interceptors.response.use(
      (response: AxiosResponse) => {
        return response;
      },
      async (error) => {
        const originalRequest = error.config;

        if (error.response?.status === 401 && !originalRequest._retry) {
          originalRequest._retry = true;

          try {
            // Prevent multiple simultaneous refresh requests
            if (!this.refreshTokenPromise) {
              this.refreshTokenPromise = this.refreshAccessToken();
            }

            const response = await this.refreshTokenPromise;
            const { access_token } = response.data;

            // Update the token in storage
            TokenService.setAccessToken(access_token);

            // Update the authorization header
            originalRequest.headers.Authorization = `Bearer ${access_token}`;

            // Clear the refresh promise
            this.refreshTokenPromise = null;

            // Retry the original request
            return this.client(originalRequest);
          } catch (refreshError) {
            // If refresh fails, clear tokens and redirect to login
            TokenService.clearTokens();
            window.location.href = '/login';
            return Promise.reject(refreshError);
          }
        }

        return Promise.reject(error);
      }
    );
  }

  private async refreshAccessToken(): Promise<AxiosResponse> {
    const refreshToken = TokenService.getRefreshToken();

    if (!refreshToken) {
      throw new Error('No refresh token available');
    }

    const refreshRequest: RefreshTokenRequest = { refresh_token: refreshToken };

    return this.client.post(`${API_V1_PREFIX}/auth/refresh`, refreshRequest);
  }

  // Generic request methods
  get<T>(url: string, config?: AxiosRequestConfig): Promise<AxiosResponse<T>> {
    return this.client.get<T>(url, config);
  }

  post<T>(url: string, data?: any, config?: AxiosRequestConfig): Promise<AxiosResponse<T>> {
    return this.client.post<T>(url, data, config);
  }

  put<T>(url: string, data?: any, config?: AxiosRequestConfig): Promise<AxiosResponse<T>> {
    return this.client.put<T>(url, data, config);
  }

  delete<T>(url: string, config?: AxiosRequestConfig): Promise<AxiosResponse<T>> {
    return this.client.delete<T>(url, config);
  }

  patch<T>(url: string, data?: any, config?: AxiosRequestConfig): Promise<AxiosResponse<T>> {
    return this.client.patch<T>(url, data, config);
  }
}

export const apiClient = new ApiClient();