# thermus/src/log_loader/log_info_saver.py

import os
import json

"""
saves all contextual information about the log into log_info.json
"""

def save_log_info(info: dict, output_dir: str) -> str:
    os.makedirs(output_dir, exist_ok=True)
    info_path = os.path.join(output_dir, "log_info.json")

    with open(info_path, "w", encoding="utf-8") as f:
        json.dump(info, f, indent=2)

    return info_path
