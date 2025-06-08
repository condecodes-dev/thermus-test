# thermus/src/log_loader/log_format_detector.py

import os
from .log_ssrm_decoder import decode_ssrm_block, save_ssrm_log

"""
detects patterns that identify log formats and optionally decodes ssrm memory blocks
"""

def is_robust(log_text: str) -> bool:
    return "[COM]" in log_text

def is_simple(log_text: str) -> bool:
    return "SIOP::" in log_text

def has_ssrm_block(log_text: str) -> bool:
    return "SSRM MEMORY DUMP" in log_text

def detect_log_format(log_text: str, log_path: str) -> tuple[str, str, str | None]:
    log_type = "unknown"
    final_text = log_text
    ssrm_log_path = None

    if is_robust(log_text):
        log_type = "robust"

    elif has_ssrm_block(log_text):
        decoded = decode_ssrm_block(log_text)
        if decoded and is_robust(decoded):
            log_type = "robust_decoded"
            final_text = decoded
            ssrm_log_path = save_ssrm_log(decoded, log_path)

    elif is_simple(log_text):
        log_type = "simple"

    return log_type, final_text, ssrm_log_path
