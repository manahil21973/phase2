'use client';

import React, { useState } from 'react';
import { createTask } from '@/lib/services/task';
import TaskForm from '@/components/tasks/TaskForm';
import { useToast } from '@/components/providers/toast-context';
import { useRouter } from 'next/navigation';

const CreateTaskPage = () => {
  const [isSubmitting, setIsSubmitting] = useState(false);
  const { addToast } = useToast();
  const router = useRouter();

  const handleCreateTask = async (taskData: { title: string; description?: string }) => {
    setIsSubmitting(true);
    try {
      const response = await createTask(taskData);
      if (response.success) {
        addToast('Task created successfully!', 'success');
        // Redirect to dashboard after a short delay
        setTimeout(() => {
          router.push('/dashboard');
        }, 1000);
      } else {
        addToast(response.error?.message || 'Failed to create task', 'error');
      }
    } catch (error) {
      console.error('Error creating task:', error);
      addToast('An unexpected error occurred while creating the task', 'error');
    } finally {
      setIsSubmitting(false);
    }
  };

  return (
    <div className="max-w-2xl mx-auto">
      <div className="mb-6">
        <h1 className="text-2xl font-bold text-gray-900">Create New Task</h1>
        <p className="text-gray-600">Fill in the details for your new task</p>
      </div>

      <TaskForm
        onSubmit={handleCreateTask}
        onCancel={() => router.back()}
        isLoading={isSubmitting}
        submitLabel="Create Task"
      />
    </div>
  );
};

export default CreateTaskPage;