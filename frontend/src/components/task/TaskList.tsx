'use client';

import { useState, useEffect } from 'react';
import { Input } from '../ui/input';
import { Select, SelectContent, SelectItem, SelectTrigger, SelectValue } from '../ui/select';
import { TaskItem } from './TaskItem';
import { TaskForm } from './TaskForm';
import apiClient from '@/src/lib/api';

interface Task {
  id: string;
  user_id: string;
  title: string;
  description?: string;
  completed: boolean;
  priority?: string;
  tags?: string;
  due_date?: string;
  recurring_interval?: string;
  created_at: string;
  updated_at: string;
}

export default function TaskList() {
  const [tasks, setTasks] = useState<Task[]>([]);
  const [loading, setLoading] = useState(true);
  const [showForm, setShowForm] = useState(false);
  const [editingTask, setEditingTask] = useState<Task | null>(null);
  const [error, setError] = useState('');
  const [searchQuery, setSearchQuery] = useState('');
  const [filterCompleted, setFilterCompleted] = useState<string>('all'); // 'all', 'completed', 'pending'
  const [filterPriority, setFilterPriority] = useState<string>('all'); // 'all', 'high', 'medium', 'low'
  const [filterTags, setFilterTags] = useState<string>(''); // filter by tags
  const [filterDueDateFrom, setFilterDueDateFrom] = useState<string>(''); // filter due date from
  const [filterDueDateTo, setFilterDueDateTo] = useState<string>(''); // filter due date to
  const [sortBy, setSortBy] = useState<string>('created_at'); // 'created_at', 'due_date', 'priority', 'title'

  useEffect(() => {
    fetchTasks();
  }, [searchQuery, filterCompleted, filterPriority, filterTags, filterDueDateFrom, filterDueDateTo, sortBy]);

  const fetchTasks = async () => {
    try {
      setLoading(true);
      // Get user ID from somewhere - for now using a placeholder
      // In a real app, you'd get this from the auth context or user profile
      const userId = localStorage.getItem('user_id') || 'current_user_id';

      // Prepare filter parameters
      const params: any = {
        user_id: userId,
        search: searchQuery || undefined,
        sort: sortBy
      };

      // Add completed filter
      if (filterCompleted === 'completed') {
        params.completed = true;
      } else if (filterCompleted === 'pending') {
        params.completed = false;
      }

      // Add priority filter
      if (filterPriority !== 'all') {
        params.priority = filterPriority;
      }

      // Add tags filter
      if (filterTags) {
        params.tags = filterTags;
      }

      // Add due date range filters
      if (filterDueDateFrom) {
        params.due_date_from = filterDueDateFrom;
      }
      if (filterDueDateTo) {
        params.due_date_to = filterDueDateTo;
      }

      const data = await apiClient.getTasksWithFilters(userId, params);
      setTasks(data);
    } catch (err: any) {
      setError(err.message || 'Failed to load tasks');
    } finally {
      setLoading(false);
    }
  };

  const handleTaskCreated = (newTask: Task) => {
    setTasks([newTask, ...tasks]);
    setShowForm(false);
  };

  const handleTaskUpdated = (updatedTask: Task) => {
    setTasks(tasks.map(task => task.id === updatedTask.id ? updatedTask : task));
    setEditingTask(null);
  };

  const handleTaskDeleted = (taskId: string) => {
    setTasks(tasks.filter(task => task.id !== taskId));
  };

  const handleToggleComplete = async (task: Task) => {
    try {
      const userId = localStorage.getItem('user_id') || 'current_user_id';
      const updatedTask = await apiClient.toggleTaskCompletion(userId, task.id, !task.completed);
      setTasks(tasks.map(t => t.id === task.id ? updatedTask : t));
    } catch (err: any) {
      setError(err.message || 'Failed to update task');
    }
  };

  const handleEdit = (task: Task) => {
    setEditingTask(task);
    setShowForm(true);
  };

  if (loading) {
    return (
      <div className="flex justify-center items-center h-64">
        <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-blue-500"></div>
      </div>
    );
  }

  return (
    <div className="w-full">
      {error && (
        <div className="mb-4 p-3 bg-red-100 text-red-700 rounded-lg dark:bg-red-900/30 dark:text-red-300">
          {error}
        </div>
      )}

      <div className="flex flex-col md:flex-row md:items-center md:justify-between gap-4 mb-6">
        <div>
          <h2 className="text-2xl font-bold text-gray-800 dark:text-white">Your Tasks</h2>
          <p className="text-gray-600 dark:text-gray-400 text-sm mt-1">
            {tasks.length} {tasks.length === 1 ? 'task' : 'tasks'}
          </p>
        </div>

        <div className="flex flex-col sm:flex-row gap-3">
          <button
            onClick={() => {
              setEditingTask(null);
              setShowForm(true);
            }}
            className="px-4 py-2 bg-gradient-to-r from-blue-500 to-purple-600 text-white font-medium rounded-lg shadow-md hover:from-blue-600 hover:to-purple-700 transition-all"
          >
            Add New Task
          </button>
        </div>
      </div>

      {/* Search and Filter Controls */}
      <div className="bg-white/20 backdrop-blur-md rounded-xl p-4 mb-6 dark:bg-gray-800/20">
        <div className="grid grid-cols-1 md:grid-cols-4 gap-4">
          <div className="md:col-span-2">
            <Input
              placeholder="Search tasks..."
              value={searchQuery}
              onChange={(e) => setSearchQuery(e.target.value)}
              className="w-full"
            />
          </div>

          <div>
            <Select value={filterCompleted} onValueChange={setFilterCompleted}>
              <SelectTrigger>
                <SelectValue placeholder="Completion" />
              </SelectTrigger>
              <SelectContent>
                <SelectItem value="all">All Tasks</SelectItem>
                <SelectItem value="pending">Pending</SelectItem>
                <SelectItem value="completed">Completed</SelectItem>
              </SelectContent>
            </Select>
          </div>

          <div>
            <Select value={filterPriority} onValueChange={setFilterPriority}>
              <SelectTrigger>
                <SelectValue placeholder="Priority" />
              </SelectTrigger>
              <SelectContent>
                <SelectItem value="all">All Priorities</SelectItem>
                <SelectItem value="high">High</SelectItem>
                <SelectItem value="medium">Medium</SelectItem>
                <SelectItem value="low">Low</SelectItem>
              </SelectContent>
            </Select>
          </div>
        </div>

        <div className="mt-4 grid grid-cols-1 md:grid-cols-3 gap-4">
          <div>
            <Select value={sortBy} onValueChange={setSortBy}>
              <SelectTrigger>
                <SelectValue placeholder="Sort by" />
              </SelectTrigger>
              <SelectContent>
                <SelectItem value="created_at">Created Date</SelectItem>
                <SelectItem value="due_date">Due Date</SelectItem>
                <SelectItem value="priority">Priority</SelectItem>
                <SelectItem value="title">Title</SelectItem>
              </SelectContent>
            </Select>
          </div>

          {/* Advanced Filter: Tags */}
          <div>
            <Input
              placeholder="Filter by tags..."
              value={filterTags}
              onChange={(e) => setFilterTags(e.target.value)}
              className="w-full"
            />
          </div>

          {/* Advanced Filter: Due Date Range */}
          <div className="flex gap-2">
            <Input
              type="date"
              placeholder="From"
              value={filterDueDateFrom}
              onChange={(e) => setFilterDueDateFrom(e.target.value)}
              className="w-full"
            />
            <Input
              type="date"
              placeholder="To"
              value={filterDueDateTo}
              onChange={(e) => setFilterDueDateTo(e.target.value)}
              className="w-full"
            />
          </div>
        </div>
      </div>

      {showForm && (
        <div className="mb-6">
          <TaskForm
            task={editingTask || undefined}
            onSubmit={editingTask ? handleTaskUpdated : handleTaskCreated}
            onCancel={() => {
              setShowForm(false);
              setEditingTask(null);
            }}
          />
        </div>
      )}

      {tasks.length === 0 ? (
        <div className="text-center py-12">
          <p className="text-gray-600 dark:text-gray-400">No tasks yet. Add your first task!</p>
        </div>
      ) : (
        <div className="space-y-3">
          {tasks.map((task) => (
            <TaskItem
              key={task.id}
              task={task}
              onToggleComplete={handleToggleComplete}
              onEdit={handleEdit}
              onDelete={handleTaskDeleted}
            />
          ))}
        </div>
      )}
    </div>
  );
}