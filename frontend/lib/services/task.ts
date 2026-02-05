export interface Task {
  id: string;
  title: string;
  description?: string;
  completed: boolean;
  createdAt: string;
  updatedAt: string;
  userId: string;
}

export interface TaskCreateData {
  title: string;
  description?: string;
  completed?: boolean;
}

export interface TaskUpdateData extends Partial<TaskCreateData> {}

export interface ApiResponse<T> {
  success: boolean;
  data?: T;
  error?: {
    message: string;
    code: string;
  };
}

export interface PaginatedTasks {
  tasks: Task[];
  pagination: {
    page: number;
    pageSize: number;
    total: number;
    hasNextPage: boolean;
  };
}

// Create a new task
export const createTask = async (taskData: TaskCreateData): Promise<ApiResponse<{ task: Task }>> => {
  try {
    // Fixed token retrieval to check both localStorage and cookies
    let token = localStorage.getItem('auth_token') || localStorage.getItem('access_token');
    
    // If not in localStorage, try to get from cookies
    if (!token) {
      const cookies = document.cookie.split(';');
      for (let cookie of cookies) {
        const [name, value] = cookie.trim().split('=');
        if (name === 'auth_token') {
          token = value;
          break;
        }
      }
    }
    
    if (!token) {
      console.error('No authentication token found');
      return {
        success: false,
        error: {
          message: 'No authentication token found',
          code: 'AUTH_ERROR',
        },
      };
    }

    const response = await fetch(`${process.env.NEXT_PUBLIC_API_BASE_URL || 'http://localhost:8000'}${process.env.NEXT_PUBLIC_API_V1_PREFIX || '/api/v1'}/tasks/`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
        'Authorization': `Bearer ${token}`
      },
      body: JSON.stringify(taskData),
    });

    const data = await response.json();

    if (!response.ok) {
      console.error('Failed to create task:', data);
      return {
        success: false,
        error: {
          message: data.detail || data.message || 'Failed to create task',
          code: 'CREATE_TASK_ERROR',
        },
      };
    }

    return {
      success: true,
      data: { task: data }
    };
  } catch (error: any) {
    console.error('Error creating task:', error);
    return {
      success: false,
      error: {
        message: error.message || 'Failed to create task',
        code: 'CREATE_TASK_ERROR',
      },
    };
  }
};

// Get tasks with pagination and optional filtering
export const getTasks = async (
  page: number = 1,
  pageSize: number = 10,
  status?: 'all' | 'completed' | 'pending'
): Promise<ApiResponse<PaginatedTasks>> => {
  try {
    // Fixed token retrieval to check both localStorage and cookies
    let token = localStorage.getItem('auth_token') || localStorage.getItem('access_token');
    
    // If not in localStorage, try to get from cookies
    if (!token) {
      const cookies = document.cookie.split(';');
      for (let cookie of cookies) {
        const [name, value] = cookie.trim().split('=');
        if (name === 'auth_token') {
          token = value;
          break;
        }
      }
    }
    
    if (!token) {
      console.error('No authentication token found');
      return {
        success: false,
        error: {
          message: 'No authentication token found',
          code: 'AUTH_ERROR',
        },
      };
    }

    // Build query parameters according to backend API (using skip/limit instead of page/page_size)
    const skip = (page - 1) * pageSize;
    const params = new URLSearchParams({
      skip: skip.toString(),
      limit: pageSize.toString(),
    });

    if (status && status !== 'all') {
      params.append('completed', status === 'completed' ? 'true' : 'false');
    }

    // Log the API call for debugging
    const apiUrl = `${process.env.NEXT_PUBLIC_API_BASE_URL || 'http://localhost:8000'}${process.env.NEXT_PUBLIC_API_V1_PREFIX || '/api/v1'}/tasks/?${params.toString()}`;
    console.log('Fetching tasks from:', apiUrl);

    // Fetch tasks from the backend
    const tasksResponse = await fetch(apiUrl, {
      method: 'GET',
      headers: {
        'Content-Type': 'application/json',
        'Authorization': `Bearer ${token}`
      },
    });

    console.log('Tasks response status:', tasksResponse.status);

    const tasksData = await tasksResponse.json();
    console.log('Tasks response data:', tasksData);

    if (!tasksResponse.ok) {
      console.error('Failed to fetch tasks:', tasksData);
      return {
        success: false,
        error: {
          message: tasksData.detail || tasksData.message || 'Failed to fetch tasks',
          code: 'FETCH_TASKS_ERROR',
        },
      };
    }

    // Get the total count from the stats endpoint
    const statsApiUrl = `${process.env.NEXT_PUBLIC_API_BASE_URL || 'http://localhost:8000'}${process.env.NEXT_PUBLIC_API_V1_PREFIX || '/api/v1'}/tasks/stats`;
    console.log('Fetching task stats from:', statsApiUrl);

    const statsResponse = await fetch(statsApiUrl, {
      method: 'GET',
      headers: {
        'Content-Type': 'application/json',
        'Authorization': `Bearer ${token}`
      },
    });

    console.log('Stats response status:', statsResponse.status);

    const statsData = await statsResponse.json();
    console.log('Stats response data:', statsData);

    let total = 0;
    if (statsResponse.ok) {
      total = statsData.total_tasks || 0;
    } else {
      console.warn('Failed to fetch task stats, falling back to array length:', statsData);
      // Fallback to the length of the returned array if stats call fails
      total = Array.isArray(tasksData) ? tasksData.length : 0;
    }

    let tasks: Task[] = [];
    if (Array.isArray(tasksData)) {
      tasks = tasksData;
    } else {
      // Fallback if data is not an array
      tasks = [];
    }

    const totalPages = Math.ceil(total / pageSize);
    const hasNextPage = page < totalPages;

    console.log(`Successfully fetched ${tasks.length} tasks, total: ${total}`);

    return {
      success: true,
      data: {
        tasks: tasks,
        pagination: {
          page,
          pageSize,
          total,
          hasNextPage
        }
      }
    };
  } catch (error: any) {
    console.error('Error fetching tasks:', error);
    return {
      success: false,
      error: {
        message: error.message || 'Failed to fetch tasks',
        code: 'FETCH_TASKS_ERROR',
      },
    };
  }
};

