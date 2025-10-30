#!/bin/bash
# Example usage of envman

# Install dependencies
echo "Installing dependencies..."
pip install textual

# Example 1: Scan current directory
echo -e "\n=== Scanning current directory ==="
python envman.py

# Example 2: Scan specific project directory
echo -e "\n=== Scanning specific directory ==="
python envman.py ~/projects

# Example 3: Scan parent directory of all your code
echo -e "\n=== Scanning all projects ==="
python envman.py ~/code

# The TUI will open and you can:
# - Press 1-9 to edit a file
# - Edit values in the input fields
# - Press "Save" to save changes
# - Press "Add Variable" to add new ones
# - Press ESC to go back
# - Press Q to quit
