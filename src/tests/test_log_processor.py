# thermus/src/tests/test_log_processor.py

import os
import sys

# add the root of the project to sys.path to allow absolute imports
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..")))

from src.log_loader.log_processor import process_log

"""
manual test for rf001 that requests a log path and runs full processing
"""

def test_log_processor_interactive():
    print("\nEnter the full path to the log file:")
    log_path = input("> ").strip()

    if not os.path.exists(log_path):
        print("Log file not found. Aborting.")
        return

    print("\nProcessing log...\n")

    try:
        result = process_log(log_path)
    except Exception as e:
        print(f"Processing failed: {e}")
        return

    print("Log processed successfully.\n")
    print("Summary:")
    print(f"  Model              : {result.get('model')}")
    print(f"  Dump name          : {result.get('dump_name')}")
    print(f"  Log type           : {result.get('log_type')}")
    print(f"  Original log path  : {result.get('log_path')}")
    print(f"  SSRM log path      : {result.get('ssrm_log_path')}")
    print(f"  Output dir         : {result.get('analysis_output_dir')}")
    print(f"  Device info        : {result.get('device_info')}")
    print(f"  Log info file      : {os.path.join(result.get('analysis_output_dir', ''), 'log_info.json')}")
    print("\nDone.\n")


if __name__ == "__main__":
    test_log_processor_interactive()
