# thermus/src/log_loader/log_file_loader.py

import time
import os
import re

"""
loads log file as list of lines with basic diagnostics
"""

def load_log_file(filepath: str) -> list[str]:
    if not os.path.exists(filepath):
        print(f"[load_log_file] File does not exist: {filepath}")
        return []

    try:
        file_size = os.path.getsize(filepath)
        print(f"[load_log_file] File size: {file_size} bytes")

        start_time = time.time()
        with open(filepath, "r", encoding="utf-8", errors="ignore") as file:
            lines = file.readlines()

        elapsed_time = time.time() - start_time
        print(f"[load_log_file] Loaded {len(lines)} lines in {elapsed_time:.2f} seconds")
        return lines

    except Exception as e:
        print(f"[load_log_file] Error loading file: {e}")
        return []

def extract_dump_timestamp(log_lines: list[str]) -> str | None:
    for line in log_lines:
        match = re.match(r"== dumpstate: (\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2})", line.strip())
        if match:
            return match.group(1)
    return None
