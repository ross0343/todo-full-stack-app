---
description: "Task list for Full-Stack Todo Application implementation"
---

# Tasks: Full-Stack Todo Application

**Input**: Design documents from `/specs/1-fullstack-todo-app/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: The examples below include test tasks. Tests are OPTIONAL - only include them if explicitly requested in the feature specification.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Web app**: `backend/src/`, `frontend/src/`
- Paths shown below follow the web app structure from plan.md

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [ ] T001 Create project structure with /frontend and /backend directories
- [x] T002 [P] Initialize Next.js frontend with TypeScript in frontend/
- [x] T003 [P] Initialize FastAPI backend with Poetry in backend/
- [x] T004 [P] Configure .gitignore for both frontend and backend
- [x] T005 Install shadcn/ui and Tailwind CSS in frontend/
- [x] T006 Install FastAPI, SQLModel, pydantic, pyjwt in backend/
- [x] T007 Set up environment variables configuration in both projects

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [x] T008 Set up Neon Database connection in backend/src/database/database.py
- [x] T009 [P] Define User and Task models in backend/src/models/
- [x] T010 [P] Configure Better Auth with JWT plugin in backend/
- [x] T011 Create JWT middleware for authentication in backend/src/middleware/
- [x] T012 Create API base structure with proper routing in backend/src/api/
- [x] T013 Set up error handling and logging infrastructure in backend/src/utils/
- [x] T014 Create API client with JWT interceptors in frontend/src/lib/api.ts

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Create and Manage Personal Tasks (Priority: P1) 🎯 MVP

**Goal**: Enable users to create, view, update, and delete their personal tasks with secure authentication

**Independent Test**: User can create an account, log in, create tasks, view them in a list, update details, mark as complete, and delete tasks

### Implementation for User Story 1

- [x] T015 [P] [US1] Create User authentication endpoints in backend/src/api/auth_router.py
- [x] T016 [P] [US1] Create Task CRUD endpoints in backend/src/api/task_router.py
- [x] T017 [US1] Implement Task service with CRUD operations in backend/src/services/task_service.py
- [x] T018 [US1] Implement authentication service in backend/src/services/auth_service.py
- [x] T019 [US1] Create signup and login pages in frontend/src/app/(auth)/
- [x] T020 [US1] Create dashboard layout in frontend/src/app/dashboard/layout.tsx
- [x] T021 [US1] Create task list component using shadcn/ui in frontend/src/components/task/
- [x] T022 [US1] Create task form modal component in frontend/src/components/task/
- [x] T023 [US1] Implement task CRUD functionality in frontend with API calls
- [x] T024 [US1] Add complete/incomplete toggle functionality for tasks
- [ ] T025 [US1] Implement user session management with JWT tokens

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - Organize and Filter Tasks (Priority: P2)

**Goal**: Enable users to organize tasks by priority levels, tags, and due dates, with search and filter capabilities

**Independent Test**: User can create tasks with different priorities, tags, and due dates, then use search and filter functions to find specific tasks

### Implementation for User Story 2

- [ ] T026 [P] [US2] Extend Task model to include priority, tags, and due_date fields
- [ ] T027 [US2] Update Task service to handle priority, tags, and due_date operations
- [ ] T028 [US2] Enhance GET /api/{user_id}/tasks with filter, search, and sort parameters
- [ ] T029 [US2] Create priority and tags selection components in frontend/src/components/task/
- [ ] T030 [US2] Implement search and filter functionality in frontend task list
- [ ] T031 [US2] Add date picker component for due dates using shadcn/ui
- [ ] T032 [US2] Implement sorting functionality in frontend task list
- [ ] T033 [US2] Add advanced filtering UI controls to task list

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - Recurring and Time-Sensitive Tasks (Priority: P3)

**Goal**: Enable users to create recurring tasks that automatically generate new instances when completed, and set due date reminders

**Independent Test**: User can create a recurring task, mark it as complete, and verify a new instance is created; user can set due dates and receive notification reminders

### Implementation for User Story 3

- [ ] T034 [P] [US3] Extend Task model to include recurring_interval field
- [ ] T035 [US3] Update PATCH /api/{user_id}/tasks/{id}/complete to handle recurring logic
- [ ] T036 [US3] Implement recurring task creation service in backend/src/services/task_service.py
- [ ] T037 [US3] Add recurring interval selection to task form component
- [ ] T038 [US3] Implement browser notification system for due date reminders
- [ ] T039 [US3] Create notification scheduling service in frontend/src/services/
- [ ] T040 [US3] Add notification permission request and handling
- [ ] T041 [US3] Integrate recurring task functionality in frontend task operations

**Checkpoint**: All user stories should now be independently functional

---

## Phase 6: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [ ] T042 [P] Implement dark/light theme toggle with next-themes in frontend/src/components/theme/
- [ ] T043 [P] Apply glassmorphism and gradient design with Tailwind in frontend components
- [ ] T044 Add accessibility features (ARIA labels, keyboard navigation) to all components
- [ ] T045 Implement responsive design for mobile-first experience
- [ ] T046 Add loading states and error handling throughout the application
- [ ] T047 Create comprehensive documentation in docs/
- [ ] T048 Run performance audits to ensure <1.5s FCP
- [ ] T049 Run accessibility audits and fix issues
- [ ] T050 Deploy to Vercel with proper environment configuration

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3+)**: All depend on Foundational phase completion
  - User stories can then proceed in parallel (if staffed)
  - Or sequentially in priority order (P1 → P2 → P3)
- **Polish (Final Phase)**: Depends on all desired user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P2)**: Can start after Foundational (Phase 2) - May integrate with US1 but should be independently testable
- **User Story 3 (P3)**: Can start after Foundational (Phase 2) - May integrate with US1/US2 but should be independently testable

### Within Each User Story

- Core implementation before integration
- Story complete before moving to next priority

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel
- All Foundational tasks marked [P] can run in parallel (within Phase 2)
- Once Foundational phase completes, all user stories can start in parallel (if team capacity allows)
- All models within a story marked [P] can run in parallel
- Different user stories can be worked on in parallel by different team members

---

## Parallel Example: User Story 1

```bash
# Launch all components for User Story 1 together:
Task: "Create User authentication endpoints in backend/src/api/auth_router.py"
Task: "Create Task CRUD endpoints in backend/src/api/task_router.py"
Task: "Create signup and login pages in frontend/src/app/(auth)/"
Task: "Create task list component using shadcn/ui in frontend/src/components/task/"
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3. Complete Phase 3: User Story 1
4. **STOP and VALIDATE**: Test User Story 1 independently
5. Deploy/demo if ready

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add User Story 1 → Test independently → Deploy/Demo (MVP!)
3. Add User Story 2 → Test independently → Deploy/Demo
4. Add User Story 3 → Test independently → Deploy/Demo
5. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: User Story 1
   - Developer B: User Story 2
   - Developer C: User Story 3
3. Stories complete and integrate independently

---

## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Verify functionality works after each task or logical group
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence