# thermus/src/log_loader/log_ssrm_decoder.py

import re
import base64
import gzip
from collections import OrderedDict

"""
decodes SSRM MEMORY DUMP blocks from logs and extracts [COM] lines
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

    return extract_com_lines(normalized_lines)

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
        1633: 49,  # ١ -> 1
        1634: 50,  # ٢ -> 2
        1635: 51,  # ٣ -> 3
        1636: 52,  # ٤ -> 4
        1637: 53,  # ٥ -> 5
        1638: 54,  # ٦ -> 6
        1639: 55,  # ٧ -> 7
        1640: 56,  # ٨ -> 8
        1641: 57,  # ٩ -> 9
        1643: 46   # arabic decimal separator -> .
    }
    return text.translate(translation_table)
