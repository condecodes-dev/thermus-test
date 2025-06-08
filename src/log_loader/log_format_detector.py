# thermus/src/log_loader/log_format_detector.py

"""
detects patterns that identify log formats and encoded blocks
"""

def is_robust(log_text: str) -> bool:
    return "[COM]" in log_text

def is_simple(log_text: str) -> bool:
    return "SIOP::" in log_text

def has_ssrm_block(log_text: str) -> bool:
    return "SSRM MEMORY DUMP" in log_text
