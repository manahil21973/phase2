'use client';

import React, { useState, useEffect } from 'react';
import { useParams, useRouter } from 'next/navigation';
import { Task, getTasks, updateTask } from '@/lib/services/task';
import TaskForm from '@/components/tasks/TaskForm';
import { useToast } from '@/components/providers/toast-context';

const EditTaskPage = () => {
  const { id } = useParams<{ id: string }>();
  const router = useRouter();
  const { addToast } = useToast();
  const [task, setTask] = useState<Task | null>(null);
  const [loading, setLoading] = useState(true);
  const [isSubmitting, setIsSubmitting] = useState(false);

  useEffect(() => {
    const fetchTask = async () => {
      try {
        setLoading(true);
        // In a real implementation, we would fetch the specific task by ID
        // For now, we'll fetch all tasks and find the one with the matching ID
        const response = await getTasks(1, 100); // Get all tasks

        if (response.success && response.data) {
          const foundTask = response.data.tasks.find(t => t.id === id);
          if (foundTask) {
            setTask(foundTask);
          } else {
            addToast('Task not found', 'error');
            router.push('/dashboard');
          }
        } else {
          addToast(response.error?.message || 'Failed to fetch task', 'error');
          router.push('/dashboard');
        }
      } catch (error) {
        console.error('Error fetching task:', error);
        addToast('An error occurred while fetching the task', 'error');
        router.push('/dashboard');
      } finally {
        setLoading(false);
      }
    };

    if (id) {
      fetchTask();
    }
  }, [id, router, addToast]);

  const handleUpdateTask = async (taskData: { title: string; description?: string }) => {
    if (!task) return;

    setIsSubmitting(true);
    try {
      const response = await updateTask(task.id, taskData);
      if (response.success) {
        addToast('Task updated successfully!', 'success');
        // Redirect to dashboard after a short delay
        setTimeout(() => {
          router.push('/dashboard');
        }, 1000);
      } else {
        addToast(response.error?.message || 'Failed to update task', 'error');
      }
    } catch (error) {
      console.error('Error updating task:', error);
      addToast('An unexpected error occurred while updating the task', 'error');
    } finally {
      setIsSubmitting(false);
    }
  };

  if (loading) {
    return (
      <div className="flex items-center justify-center py-12">
        <div className="animate-spin rounded-full h-12 w-12 border-t-2 border-b-2 border-blue-500"></div>
      </div>
    );
  }

  if (!task) {
    return (
      <div className="flex items-center justify-center py-12">
        <p className="text-gray-600">Task not found</p>
      </div>
    );
  }

  return (
    <div className="max-w-2xl mx-auto">
      <div className="mb-6">
        <h1 className="text-2xl font-bold text-gray-900">Edit Task</h1>
        <p className="text-gray-600">Update the details for your task</p>
      </div>

      <TaskForm
        initialData={{
          title: task.title,
          description: task.description || '',
        }}
        onSubmit={handleUpdateTask}
        onCancel={() => router.back()}
        isLoading={isSubmitting}
        submitLabel="Update Task"
      />
    </div>
  );
};

export default EditTaskPage;