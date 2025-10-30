#!/usr/bin/env python3
"""Environment Variable Manager - Day 3 of 30 for 30"""

from pathlib import Path
from typing import Dict, List, Optional
from dataclasses import dataclass

from textual.app import App, ComposeResult
from textual.containers import Container, Vertical, Horizontal
from textual.widgets import Header, Footer, Static, Button, Input, Label, Tree
from textual.screen import Screen
from textual.binding import Binding


@dataclass
class EnvFile:
    path: Path
    variables: Dict[str, str]
    
    def load(self):
        self.variables = {}
        if not self.path.exists():
            return
        
        with open(self.path, 'r') as f:
            for line_num, line in enumerate(f, 1):
                line = line.strip()
                
                # Skip empty lines and comments
                if not line or line.startswith('#'):
                    continue
                
                # Parse key=value
                if '=' in line:
                    key, value = line.split('=', 1)
                    key = key.strip()
                    value = value.strip()
                    
                    # Remove quotes if present
                    if value.startswith('"') and value.endswith('"'):
                        value = value[1:-1]
                    elif value.startswith("'") and value.endswith("'"):
                        value = value[1:-1]
                    
                    self.variables[key] = value
    
    def save(self):
        """Save variables back to the .env file"""
        with open(self.path, 'w') as f:
            for key, value in sorted(self.variables.items()):
                # Add quotes if value contains spaces
                if ' ' in value:
                    f.write(f'{key}="{value}"\n')
                else:
                    f.write(f'{key}={value}\n')


class EnvScanner:
    """Scans directories for .env files"""
    
    @staticmethod
    def find_env_files(root_dir: Path, max_depth: int = 3) -> List[EnvFile]:
        """Find all .env files in directory tree"""
        env_files = []
        
        def scan_dir(path: Path, depth: int):
            if depth > max_depth:
                return
            
            try:
                for item in path.iterdir():
                    if item.is_file() and item.name == '.env':
                        env_file = EnvFile(path=item, variables={})
                        env_file.load()
                        env_files.append(env_file)
                    elif item.is_dir() and not item.name.startswith('.'):
                        scan_dir(item, depth + 1)
            except PermissionError:
                pass  # Skip directories we can't access
        
        scan_dir(root_dir, 0)
        return env_files


class EditScreen(Screen):
    """Screen for editing a specific .env file"""
    
    BINDINGS = [
        Binding("escape", "app.pop_screen", "Back"),
    ]
    
    def __init__(self, env_file: EnvFile):
        super().__init__()
        self.env_file = env_file
        self.inputs: Dict[str, Input] = {}
    
    def compose(self) -> ComposeResult:
        yield Header()
        
        with Container(id="edit-container"):
            yield Label(f"Editing: {self.env_file.path}", id="file-path")
            
            with Vertical(id="variables"):
                for key, value in sorted(self.env_file.variables.items()):
                    with Horizontal(classes="var-row"):
                        yield Label(f"{key}:", classes="var-key")
                        input_widget = Input(value=value, placeholder=key, classes="var-value", name=key)
                        self.inputs[key] = input_widget
                        yield input_widget
            
            with Horizontal(id="button-row"):
                yield Button("Save", variant="success", id="save-btn")
                yield Button("Add Variable", variant="primary", id="add-btn")
                yield Button("Cancel", variant="default", id="cancel-btn")
        
        yield Footer()
    
    def on_button_pressed(self, event: Button.Pressed) -> None:
        if event.button.id == "save-btn":
            self.save_changes()
        elif event.button.id == "cancel-btn":
            self.app.pop_screen()
        elif event.button.id == "add-btn":
            self.app.push_screen(AddVariableScreen(self.env_file))
    
    def save_changes(self):
        """Save all changes to the .env file"""
        for key, input_widget in self.inputs.items():
            self.env_file.variables[key] = input_widget.value
        
        self.env_file.save()
        self.app.pop_screen()


