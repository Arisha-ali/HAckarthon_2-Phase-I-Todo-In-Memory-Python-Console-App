# src/cli.py

import shlex
from .logic import TodoLogic, TaskNotFoundError

class TodoCLI:
    """Handles the command-line interface for the to-do application."""

    def __init__(self):
        self._logic = TodoLogic()

    def _print_item(self, item):
        print(f"  [{item.id}] {item.description} - {item.status}")

    def _handle_command(self, command_str: str):
        """Parses and executes a single command."""
        try:
            parts = shlex.split(command_str)
            if not parts:
                return True
            command = parts[0].lower()
            args = parts[1:]

            if command == "add":
                if len(args) == 1:
                    item = self._logic.add_todo(args[0])
                    print(f"Task added: [{item.id}] {item.description}")
                else:
                    print("Usage: add <\"description\">")
            
            elif command == "view":
                items = self._logic.view_todos()
                if not items:
                    print("No to-do items found.")
                else:
                    print("To-do List:")
                    for item in items:
                        self._print_item(item)

            elif command == "update":
                if len(args) == 2:
                    try:
                        task_id = int(args[0])
                        self._logic.update_todo(task_id, args[1])
                        print(f"Task {task_id} updated.")
                    except ValueError:
                        print("Error: Task ID must be a number.")
                else:
                    print("Usage: update <task_id> <\"new description\">")

            elif command == "delete":
                if len(args) == 1:
                    try:
                        task_id = int(args[0])
                        self._logic.delete_todo(task_id)
                        print(f"Task {task_id} deleted.")
                    except ValueError:
                        print("Error: Task ID must be a number.")
                else:
                    print("Usage: delete <task_id>")
            
            elif command == "complete":
                if len(args) == 1:
                    try:
                        task_id = int(args[0])
                        self._logic.complete_todo(task_id)
                        print(f"Task {task_id} marked as complete.")
                    except ValueError:
                        print("Error: Task ID must be a number.")
                else:
                    print("Usage: complete <task_id>")
            
            elif command in ["exit", "quit"]:
                return False # Signal to stop the loop

            else:
                print(f"Unknown command: '{command}'")

        except TaskNotFoundError as e:
            print(f"Error: {e}")
        except Exception as e:
            print(f"An unexpected error occurred: {e}")
        
        return True # Signal to continue the loop

    def run(self):
        """Runs the main CLI loop."""
        print("--- In-Memory Todo App ---")
        print("Commands: add, view, update, delete, complete, exit")
        
        running = True
        while running:
            try:
                command_str = input("> ")
                running = self._handle_command(command_str)
            except (EOFError, KeyboardInterrupt):
                # Handle Ctrl+D (EOF) or Ctrl+C (Interrupt) gracefully
                running = False
        
        print("Exiting To-do App.")
