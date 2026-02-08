<!-- SYNC IMPACT REPORT:
Version change: 1.0.0 → 1.0.0
Modified principles: All principles updated to reflect Todo app requirements
Added sections: Technology Stack, Authentication, API Design, Data Management, UI/UX Principles
Removed sections: None
Templates requiring updates: ✅ updated / ⚠ pending - All templates updated
Follow-up TODOs: None
-->
# Todo App Constitution

## Core Principles

### I. Full-Stack TypeScript Development
All frontend code must be written in TypeScript using Next.js 16+ with App Router, shadcn/ui components, and Tailwind CSS. Backend APIs use FastAPI with Python, with SQLModel for database interactions. Maintain type safety across the entire stack with shared type definitions where appropriate.

### II. Authentication-First Security
Implement Better Auth with JWT tokens for all user authentication. Every API endpoint requires a valid JWT in the Authorization header. Enforce user isolation by validating that {user_id} in URLs matches the authenticated user's ID from the token. All data operations are filtered to the authenticated user only.

### III. RESTful API Design (NON-NEGOTIABLE)
All API endpoints follow RESTful conventions with the prefix /api/{user_id}/. Implement complete CRUD operations for tasks with proper HTTP methods (GET/POST/PUT/DELETE/PATCH). All endpoints must return appropriate HTTP status codes and follow consistent response formats.

### IV. Database-Driven Architecture
Use SQLModel to define database models with Neon Serverless PostgreSQL as the primary data store. Implement proper foreign key constraints between users and tasks. Ensure data integrity through schema design and validation at both application and database levels.

### V. Progressive Feature Implementation
Implement features in three phases: Basic (core CRUD operations), Intermediate (organization features like priorities/tags), and Advanced (intelligent features like recurring tasks and reminders). Each phase must be fully functional before advancing to the next phase.

### VI. Mobile-First Responsive Design
Build a responsive, mobile-first interface using glassmorphism and gradient design principles. Implement dark/light mode toggle with local storage persistence. Ensure 100% accessibility with ARIA attributes, keyboard navigation, and semantic HTML.

## Technology Stack Requirements

Frontend: Next.js 16+ (using App Router), shadcn/ui for UI components, Tailwind CSS for styling, React.js for components.
Backend: FastAPI (Python) for the API.
ORM: SQLModel for database interactions.
Database: Neon Serverless PostgreSQL.
Authentication: Better Auth configured to issue JWT tokens for user signup/signin.
Language: TypeScript for all frontend code; Python for backend.

## Authentication Implementation

Use Better Auth for user signup and signin with JWT plugin enabled. Frontend must attach JWT token to every API request in the Authorization header (Bearer <token>). Backend adds middleware to verify JWT signature using BETTER_AUTH_SECRET environment variable. Extract user ID from verified token and enforce it matches the {user_id} in API URLs. All endpoints require valid JWT; return 401 Unauthorized if missing or invalid. Tokens expire after 7 days with stateless authentication.

## API Design Standards

All endpoints are prefixed with /api/{user_id}/ and filtered by authenticated user ID. Task ownership is enforced on every operation. Required endpoints:
- GET /api/{user_id}/tasks: List all tasks for the user
- POST /api/{user_id}/tasks: Create a new task
- GET /api/{user_id}/tasks/{id}: Get details of a specific task
- PUT /api/{user_id}/tasks/{id}: Update a task
- DELETE /api/{user_id}/tasks/{id}: Delete a task
- PATCH /api/{user_id}/tasks/{id}/complete: Toggle task completion status

## Data Management

Database schema includes Users (id, email, etc.) and Tasks (id, user_id, title, description, completed, priority, tags, due_date, recurring_interval, etc.) tables with proper foreign key constraints. All data operations must be filtered to the authenticated user's tasks only (user isolation). Implement proper error handling for database operations.

## UI/UX Principles

Implement responsive, mobile-first interface with glassmorphism (translucent, blurred backgrounds) + gradient design. Include dark/light mode toggle with local storage persistence. Ensure lightning-fast loading (<1.5s FCP) through Next.js optimization features. Maintain 100% accessibility with ARIA attributes, keyboard navigation, and semantic HTML. Use shadcn/ui components consistently.

## Testing and Quality Standards

Include basic unit tests for key components and endpoints. Implement end-to-end functionality ensuring frontend connects to backend via API with proper authentication. Ensure graceful error handling, loading states, and validation. Maintain performance standards with optimized code splitting and server-side rendering.

## Development Workflow

Apply Claude Code + Spec-Kit Plus for spec generation, code writing, testing, and refinement across all features. Follow a monorepo structure with separate frontend and backend folders. Implement error handling with graceful errors, loading states, and validation. Ensure all changes pass through proper review and testing processes.

## Governance

This constitution supersedes all other development practices for the Todo App project. All code must comply with these principles before acceptance. Amendments require explicit documentation, approval from project maintainers, and migration plan for existing code. All PRs and reviews must verify compliance with these principles. Complexity must be justified with clear benefits to the project.

**Version**: 1.0.0 | **Ratified**: 2026-01-01 | **Last Amended**: 2026-01-01