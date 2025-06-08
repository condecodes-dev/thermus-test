# thermus/src/log_loader/log_ssrm_decoder.py

import os
import re
import base64
import gzip
from collections import OrderedDict

"""
decodes ssrm memory dump blocks and optionally saves them to the same directory as the original log
"""

def decode_ssrm_block(log_text: str) -> str:
    pattern = r"SSRM MEMORY DUMP \*+\n(.*?)SSRM MEMORY"
    match = re.findall(pattern, log_text, re.DOTALL)

    if not match:
        return ""

    encoded_data = ''.join(match).strip()

    if len(encoded_data) % 4 != 0:
        encoded_data += "=" * (4 - len(encoded_data) % 4)

    try:
        gzipped = base64.b64decode(encoded_data)
        decompressed = gzip.decompress(gzipped).decode("utf-8", "replace")
    except Exception:
        return ""

    lines = decompressed.splitlines()
    unique_lines = list(OrderedDict.fromkeys(lines))
    normalized_lines = [arabic_digits_to_ascii(line) for line in unique_lines]

    return "\n".join(normalized_lines)

def extract_com_lines(decoded_lines: list[str]) -> str:
    com_lines = []
    for line in decoded_lines:
        if "[COM]" in line:
            parts = line.split("]", 4)[:3]
            com_lines.append("]".join(parts) + "]")
    return "\n".join(com_lines)

def arabic_digits_to_ascii(text: str) -> str:
    translation_table = {
        1632: 48,  # ٠ -> 0
        1633: 49,
        1634: 50,
        1635: 51,
        1636: 52,
        1637: 53,
        1638: 54,
        1639: 55,
        1640: 56,
        1641: 57,
        1643: 46   # arabic decimal separator -> .
    }
    return text.translate(translation_table)

def save_ssrm_log(decoded_text: str, original_log_path: str) -> str:
    base_name = os.path.splitext(os.path.basename(original_log_path))[0]
    output_path = os.path.join(os.path.dirname(original_log_path), base_name + "_ssrm.log")

    with open(output_path, "w", encoding="utf-8") as f:
        f.write(decoded_text)

    return output_path
