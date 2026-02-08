// API client for the Todo application with JWT interceptors

interface ApiConfig {
  baseUrl: string;
  timeout?: number;
}

class ApiClient {
  private baseUrl: string;
  private timeout: number;
  private defaultHeaders: HeadersInit;

  constructor(config: ApiConfig) {
    this.baseUrl = config.baseUrl;
    this.timeout = config.timeout || 10000; // 10 seconds default
    this.defaultHeaders = {
      'Content-Type': 'application/json',
    };
  }

  // Get JWT token from localStorage
  private getAuthToken(): string | null {
    if (typeof window !== 'undefined') {
      return localStorage.getItem('auth_token');
    }
    return null;
  }

  // Set JWT token in localStorage
  public setAuthToken(token: string): void {
    if (typeof window !== 'undefined') {
      localStorage.setItem('auth_token', token);
    }
  }

  // Remove JWT token from localStorage
  public removeAuthToken(): void {
    if (typeof window !== 'undefined') {
      localStorage.removeItem('auth_token');
    }
  }

  // Add authorization header with JWT token
  private getAuthHeaders(): HeadersInit {
    const token = this.getAuthToken();
    const headers = { ...this.defaultHeaders };

    if (token) {
      headers['Authorization'] = `Bearer ${token}`;
    }

    return headers;
  }

  // Make an HTTP request
  private async request<T>(
    endpoint: string,
    options: RequestInit = {}
  ): Promise<T> {
    const url = `${this.baseUrl}${endpoint}`;
    const config: RequestInit = {
      headers: { ...this.getAuthHeaders(), ...options.headers },
      ...options,
    };

    // Add timeout using AbortController
    const controller = new AbortController();
    const timeoutId = setTimeout(() => controller.abort(), this.timeout);
    config.signal = controller.signal;

    try {
      const response = await fetch(url, config);
      clearTimeout(timeoutId);

      // Handle different response status codes
      if (!response.ok) {
        if (response.status === 401) {
          // Unauthorized - remove token and redirect to login
          this.removeAuthToken();
          // Optionally redirect to login page
          // window.location.href = '/login';
        }

        // Try to parse error response
        let errorMessage = `HTTP error! status: ${response.status}`;
        try {
          const errorData = await response.json();
          errorMessage = errorData.message || errorData.detail || errorMessage;
        } catch (e) {
          // If error response is not JSON, use status text
          errorMessage = response.statusText || errorMessage;
        }

        throw new Error(errorMessage);
      }

      // For successful responses, return JSON or text based on content type
      const contentType = response.headers.get('content-type');
      if (contentType && contentType.includes('application/json')) {
        return await response.json();
      } else {
        return await response.text() as unknown as T;
      }
    } catch (error) {
      clearTimeout(timeoutId);

      if (error instanceof Error) {
        if (error.name === 'AbortError') {
          throw new Error('Request timeout');
        }
        throw error;
      }

      throw new Error('An unknown error occurred');
    }
  }

  // Authentication methods
  async login(email: string, password: string): Promise<{ access_token: string; token_type: string }> {
    const response = await this.request<{ access_token: string; token_type: string }>(
      '/auth/signin',
      {
        method: 'POST',
        body: JSON.stringify({ email, password }),
      }
    );

    if (response.access_token) {
      this.setAuthToken(response.access_token);
    }

    return response;
  }

  async signup(email: string, password: string): Promise<{ id: string; email: string }> {
    return this.request<{ id: string; email: string }>(
      '/auth/signup',
      {
        method: 'POST',
        body: JSON.stringify({ email, password }),
      }
    );
  }

  // Task methods
  async getTasks(userId: string): Promise<any[]> {
    return this.request<any[]>(`/api/${userId}/tasks`);
  }

  async getTasksWithFilters(userId: string, filters: any): Promise<any[]> {
    // Build query string from filters
    const queryParams = new URLSearchParams();
    Object.keys(filters).forEach(key => {
      if (filters[key] !== undefined && filters[key] !== null && filters[key] !== '') {
        queryParams.append(key, filters[key]);
      }
    });

    const queryString = queryParams.toString();
    const url = queryString ? `/api/${userId}/tasks?${queryString}` : `/api/${userId}/tasks`;

    return this.request<any[]>(url);
  }

  async createTask(userId: string, taskData: any): Promise<any> {
    return this.request<any>(
      `/api/${userId}/tasks`,
      {
        method: 'POST',
        body: JSON.stringify(taskData),
      }
    );
  }

  async getTask(userId: string, taskId: string): Promise<any> {
    return this.request<any>(`/api/${userId}/tasks/${taskId}`);
  }

  async updateTask(userId: string, taskId: string, taskData: any): Promise<any> {
    return this.request<any>(
      `/api/${userId}/tasks/${taskId}`,
      {
        method: 'PUT',
        body: JSON.stringify(taskData),
      }
    );
  }

  async deleteTask(userId: string, taskId: string): Promise<void> {
    await this.request<void>(
      `/api/${userId}/tasks/${taskId}`,
      {
        method: 'DELETE',
      }
    );
  }

  async toggleTaskCompletion(userId: string, taskId: string, completed: boolean): Promise<any> {
    return this.request<any>(
      `/api/${userId}/tasks/${taskId}/complete`,
      {
        method: 'PATCH',
        body: JSON.stringify({ completed }),
      }
    );
  }

  // Method to check if user is authenticated
  isAuthenticated(): boolean {
    return !!this.getAuthToken();
  }
}

// Create a singleton instance of the API client
const apiClient = new ApiClient({
  baseUrl: process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000',
});

export default apiClient;
export { ApiClient };