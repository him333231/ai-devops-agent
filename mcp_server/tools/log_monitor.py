import os
import json
from datetime import datetime

# Tracks the last read byte position of the log file to prevent duplicates
STATE_FILE = ".log_monitor_state.json"

def monitor_logs(log_file_path: str) -> dict:
    """Reads log files, detects new errors, and prevents duplicate processing."""
    if not os.path.exists(log_file_path):
        return {"error_found": False, "message": "Log file not found."}

    last_position = 0
    if os.path.exists(STATE_FILE):
        with open(STATE_FILE, "r") as f:
            last_position = json.load(f).get(log_file_path, 0)

    error_detected = False
    error_message = ""
    timestamp = datetime.now().isoformat()

    with open(log_file_path, "r") as f:
        f.seek(last_position)
        new_logs = f.readlines()
        
        # Save new position immediately
        new_position = f.tell()
        with open(STATE_FILE, "w") as sf:
            json.dump({log_file_path: new_position}, sf)

        for line in new_logs:
            # Simple error detection logic (can be expanded with regex)
            if "ERROR" in line or "Exception" in line or "Traceback" in line:
                error_detected = True
                error_message += line

    if error_detected:
        return {
            "error_found": True,
            "error_message": error_message.strip(),
            "timestamp": timestamp
        }
    
    return {"error_found": False}