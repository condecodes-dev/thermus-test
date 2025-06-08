# thermus/src/log_loader/log_device_detector.py

import re

"""
extracts metadata from log lines based on known tags and soc model prefix
"""

def extract_device_info(log_lines: list[str]) -> dict:
    device_info = {
        "manufacturer": None,
        "model": None,
        "product_name": None,
        "soc_model": None,
        "android_version": None,
        "system_build_id": None,
        "vendor_build_id": None,
        "chipset": "unknown"
    }

    for line in log_lines:
        if "ro.soc.manufacturer" in line and not device_info["manufacturer"]:
            device_info["manufacturer"] = extract_value(line, r"ro\.soc\.manufacturer.*?\[(.*?)\]")

        if "ro.product.model" in line and not device_info["model"]:
            device_info["model"] = extract_value(line, r"ro\.product\.model.*?\[(.*?)\]")

        if "ro.product.name" in line and not device_info["product_name"]:
            device_info["product_name"] = extract_value(line, r"ro\.product\.name.*?\[(.*?)\]")

        if "ro.soc.model" in line and not device_info["soc_model"]:
            device_info["soc_model"] = extract_value(line, r"ro\.soc\.model.*?\[(.*?)\]")

        if "ro.build.version.release" in line and not device_info["android_version"]:
            device_info["android_version"] = extract_value(line, r"ro\.build\.version\.release.*?\[(.*?)\]")

        if "ro.system.qb.id" in line and not device_info["system_build_id"]:
            device_info["system_build_id"] = extract_value(line, r"ro\.system\.qb\.id.*?\[(.*?)\]")

        if "ro.vendor.qb.id" in line and not device_info["vendor_build_id"]:
            device_info["vendor_build_id"] = extract_value(line, r"ro\.vendor\.qb\.id.*?\[(.*?)\]")

    # infer chipset based on soc_model prefix
    soc_model = (device_info.get("soc_model") or "").lower()

    if soc_model.startswith("sm"):
        device_info["chipset"] = "qualcomm"
    elif soc_model.startswith("mt"):
        device_info["chipset"] = "mediatek"
    elif soc_model.startswith("s"):
        device_info["chipset"] = "exynos"

    return device_info

def extract_value(line: str, pattern: str) -> str:
    match = re.search(pattern, line)
    if match:
        return match.group(1).strip()
    return None

def normalize_model_name(model: str | None) -> str:
    if not model:
        return "unknown_model"
    return model.strip().replace(" ", "_").replace("/", "_")
