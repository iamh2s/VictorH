# utils/process.py

import psutil

def kill_process(name):
    """Kill process by name."""
    for proc in psutil.process_iter(['pid', 'name']):
        if proc.info['name'] and name.lower() in proc.info['name'].lower():
            proc.kill()
            return True
    return False
