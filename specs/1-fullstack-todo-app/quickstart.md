# Quickstart Guide: Full-Stack Todo Application

**Feature**: 1-fullstack-todo-app
**Date**: 2026-01-01
**Status**: Complete

## Overview

This guide provides a quick setup and run instructions for the Full-Stack Todo Application. The application uses a monorepo structure with Next.js frontend and FastAPI backend.

## Prerequisites

- Node.js 18+ (for frontend development)
- Python 3.11+ (for backend development)
- Poetry (for Python dependency management)
- PostgreSQL (or access to Neon Serverless PostgreSQL)
- Git

## Environment Setup

### 1. Clone the Repository

```bash
git clone <repository-url>
cd todo-full-stack-app
```

### 2. Backend Setup

```bash
# Navigate to backend directory
cd backend

# Install Python dependencies using Poetry
poetry install

# Activate the virtual environment
poetry shell

# Set up environment variables
cp .env.example .env
# Edit .env with your configuration
```

Required environment variables for backend:
- `DATABASE_URL`: PostgreSQL connection string (Neon Serverless)
- `BETTER_AUTH_SECRET`: Secret key for JWT signing (min 32 characters)
- `JWT_EXPIRY_HOURS`: JWT token expiry (default: 168 hours = 7 days)

### 3. Frontend Setup

```bash
# Navigate to frontend directory (from project root)
cd frontend

# Install dependencies
npm install
# or
yarn install
# or
pnpm install
```

Required environment variables for frontend:
- `NEXT_PUBLIC_BETTER_AUTH_URL`: Better Auth server URL
- `NEXT_PUBLIC_BETTER_AUTH_SECRET`: Same secret as backend

## Running the Application

### 1. Start the Backend

```bash
# From backend directory
poetry shell
cd src
uvicorn main:app --reload --port 8000
```

The backend API will be available at `http://localhost:8000`

### 2. Start the Frontend

```bash
# From frontend directory
npm run dev
# or
yarn dev
# or
pnpm dev
```

The frontend will be available at `http://localhost:3000`

## API Endpoints

All endpoints follow the pattern: `http://localhost:8000/api/{user_id}/`

### Task Endpoints
- `GET /api/{user_id}/tasks` - List all tasks for user
- `POST /api/{user_id}/tasks` - Create a new task
- `GET /api/{user_id}/tasks/{id}` - Get specific task
- `PUT /api/{user_id}/tasks/{id}` - Update a task
- `DELETE /api/{user_id}/tasks/{id}` - Delete a task
- `PATCH /api/{user_id}/tasks/{id}/complete` - Toggle task completion

### Authentication Endpoints
- `POST /auth/signup` - User registration
- `POST /auth/signin` - User login

## Database Setup

### 1. Set up Neon Database

1. Create a Neon account and project
2. Get your connection string from the Neon dashboard
3. Set the `DATABASE_URL` environment variable

### 2. Initialize Database Schema

```bash
# From backend directory
poetry shell
cd src
python -m database.database # This should run initial migrations
```

## Development Commands

### Backend Commands
```bash
# Run tests
poetry run pytest

# Run with auto-reload
poetry run uvicorn src.main:app --reload

# Format code
poetry run black .
poetry run isort .
```

### Frontend Commands
```bash
# Development server
npm run dev

# Build for production
npm run build

# Run tests
npm run test

# Lint code
npm run lint

# Format code
npm run format
```

## Key Technologies

- **Frontend**: Next.js 16+, TypeScript, Tailwind CSS, shadcn/ui
- **Backend**: FastAPI, Python 3.11+, SQLModel, Pydantic
- **Database**: Neon Serverless PostgreSQL
- **Authentication**: Better Auth with JWT
- **Deployment**: Vercel (frontend), Vercel Serverless Functions (backend)

## Project Structure

```
todo-full-stack-app/
├── backend/                 # FastAPI backend
│   ├── src/
│   │   ├── models/         # SQLModel definitions
│   │   ├── services/       # Business logic
│   │   ├── api/           # API routers
│   │   ├── database/      # Database configuration
│   │   └── main.py        # Application entry point
│   └── tests/
├── frontend/               # Next.js frontend
│   ├── src/
│   │   ├── app/           # App Router pages
│   │   ├── components/    # React components
│   │   ├── lib/          # Utilities and API clients
│   │   └── hooks/        # Custom React hooks
│   ├── styles/
│   └── public/
└── shared/                 # Shared types (if needed)
```

## Common Tasks

### Adding a New API Endpoint
1. Define the endpoint in a new router file in `backend/src/api/`
2. Add the route to the main application in `backend/src/main.py`
3. Create corresponding frontend API client function in `frontend/src/lib/api.ts`

### Adding a New Component
1. Create the component in `frontend/src/components/`
2. Use shadcn/ui primitives where possible
3. Add proper TypeScript interfaces for props
4. Include accessibility attributes (ARIA labels, keyboard navigation)

### Running in Production Mode
```bash
# Backend
gunicorn src.main:app -w 4 -k uvicorn.workers.UvicornWorker

# Frontend
npm run build && npm run start
```

## Troubleshooting

### Common Issues

1. **Database Connection Issues**
   - Verify your Neon connection string is correct
   - Check that your database is running and accessible
   - Ensure environment variables are properly set

2. **Authentication Issues**
   - Verify that BETTER_AUTH_SECRET is the same in both frontend and backend
   - Check that JWT tokens are properly included in API requests
   - Confirm that user_id in URL matches the authenticated user

3. **Frontend Build Issues**
   - Clear node_modules and reinstall dependencies
   - Check TypeScript compilation errors
   - Verify all environment variables are set properly

### Useful Commands

```bash
# Check backend API status
curl http://localhost:8000/health

# Run database migrations
python -m alembic upgrade head

# Format all code
# Backend: black . && isort .
# Frontend: npm run format
```