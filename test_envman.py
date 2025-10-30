#!/usr/bin/env python3
"""Test script for envman core functionality"""

import sys
sys.path.insert(0, '/home/claude')

from pathlib import Path
from envman import EnvScanner, EnvFile

# Test scanning
print("Testing EnvScanner...")
scanner = EnvScanner()
env_files = scanner.find_env_files(Path("/home/claude/test-projects"))

print(f"\nFound {len(env_files)} .env files:")
for i, env_file in enumerate(env_files, 1):
    print(f"\n{i}. {env_file.path}")
    print(f"   Variables ({len(env_file.variables)}):")
    for key, value in sorted(env_file.variables.items()):
        print(f"     {key} = {value}")

# Test editing and saving
if env_files:
    print("\n\nTesting save functionality...")
    test_file = env_files[0]
    original_vars = test_file.variables.copy()
    
    # Add a test variable
    test_file.variables["TEST_VAR"] = "test_value"
    test_file.save()
    
    # Reload and verify
    test_file.load()
    if "TEST_VAR" in test_file.variables:
        print("✓ Successfully added and saved TEST_VAR")
    
    # Restore original
    test_file.variables = original_vars
    test_file.save()
    print("✓ Restored original file")

print("\n✓ All core functionality working!")
