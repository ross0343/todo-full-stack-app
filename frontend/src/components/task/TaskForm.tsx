'use client';

import { useState, useEffect } from 'react';
import apiClient from '@/src/lib/api';
import { PrioritySelect } from './PrioritySelect';
import { TagsInput } from './TagsInput';
import { DatePicker } from './DatePicker';

interface Task {
  id?: string;
  user_id?: string;
  title: string;
  description?: string;
  completed?: boolean;
  priority?: string;
  tags?: string;
  due_date?: string;
  recurring_interval?: string;
}

interface TaskFormProps {
  task?: Task;
  onSubmit: (task: Task) => void;
  onCancel: () => void;
}

export function TaskForm({ task, onSubmit, onCancel }: TaskFormProps) {
  const [formData, setFormData] = useState<Task>({
    title: '',
    description: '',
    priority: 'medium',
    tags: '',
    due_date: '',
    recurring_interval: ''
  });
  const [error, setError] = useState('');
  const [loading, setLoading] = useState(false);

  useEffect(() => {
    if (task) {
      setFormData({
        id: task.id,
        title: task.title || '',
        description: task.description || '',
        priority: task.priority || 'medium',
        tags: task.tags || '',
        due_date: task.due_date || '',
        recurring_interval: task.recurring_interval || ''
      });
    }
  }, [task]);

  const handleChange = (e: React.ChangeEvent<HTMLInputElement | HTMLTextAreaElement | HTMLSelectElement>) => {
    const { name, value } = e.target;
    setFormData(prev => ({
      ...prev,
      [name]: value
    }));
  };

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    setLoading(true);
    setError('');

    try {
      const userId = localStorage.getItem('user_id') || 'current_user_id';

      if (task && task.id) {
        // Update existing task
        const updatedTask = await apiClient.updateTask(userId, task.id, formData);
        onSubmit(updatedTask);
      } else {
        // Create new task
        const newTask = await apiClient.createTask(userId, formData);
        onSubmit(newTask);
      }
    } catch (err: any) {
      setError(err.message || 'Failed to save task');
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="bg-white/30 backdrop-blur-md rounded-xl shadow-lg p-6 dark:bg-gray-800/30">
      <h3 className="text-lg font-semibold text-gray-800 dark:text-white mb-4">
        {task ? 'Edit Task' : 'Create New Task'}
      </h3>

      {error && (
        <div className="mb-4 p-3 bg-red-100 text-red-700 rounded-lg dark:bg-red-900/30 dark:text-red-300">
          {error}
        </div>
      )}

      <form onSubmit={handleSubmit} className="space-y-4">
        <div>
          <label htmlFor="title" className="block text-sm font-medium text-gray-700 dark:text-gray-300 mb-1">
            Title *
          </label>
          <input
            type="text"
            id="title"
            name="title"
            value={formData.title}
            onChange={handleChange}
            required
            className="w-full px-3 py-2 bg-white/80 backdrop-blur-sm border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-blue-500 dark:bg-gray-800/80 dark:border-gray-600 dark:text-white"
            placeholder="What needs to be done?"
          />
        </div>

        <div>
          <label htmlFor="description" className="block text-sm font-medium text-gray-700 dark:text-gray-300 mb-1">
            Description
          </label>
          <textarea
            id="description"
            name="description"
            value={formData.description}
            onChange={handleChange}
            rows={3}
            className="w-full px-3 py-2 bg-white/80 backdrop-blur-sm border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-blue-500 dark:bg-gray-800/80 dark:border-gray-600 dark:text-white"
            placeholder="Add details..."
          />
        </div>

        <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
          <div>
            <label htmlFor="priority" className="block text-sm font-medium text-gray-700 dark:text-gray-300 mb-1">
              Priority
            </label>
            <PrioritySelect
              value={formData.priority || 'medium'}
              onChange={(value) => setFormData(prev => ({ ...prev, priority: value }))}
              className="w-full"
            />
          </div>

          <div>
            <label htmlFor="due_date" className="block text-sm font-medium text-gray-700 dark:text-gray-300 mb-1">
              Due Date
            </label>
            <DatePicker
              value={formData.due_date ? new Date(formData.due_date) : undefined}
              onChange={(date) => setFormData(prev => ({
                ...prev,
                due_date: date ? date.toISOString().split('T')[0] : ''
              }))}
            />
          </div>
        </div>

        <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
          <div>
            <label htmlFor="tags" className="block text-sm font-medium text-gray-700 dark:text-gray-300 mb-1">
              Tags
            </label>
            <TagsInput
              value={formData.tags || ''}
              onChange={(value) => setFormData(prev => ({ ...prev, tags: value }))}
            />
          </div>

          <div>
            <label htmlFor="recurring_interval" className="block text-sm font-medium text-gray-700 dark:text-gray-300 mb-1">
              Recurring
            </label>
            <select
              id="recurring_interval"
              name="recurring_interval"
              value={formData.recurring_interval}
              onChange={handleChange}
              className="w-full px-3 py-2 bg-white/80 backdrop-blur-sm border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-blue-500 dark:bg-gray-800/80 dark:border-gray-600 dark:text-white"
            >
              <option value="">None</option>
              <option value="daily">Daily</option>
              <option value="weekly">Weekly</option>
              <option value="monthly">Monthly</option>
              <option value="yearly">Yearly</option>
            </select>
          </div>
        </div>

        <div className="flex justify-end space-x-3 pt-4">
          <button
            type="button"
            onClick={onCancel}
            className="px-4 py-2 text-sm font-medium text-gray-700 bg-white/50 backdrop-blur rounded-lg hover:bg-white/70 transition-colors dark:text-gray-300 dark:bg-gray-700/50 dark:hover:bg-gray-700"
          >
            Cancel
          </button>
          <button
            type="submit"
            disabled={loading}
            className="px-4 py-2 text-sm font-medium text-white bg-gradient-to-r from-blue-500 to-purple-600 rounded-lg shadow-md hover:from-blue-600 hover:to-purple-700 transition-all disabled:opacity-50 disabled:cursor-not-allowed"
          >
            {loading ? (task ? 'Updating...' : 'Creating...') : (task ? 'Update Task' : 'Create Task')}
          </button>
        </div>
      </form>
    </div>
  );
}