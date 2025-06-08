# thermus/src/log_loader/log_processed_saver.py

import os
from .log_config import ANALYSIS_DIR

"""
saves the raw log lines under analysis/<model>/<dump_name>/ with processed suffix
"""

PROCESSED_SUFFIX = "_processed.log"

def save_processed_log(log_lines: list[str], model: str, dump_name: str) -> str:
    output_dir = os.path.join(ANALYSIS_DIR, model, dump_name)
    os.makedirs(output_dir, exist_ok=True)

    output_path = os.path.join(output_dir, dump_name + PROCESSED_SUFFIX)

    with open(output_path, "w", encoding="utf-8") as f:
        f.writelines(log_lines)

    return output_path
