'use client'

import { useState } from 'react'

export default function Home() {
  const [tasks, setTasks] = useState([
    { id: 1, title: 'Sample Task', completed: false },
    { id: 2, title: 'Another Task', completed: true },
  ])

  return (
    <div className="min-h-screen bg-gradient-to-br from-blue-50 to-purple-100 dark:from-gray-800 dark:to-gray-900 p-4">
      <div className="max-w-4xl mx-auto">
        <header className="py-8">
          <h1 className="text-3xl font-bold text-center text-gray-800 dark:text-white">
            Todo App
          </h1>
        </header>

        <main className="bg-white/30 backdrop-blur-md rounded-xl shadow-lg p-6 dark:bg-gray-700/30">
          <div className="mb-6">
            <h2 className="text-xl font-semibold text-gray-700 dark:text-gray-200 mb-4">
              Your Tasks
            </h2>
            <ul className="space-y-2">
              {tasks.map((task) => (
                <li
                  key={task.id}
                  className="flex items-center justify-between p-3 bg-white dark:bg-gray-800 rounded-lg shadow"
                >
                  <span className={`${task.completed ? 'line-through text-gray-500' : 'text-gray-800 dark:text-gray-200'}`}>
                    {task.title}
                  </span>
                  <input
                    type="checkbox"
                    checked={task.completed}
                    onChange={() => {}}
                    className="h-5 w-5 rounded border-gray-300 text-indigo-600 focus:ring-indigo-500"
                  />
                </li>
              ))}
            </ul>
          </div>

          <div className="mt-6">
            <button className="w-full py-3 px-4 bg-gradient-to-r from-blue-500 to-purple-600 text-white font-medium rounded-lg shadow-md hover:from-blue-600 hover:to-purple-700 transition-all">
              Add New Task
            </button>
          </div>
        </main>
      </div>
    </div>
  )
}