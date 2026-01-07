# Actionable Tasks: Phase I - In-Memory Todo Python Console App

This document breaks down the implementation plan into discrete, actionable tasks.

---

### Task 1: Set Up Project Directory Structure

-   **Title:** Set Up Project Directory Structure
-   **Purpose:** To create the necessary folders and empty files for the project, establishing the foundational structure of the application.
-   **Expected Outcome:** A `src` directory exists, containing three empty files: `main.py`, `service.py`, and `model.py`.

---

### Task 2: Define the `TodoItem` Data Model

-   **Title:** Define the `TodoItem` Data Model
-   **Purpose:** To create the data structure that will represent a single to-do item within the application.
-   **Expected Outcome:** The file `src/model.py` contains a Python class named `TodoItem` with the specified attributes (`id`, `description`, `status`) and status constants.

---

### Task 3: Initialize the `TodoService` Class

-   **Title:** Initialize the `TodoService` Class
-   **Purpose:** To create the service layer class that will manage the application's core logic and data.
-   **Expected Outcome:** The file `src/service.py` contains a class named `TodoService` with an `__init__` method that sets up an in-memory list for todos and an ID counter.

---

### Task 4: Implement "Add Todo" Functionality

-   **Title:** Implement "Add Todo" Functionality
-   **Purpose:** To enable the creation and storage of new to-do items.
-   **Expected Outcome:** The `TodoService` class has a method `add_todo(description)` that creates a `TodoItem`, assigns it a new sequential ID, and adds it to the internal list.

---

### Task 5: Implement "View Todos" Functionality

-   **Title:** Implement "View Todos" Functionality
-   **Purpose:** To allow users to see all the to-do items they have created.
-   **Expected Outcome:** The `TodoService` class has a method `view_todos()` that returns the entire list of `TodoItem` objects.

---

### Task 6: Implement "Update Todo" Functionality

-   **Title:** Implement "Update Todo" Functionality
-   **Purpose:** To allow users to change the description of an existing to-do item.
-   **Expected Outcome:** The `TodoService` class has a method `update_todo(task_id, new_description)` that finds the corresponding task and updates its description. It should handle cases where the task is not found.

---

### Task 7: Implement "Delete Todo" Functionality

-   **Title:** Implement "Delete Todo" Functionality
-   **Purpose:** To allow users to remove a to-do item from their list.
-   **Expected Outcome:** The `TodoService` class has a method `delete_todo(task_id)` that finds and removes the corresponding task from the internal list. It should handle cases where the task is not found.

---

### Task 8: Implement "Mark as Complete" Functionality

-   **Title:** Implement "Mark as Complete" Functionality
-   **Purpose:** To allow users to mark a to-do item as completed.
-   **Expected Outcome:** The `TodoService` class has a method `complete_todo(task_id)` that finds the corresponding task and changes its status to "Complete". It should handle cases where the task is not found.

---

### Task 9: Build the Main Application Loop

-   **Title:** Build the Main Application Loop
-   **Purpose:** To create the user-facing part of the application that reads and processes commands.
-   **Expected Outcome:** The file `src/main.py` has a `while` loop that continuously prompts the user for input and can exit gracefully using `exit` or `quit`.

---

### Task 10: Implement Command Parsing and Delegation

-   **Title:** Implement Command Parsing and Delegation
-   **Purpose:** To interpret user input and call the correct service layer functions.
-   **Expected Outcome:** The loop in `src/main.py` can parse commands (`add`, `view`, etc.) and their arguments from the user's input string and call the corresponding methods on an instance of `TodoService`.

---

### Task 11: Integrate Service Layer with CLI and Handle Feedback

-   **Title:** Integrate Service Layer with CLI and Handle Feedback
-   **Purpose:** To connect the user interface with the business logic, displaying results and errors to the user.
-   **Expected Outcome:** `src/main.py` correctly formats and prints the data returned by the `TodoService`. It also catches exceptions (e.g., for a task not found) and prints user-friendly error messages as specified in `spec.md`.

---