// Update a task
export const updateTask = async (
  taskId: string,
  taskData: TaskUpdateData
): Promise<ApiResponse<{ task: Task }>> => {
  try {
    // Fixed token retrieval to check both localStorage and cookies
    let token = localStorage.getItem('auth_token') || localStorage.getItem('access_token');
    
    // If not in localStorage, try to get from cookies
    if (!token) {
      const cookies = document.cookie.split(';');
      for (let cookie of cookies) {
        const [name, value] = cookie.trim().split('=');
        if (name === 'auth_token') {
          token = value;
          break;
        }
      }
    }
    
    if (!token) {
      console.error('No authentication token found');
      return {
        success: false,
        error: {
          message: 'No authentication token found',
          code: 'AUTH_ERROR',
        },
      };
    }

    const response = await fetch(`${process.env.NEXT_PUBLIC_API_BASE_URL || 'http://localhost:8000'}${process.env.NEXT_PUBLIC_API_V1_PREFIX || '/api/v1'}/tasks/${taskId}`, {
      method: 'PUT',
      headers: {
        'Content-Type': 'application/json',
        'Authorization': `Bearer ${token}`
      },
      body: JSON.stringify(taskData),
    });

    const data = await response.json();

    if (!response.ok) {
      console.error('Failed to update task:', data);
      return {
        success: false,
        error: {
          message: data.detail || data.message || 'Failed to update task',
          code: 'UPDATE_TASK_ERROR',
        },
      };
    }

    return {
      success: true,
      data: { task: data }
    };
  } catch (error: any) {
    console.error('Error updating task:', error);
    return {
      success: false,
      error: {
        message: error.message || 'Failed to update task',
        code: 'UPDATE_TASK_ERROR',
      },
    };
  }
};

