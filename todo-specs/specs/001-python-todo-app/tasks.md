# Tasks: In-Memory Python Console Todo Application

**Input**: Design documents from `specs/001-python-todo-app/`
**Prerequisites**: `plan.md`, `spec.md`, `data-model.md`, `quickstart.md`

## Phase 1: Setup

- [X] T001 Create the project structure defined in `plan.md`.
- [X] T002 Initialize a Python virtual environment using `uv`.

## Phase 2: Foundational

- [X] T003 [P] Define the `Task` data class in `src/models.py` as specified in `data-model.md`.
- [X] T004 Implement the `TaskService` class in `src/services.py` with an in-memory dictionary to store tasks.

## Phase 3: User Story 1 - Manage Tasks

**Goal**: As a user, I want to add, view, and delete my tasks so that I can keep track of my to-do items.
**Independent Test**: A user can add a task, see it in the list, and then delete it. The list should be updated correctly at each step.

### Implementation for User Story 1

- [X] T005 [US1] Implement the `add_task` method in the `TaskService` class in `src/services.py`.
- [X] T006 [US1] Implement the `get_all_tasks` method in the `TaskService` class in `src/services.py`.
- [X] T007 [US1] Implement the `delete_task` method in the `TaskService` class in `src/services.py`.
- [X] T008 [US1] Create the initial CLI menu in `src/main.py` to call the `add_task`, `get_all_tasks`, and `delete_task` service methods.

## Phase 4: User Story 2 - Modify Tasks

**Goal**: As a user, I want to update the details of a task and mark it as complete so that I can refine my tasks and track my progress.
**Independent Test**: A user can update the title of a task and see the change reflected in the task list. A user can toggle the completion status of a task and see the status change in the list.

### Implementation for User Story 2

- [X] T009 [US2] Implement the `update_task` method in the `TaskService` class in `src/services.py`.
- [X] T010 [US2] Implement the `toggle_task_completion` method in the `TaskService` class in `src/services.py`.
- [X] T011 [US2] Add options to the CLI menu in `src/main.py` to call the `update_task` and `toggle_task_completion` service methods.

## Phase 5: Polish & Cross-Cutting Concerns

- [X] T012 Implement user-friendly error handling in `src/main.py` for invalid input and non-existent task IDs.
- [X] T013 [P] Write unit tests for the `TaskService` class in `tests/test_services.py`.
- [X] T014 Refine the display format of tasks in the CLI in `src/main.py`.

## Dependencies & Execution Order

- **Phase 1 & 2** must be completed before any user story implementation.
- **User Story 1 (Phase 3)** can be implemented and tested independently.
- **User Story 2 (Phase 4)** depends on the completion of Phase 2.
- **Phase 5** can be worked on after all user stories are complete.
