  # Specification: Phase I - In-Memory Todo Python Console App

## 1. Objective

To create a simple, command-line interface (CLI) application for managing a list of to-do items. The application will be written in Python and will store all data in memory, meaning the to-do list will be reset every time the application is closed and reopened.

## 2. Features

### 2.1. Add a To-do Item

-   **Description:** Users can add a new task to their to-do list.
-   **Command:** `add <"task description">`
-   **Details:**
    -   Each new task is assigned a unique, sequential ID.
    -   The task description is provided as a string.
    -   New tasks are added with a status of "Pending".

### 2.2. View To-do Items

-   **Description:** Users can view all existing to-do items.
-   **Command:** `view`
-   **Details:**
    -   Displays a list of all tasks with their ID, description, and status.
    -   If no tasks exist, a message "No to-do items found." will be displayed.

### 2.3. Update a To-do Item

-   **Description:** Users can modify the description of an existing task.
-   **Command:** `update <task_id> <"new task description">`
-   **Details:**
    -   The user must specify the ID of the task to update.
    -   If the task ID does not exist, an error message "Task not found." will be displayed.

### 2.4. Delete a To-do Item

-   **Description:** Users can remove a task from the to-do list.
-   **Command:** `delete <task_id>`
-   **Details:**
    -   The user must specify the ID of the task to delete.
    -   If the task ID does not exist, an error message "Task not found." will be displayed.

### 2.5. Mark a To-do Item as Complete

-   **Description:** Users can change the status of a task to "Complete".
-   **Command:** `complete <task_id>`
-   **Details:**
    -   The user must specify the ID of the task to mark as complete.
    -   If the task ID does not exist, an error message "Task not found." will be displayed.

## 3. Data Model

The application will use a simple `TodoItem` class or dictionary to represent each task.

-   **TodoItem:**
    -   `id`: `int` (Unique identifier, e.g., 1, 2, 3...)
    -   `description`: `str` (The content of the task)
    -   `status`: `str` (Enum: "Pending", "Complete")

All `TodoItem` objects will be stored in a single list in memory.

## 4. CLI Behavior

-   The application will run in a loop, continuously prompting the user for a command.
-   The prompt will be `> `.
-   The application will parse the command and its arguments to perform the requested action.
-   Commands are case-insensitive.
-   The application will provide feedback to the user after each command (e.g., "Task added.", "Task updated.").
-   To exit the application, the user can type `exit` or `quit`.

## 5. Non-Functional Requirements

-   **Platform:** The application must be runnable on any system with Python 3.x installed.
-   **Dependencies:** No external libraries are required.
-   **Performance:** All operations should be instantaneous as data is handled in-memory.
-   **Data Persistence:** None. The to-do list is ephemeral and will be lost when the application closes.
-   **Error Handling:** The application should gracefully handle invalid commands and non-existent task IDs by displaying user-friendly error messages.
