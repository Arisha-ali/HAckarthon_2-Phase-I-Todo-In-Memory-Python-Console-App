# Implementation Plan: Phase I - In-Memory Todo Python Console App

This plan outlines the architecture and implementation steps for the Python console-based to-do application, as defined in `spec.md`.

## 1. Architecture

The application will follow a simple, three-layer architecture to ensure separation of concerns, even for a small project. All components will be part of a single Python application.

-   **`main.py` (Presentation/CLI Layer):**
    -   **Responsibility:** Handles all user interaction, including reading commands, parsing input, and displaying output/errors to the console.
    -   **Interaction:** It will be the main entry point of the application. It will delegate all business logic to the Service Layer.

-   **`service.py` (Service/Business Logic Layer):**
    -   **Responsibility:** Contains the core application logic. It manages the lifecycle of to-do items (creation, update, deletion, etc.) and orchestrates operations on the data model. It ensures that business rules (like assigning sequential IDs) are followed.
    -   **Interaction:** It will be instantiated and used by the CLI layer. It operates on the data model and does not interact directly with the user.

-   **`model.py` (Data Model Layer):**
    -   **Responsibility:** Defines the data structure for a `TodoItem`. This will be a simple Python class or dataclass to hold the `id`, `description`, and `status` of a to-do item.
    -   **Interaction:** `TodoItem` objects will be created by the Service Layer and stored in an in-memory list within the Service Layer instance.

## 2. Implementation Steps

The implementation will be broken down into the following sequential steps:

1.  **Step 1: Project Setup**
    -   Create a `src/` directory for the Python source code.
    -   Create the initial empty files: `src/main.py`, `src/service.py`, `src/model.py`.

2.  **Step 2: Implement the Data Model**
    -   In `src/model.py`, define the `TodoItem` class with attributes: `id` (int), `description` (str), and `status` (str).
    -   Define the status constants/enum ("Pending", "Complete").

3.  **Step 3: Implement the Service Layer**
    -   In `src/service.py`, create a `TodoService` class.
    -   Initialize the class with an empty list to store `TodoItem` objects and a counter for the next available ID.
    -   Implement the `add_todo` method to create a new `TodoItem` and add it to the list.
    -   Implement the `view_todos` method to return the current list of items.
    -   Implement helper methods `_find_todo_by_id` to locate a task.
    -   Implement the `update_todo` method to modify the description of a specific `TodoItem`.
    -   Implement the `delete_todo` method to remove a `TodoItem` from the list.
    -   Implement the `complete_todo` method to change a `TodoItem`'s status to "Complete".
    -   Ensure methods handle cases where a task ID is not found and raise appropriate exceptions.

4.  **Step 4: Implement the CLI Presentation Layer**
    -   In `src/main.py`, create the main application loop (`while True`).
    -   Display the `> ` prompt and read user input.
    -   Parse the input string to separate the command and its arguments. Handle quoted strings for task descriptions.
    -   Instantiate the `TodoService`.
    -   Implement a command-handling structure (e.g., if/elif/else or a dictionary mapping commands to functions).
    -   Call the appropriate `TodoService` methods based on the parsed command.
    -   Catch exceptions from the service layer (e.g., "Task not found") and display user-friendly error messages.
    -   Format and print the results from the service layer to the console (e.g., the list of tasks from `view_todos`).
    -   Implement the `exit`/`quit` command to break the loop and terminate the application.

5.  **Step 5: Final Review and Refinement**
    -   Manually test all commands as specified in `spec.md`.
    -   Ensure all error messages and feedback messages are implemented correctly.
    -   Add comments where necessary to clarify logic.
    -   Ensure the application runs without any external dependencies.
