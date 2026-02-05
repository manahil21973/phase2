// Authentication service
import { LoginCredentials, RegisterData, TokenResponse, User } from '../types/auth';
import { apiClient } from './api';
import { TokenService } from './token';
import { AUTH_ENDPOINTS } from '../utils/constants';

export const AuthService = {
  async register(userData: RegisterData): Promise<any> {
    try {
      const response = await apiClient.post(AUTH_ENDPOINTS.REGISTER, {
        email: userData.email,
        password: userData.password,
        name: userData.email.split('@')[0] // Use part of email as name
      });

      const responseData = response.data as any;

      // Store tokens if returned
      if (responseData.access_token && responseData.refresh_token) {
        TokenService.setAccessToken(responseData.access_token);
        TokenService.setRefreshToken(responseData.refresh_token);
      }

      return responseData;
    } catch (error) {
      throw error;
    }
  },

  async login(credentials: LoginCredentials): Promise<TokenResponse> {
    try {
      const response = await apiClient.post(AUTH_ENDPOINTS.LOGIN, credentials);

      const responseData = response.data as TokenResponse;

      // Store tokens
      if (responseData.access_token && responseData.refresh_token) {
        TokenService.setAccessToken(responseData.access_token);
        TokenService.setRefreshToken(responseData.refresh_token);
      }

      return responseData;
    } catch (error) {
      throw error;
    }
  },

  async logout(): Promise<void> {
    try {
      await apiClient.post(AUTH_ENDPOINTS.LOGOUT);
    } catch (error) {
      // Even if the logout request fails, we should clear local tokens
      console.error('Logout error:', error);
    } finally {
      // Always clear local tokens
      TokenService.clearTokens();
    }
  },

  async getCurrentUser(): Promise<User> {
    try {
      const response = await apiClient.get<User>(AUTH_ENDPOINTS.ME);
      return response.data;
    } catch (error) {
      throw error;
    }
  },

  isAuthenticated(): boolean {
    return TokenService.hasValidTokens();
  },

  async refreshToken(): Promise<string> {
    try {
      const refreshToken = TokenService.getRefreshToken();

      if (!refreshToken) {
        throw new Error('No refresh token available');
      }

      const response = await apiClient.post(AUTH_ENDPOINTS.REFRESH, {
        refresh_token: refreshToken
      });

      const responseData = response.data as { access_token: string };
      const newAccessToken = responseData.access_token;

      // Update the access token in storage
      TokenService.setAccessToken(newAccessToken);

      return newAccessToken;
    } catch (error) {
      // If refresh fails, clear tokens
      TokenService.clearTokens();
      throw error;
    }
  }
};
