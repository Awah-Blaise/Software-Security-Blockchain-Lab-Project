#!/usr/bin/env python3
"""Execute all requested commands for blockchain lab testing."""
import subprocess
import os
import sys

os.chdir('C:\\Users\\HP\\Desktop\\blockchain_lab')

def run_command(cmd_list, cmd_name, timeout=120):
    """Run a command and print results."""
    print(f'\n{"="*60}')
    print(f'Command: {cmd_name}')
    print(f'{"="*60}')
    try:
        result = subprocess.run(cmd_list, capture_output=True, text=True, timeout=timeout)
        print(result.stdout)
        if result.stderr:
            print('STDERR:', result.stderr)
        print(f'Return code: {result.returncode}')
        return result.returncode
    except subprocess.TimeoutExpired:
        print(f'TIMEOUT after {timeout} seconds')
        return -1
    except Exception as e:
        print(f'ERROR: {e}')
        return -2

# Define commands
npx = 'C:\\Program Files\\nodejs\\npx.cmd'
slither = 'C:\\Users\\HP\\Desktop\\blockchain_lab\\.venv\\Scripts\\slither'

commands = [
    (['npx', 'hardhat', 'compile'], 'npx hardhat compile', 120),
    (['npx', 'hardhat', 'test'], 'npx hardhat test', 120),
    ([slither, '.'], 'slither .', 120),
]

# Run commands
for cmd_list, name, timeout in commands:
    # Replace npx with full path
    if cmd_list[0] == 'npx':
        cmd_list[0] = npx
    
    run_command(cmd_list, name, timeout)

print(f'\n{"="*60}')
print('All commands completed')
print(f'{"="*60}')
