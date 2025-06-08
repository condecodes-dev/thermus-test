# thermus/src/log_loader/log_processor.py

import os
from .log_config import ANALYSIS_DIR
from .log_device_detector import extract_device_info, normalize_model_name
from .log_format_detector import detect_log_format
from .log_info_saver import save_log_info
from .log_file_loader import load_log_file, extract_dump_timestamp

"""
orchestrates log loading, format detection, device metadata extraction,
ssrm decoding and prepares output structure for future analysis
"""

def process_log(log_path: str) -> dict:
    # load log as list of lines
    log_lines = load_log_file(log_path)

    if not log_lines:
        raise ValueError(f"Failed to read log from path: {log_path}")

    log_text = "\n".join(log_lines)
    dump_timestamp = extract_dump_timestamp(log_lines)

    # extract device info and normalize model name
    device_info = extract_device_info(log_lines)
    model = normalize_model_name(device_info.get("model"))

    # determine dump name from file
    dump_name = os.path.splitext(os.path.basename(log_path))[0]

    # detect log format and decode if needed
    log_type, final_text, ssrm_log_path = detect_log_format(log_text, log_path)

    # create output directory
    output_dir = os.path.join(ANALYSIS_DIR, model, dump_name)
    os.makedirs(output_dir, exist_ok=True)

    # assemble info and save log_info.json
    info = {
        "model": model,
        "dump_name": dump_name,
        "log_type": log_type,
        "log_path": log_path,
        "ssrm_log_path": ssrm_log_path,
        "analysis_output_dir": output_dir,
        "dump_timestamp": dump_timestamp,
        "device_info": device_info
    }

    save_log_info(info, output_dir)

    return info