class AddVariableScreen(Screen):
    """Screen for adding a new variable"""
    
    BINDINGS = [
        Binding("escape", "app.pop_screen", "Cancel"),
    ]
    
    def __init__(self, env_file: EnvFile):
        super().__init__()
        self.env_file = env_file
    
    def compose(self) -> ComposeResult:
        yield Header()
        
        with Container(id="add-container"):
            yield Label("Add New Variable", id="add-title")
            yield Label("Variable Name:")
            yield Input(placeholder="MY_VAR", id="var-name")
            yield Label("Variable Value:")
            yield Input(placeholder="value", id="var-value")
            
            with Horizontal(id="button-row"):
                yield Button("Add", variant="success", id="add-submit")
                yield Button("Cancel", variant="default", id="add-cancel")
        
        yield Footer()
    
    def on_button_pressed(self, event: Button.Pressed) -> None:
        if event.button.id == "add-submit":
            name_input = self.query_one("#var-name", Input)
            value_input = self.query_one("#var-value", Input)
            
            key = name_input.value.strip()
            value = value_input.value.strip()
            
            if key:
                self.env_file.variables[key] = value
                self.env_file.save()
                self.app.pop_screen()
                self.app.pop_screen()  # Go back to main screen
        elif event.button.id == "add-cancel":
            self.app.pop_screen()


class EnvManagerApp(App):
    """Main application for managing environment variables"""
    
    CSS = """
    #file-list {
        height: 100%;
        border: solid green;
        padding: 1;
    }
    
    #edit-container, #add-container {
        padding: 2;
        height: 100%;
    }
    
    #file-path, #add-title {
        color: $accent;
        text-style: bold;
        margin-bottom: 1;
    }
    
    .var-row {
        height: auto;
        margin-bottom: 1;
    }
    
    .var-key {
        width: 30;
        content-align: right middle;
        color: $success;
        text-style: bold;
    }
    
    .var-value {
        width: 1fr;
    }
    
    #variables {
        height: 1fr;
        overflow-y: auto;
    }
    
    #button-row {
        height: auto;
        dock: bottom;
        padding-top: 1;
    }
    
    Button {
        margin-right: 2;
    }
    """
    
    BINDINGS = [
        Binding("q", "quit", "Quit"),
    ]
    
    def __init__(self, scan_dir: Path):
        super().__init__()
        self.scan_dir = scan_dir
        self.env_files: List[EnvFile] = []
    
    def compose(self) -> ComposeResult:
        yield Header()
        yield Container(
            Static(f"Scanning {self.scan_dir} for .env files...", id="file-list"),
        )
        yield Footer()
    
    def on_mount(self) -> None:
        """Load .env files when app starts"""
        self.load_env_files()
    
    def load_env_files(self):
        """Scan for and load all .env files"""
        scanner = EnvScanner()
        self.env_files = scanner.find_env_files(self.scan_dir)
        
        # Update the display
        file_list = self.query_one("#file-list", Static)
        
        if not self.env_files:
            file_list.update("No .env files found!")
        else:
            content = f"Found {len(self.env_files)} .env file(s):\n\n"
            for i, env_file in enumerate(self.env_files, 1):
                var_count = len(env_file.variables)
                content += f"{i}. {env_file.path}\n"
                content += f"   ({var_count} variable{'s' if var_count != 1 else ''})\n\n"
            
            content += "\nPress 1-9 to edit a file, or 'q' to quit"
            file_list.update(content)
    
    def on_key(self, event) -> None:
        """Handle number key presses to open files"""
        if event.character and event.character.isdigit():
            index = int(event.character) - 1
            if 0 <= index < len(self.env_files):
                self.push_screen(EditScreen(self.env_files[index]))


def main():
    """Entry point for the application"""
    import sys
    
    # Default to current directory or take from command line
    scan_dir = Path(sys.argv[1]) if len(sys.argv) > 1 else Path.cwd()
    
    if not scan_dir.exists():
        print(f"Error: Directory {scan_dir} does not exist")
        sys.exit(1)
    
    app = EnvManagerApp(scan_dir)
    app.run()


if __name__ == "__main__":
    main()
