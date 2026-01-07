# src/main.py

from .cli import TodoCLI

def main():
    """Main entry point for the application."""
    cli_app = TodoCLI()
    cli_app.run()

if __name__ == "__main__":
    main()
