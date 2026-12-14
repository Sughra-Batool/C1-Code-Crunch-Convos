"""exercise-01-hello-world.py — first program, first run.

Prints a greeting, the author's name, and the running Python version.
"""
import sys

def main() -> None:
    """print the three lines describe in the docstring Module"""
    print("Hello, Code Crunch.")
    print("My name is Sughra Batool.")
    print(f"Running python {sys.version_info.major}.{sys.version_info.minor}")
    print(f"Running python {sys.executable}")
    print(f"Running python {sys.platform}")
if __name__ == '__main__':
    main()