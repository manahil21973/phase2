'use client';

import React, { useState, useEffect } from 'react';
import { Task, updateTask, deleteTask, toggleTaskCompletion, createTask, getTasks } from '@/lib/services/task';
import TaskList from '@/components/tasks/TaskList';
import TaskForm from '@/components/tasks/TaskForm';
import Modal from '@/components/ui/Modal';
import Button from '@/components/ui/Button';
import { useToast } from '@/components/providers/toast-context';
import { useSession } from '@/components/providers/session-context';

const DashboardPage = () => {
  const [showCreateModal, setShowCreateModal] = useState(false);
  const [editingTask, setEditingTask] = useState<Task | null>(null);
  const [isSubmitting, setIsSubmitting] = useState(false);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);
  const { addToast } = useToast();
  const { user, isAuthenticated } = useSession();

  // Initialize dashboard data
  useEffect(() => {
    if (isAuthenticated) {
      loadInitialData();
    }
  }, [isAuthenticated]);

  const loadInitialData = async () => {
    try {
      setLoading(true);
      console.log('Loading initial dashboard data...');

      // Load initial tasks
      const response = await getTasks(1, 10);
      console.log('Get tasks response:', response);

      if (!response.success) {
        setError(response.error?.message || 'Failed to load tasks');
        console.error('Failed to load tasks:', response.error);
      }
    } catch (err) {
      console.error('Error in loadInitialData:', err);
      setError(err instanceof Error ? err.message : 'Failed to load dashboard data');
    } finally {
      setLoading(false);
    }
  };

  const handleCreateTask = async (taskData: { title: string; description?: string }) => {
    setIsSubmitting(true);
    try {
      const response = await createTask(taskData);
      if (response.success) {
        addToast('Task created successfully!', 'success');
        setShowCreateModal(false);
      } else {
        addToast(response.error?.message || 'Failed to create task', 'error');
      }
    } catch (error) {
      console.error('Error creating task:', error);
      addToast('Failed to create task', 'error');
    } finally {
      setIsSubmitting(false);
    }
  };

  const handleUpdateTask = async (taskData: { title: string; description?: string }) => {
    if (!editingTask) return;

    setIsSubmitting(true);
    try {
      const response = await updateTask(editingTask.id, taskData);
      if (response.success) {
        addToast('Task updated successfully!', 'success');
        setEditingTask(null);
      } else {
        addToast(response.error?.message || 'Failed to update task', 'error');
      }
    } catch (error) {
      console.error('Error updating task:', error);
      addToast('Failed to update task', 'error');
    } finally {
      setIsSubmitting(false);
    }
  };

  const handleDeleteTask = async (taskId: string) => {
    if (!window.confirm('Are you sure you want to delete this task?')) {
      return;
    }

    try {
      const response = await deleteTask(taskId);
      if (response.success) {
        addToast('Task deleted successfully!', 'success');
      } else {
        addToast(response.error?.message || 'Failed to delete task', 'error');
      }
    } catch (error) {
      console.error('Error deleting task:', error);
      addToast('Failed to delete task', 'error');
    }
  };

  const handleToggleTask = async (taskId: string) => {
    try {
      const response = await toggleTaskCompletion(taskId);
      if (response.success) {
        addToast('Task status updated!', 'success');
      } else {
        addToast(response.error?.message || 'Failed to update task status', 'error');
      }
    } catch (error) {
      console.error('Error toggling task:', error);
      addToast('Failed to update task status', 'error');
    }
  };

  if (loading) {
    return (
      <div className="flex items-center justify-center min-h-screen">
        <div className="animate-spin rounded-full h-12 w-12 border-t-2 border-b-2 border-blue-500"></div>
        <span className="ml-3">Loading dashboard...</span>
      </div>
    );
  }

  if (error) {
    return (
      <div className="flex flex-col items-center justify-center min-h-screen p-4">
        <div className="bg-red-100 border border-red-400 text-red-700 px-4 py-3 rounded max-w-md">
          <strong>Error: </strong> {error}
        </div>
        <Button
          variant="primary"
          className="mt-4"
          onClick={loadInitialData}
        >
          Retry
        </Button>
      </div>
    );
  }

  return (
    <div>
      <div className="mb-8">
        <div className="flex items-center justify-between">
          <div>
            <h1 className="text-2xl font-bold text-gray-900">My Tasks</h1>
            <p className="mt-1 text-sm text-gray-600">Manage your daily activities efficiently</p>
          </div>
          <Button
            onClick={() => setShowCreateModal(true)}
            variant="primary"
            className="flex items-center text-sm"
          >
            <svg className="mr-2 h-4 w-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path strokeLinecap="round" strokeLinejoin="round" strokeWidth="2" d="M12 6v6m0 0v6m0-6h6m-6 0H6" />
            </svg>
            New Task
          </Button>
        </div>

        {user && (
          <div className="mt-4 p-4 bg-blue-50 rounded-lg">
            <p className="text-sm text-blue-800">Welcome back, <span className="font-medium">{user.name || user.email}</span>!</p>
          </div>
        )}
      </div>

      <TaskList
        onEdit={(task) => setEditingTask(task)}
        onDelete={handleDeleteTask}
        onToggle={handleToggleTask}
      />

      {/* Create Task Modal */}
      <Modal
        isOpen={showCreateModal}
        onClose={() => setShowCreateModal(false)}
        title="Create New Task"
        size="medium"
      >
        <TaskForm
          onSubmit={handleCreateTask}
          onCancel={() => setShowCreateModal(false)}
          isLoading={isSubmitting}
          submitLabel="Create Task"
        />
      </Modal>

      {/* Edit Task Modal */}
      {editingTask && (
        <Modal
          isOpen={!!editingTask}
          onClose={() => setEditingTask(null)}
          title="Edit Task"
          size="medium"
        >
          <TaskForm
            key={editingTask.id} // Add key to remount component when editingTask changes
            initialData={{
              title: editingTask.title,
              description: editingTask.description,
            }}
            onSubmit={handleUpdateTask}
            onCancel={() => setEditingTask(null)}
            isLoading={isSubmitting}
            submitLabel="Update Task"
          />
        </Modal>
      )}
    </div>
  );
};

export default DashboardPage;