// Delete a task
export const deleteTask = async (taskId: string): Promise<ApiResponse<{ deletedId: string }>> => {
  try {
    // Fixed token retrieval to check both localStorage and cookies
    let token = localStorage.getItem('auth_token') || localStorage.getItem('access_token');
    
    // If not in localStorage, try to get from cookies
    if (!token) {
      const cookies = document.cookie.split(';');
      for (let cookie of cookies) {
        const [name, value] = cookie.trim().split('=');
        if (name === 'auth_token') {
          token = value;
          break;
        }
      }
    }
    
    if (!token) {
      console.error('No authentication token found');
      return {
        success: false,
        error: {
          message: 'No authentication token found',
          code: 'AUTH_ERROR',
        },
      };
    }

    const response = await fetch(`${process.env.NEXT_PUBLIC_API_BASE_URL || 'http://localhost:8000'}${process.env.NEXT_PUBLIC_API_V1_PREFIX || '/api/v1'}/tasks/${taskId}`, {
      method: 'DELETE',
      headers: {
        'Content-Type': 'application/json',
        'Authorization': `Bearer ${token}`
      },
    });

    const data = await response.json();

    if (!response.ok) {
      console.error('Failed to delete task:', data);
      return {
        success: false,
        error: {
          message: data.detail || data.message || 'Failed to delete task',
          code: 'DELETE_TASK_ERROR',
        },
      };
    }

    return {
      success: true,
      data: { deletedId: taskId }
    };
  } catch (error: any) {
    console.error('Error deleting task:', error);
    return {
      success: false,
      error: {
        message: error.message || 'Failed to delete task',
        code: 'DELETE_TASK_ERROR',
      },
    };
  }
};

// Toggle task completion status - Optimized to use a single API call
export const toggleTaskCompletion = async (taskId: string): Promise<ApiResponse<{ task: Task }>> => {
  try {
    // Fixed token retrieval to check both localStorage and cookies
    let token = localStorage.getItem('auth_token') || localStorage.getItem('access_token');
    
    // If not in localStorage, try to get from cookies
    if (!token) {
      const cookies = document.cookie.split(';');
      for (let cookie of cookies) {
        const [name, value] = cookie.trim().split('=');
        if (name === 'auth_token') {
          token = value;
          break;
        }
      }
    }
    
    if (!token) {
      console.error('No authentication token found');
      return {
        success: false,
        error: {
          message: 'No authentication token found',
          code: 'AUTH_ERROR',
        },
      };
    }

    // Directly toggle the task completion status with a PATCH request
    const response = await fetch(`${process.env.NEXT_PUBLIC_API_BASE_URL || 'http://localhost:8000'}${process.env.NEXT_PUBLIC_API_V1_PREFIX || '/api/v1'}/tasks/${taskId}/toggle`, {
      method: 'PATCH', // Changed to PATCH for toggle operation
      headers: {
        'Content-Type': 'application/json',
        'Authorization': `Bearer ${token}`
      },
    });

    const data = await response.json();

    if (!response.ok) {
      console.error('Failed to toggle task completion:', data);
      // Fallback: try the original GET+PUT approach if PATCH endpoint doesn't exist
      console.warn('Toggle endpoint not found, attempting GET+PUT fallback...');

      // Get the current task to toggle its completion status
      const getResponse = await fetch(`${process.env.NEXT_PUBLIC_API_BASE_URL || 'http://localhost:8000'}${process.env.NEXT_PUBLIC_API_V1_PREFIX || '/api/v1'}/tasks/${taskId}`, {
        method: 'GET',
        headers: {
          'Content-Type': 'application/json',
          'Authorization': `Bearer ${token}`
        },
      });

      const taskData = await getResponse.json();

      if (!getResponse.ok) {
        return {
          success: false,
          error: {
            message: taskData.detail || taskData.message || 'Failed to fetch task',
            code: 'FETCH_TASK_ERROR',
          },
        };
      }

      // Update the task with the opposite completion status
      const updateResponse = await fetch(`${process.env.NEXT_PUBLIC_API_BASE_URL || 'http://localhost:8000'}${process.env.NEXT_PUBLIC_API_V1_PREFIX || '/api/v1'}/tasks/${taskId}`, {
        method: 'PUT',
        headers: {
          'Content-Type': 'application/json',
          'Authorization': `Bearer ${token}`
        },
        body: JSON.stringify({
          title: taskData.title,
          description: taskData.description,
          completed: !taskData.completed  // Toggle the completion status
        }),
      });

      const updatedTaskData = await updateResponse.json();

      if (!updateResponse.ok) {
        return {
          success: false,
          error: {
            message: updatedTaskData.detail || updatedTaskData.message || 'Failed to toggle task completion',
            code: 'TOGGLE_TASK_ERROR',
          },
        };
      }

      return {
        success: true,
        data: { task: updatedTaskData }
      };
    }

    return {
      success: true,
      data: { task: data }
    };
  } catch (error: any) {
    console.error('Error toggling task:', error);
    return {
      success: false,
      error: {
        message: error.message || 'Failed to toggle task completion',
        code: 'TOGGLE_TASK_ERROR',
      },
    };
  }
};