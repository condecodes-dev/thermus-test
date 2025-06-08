# Thermus

**Thermus** is an internal tool developed by the BSP (Board Support Package) team at **Sidia Instituto de Ciência e Tecnologia** to automate the analysis of thermal logs and assist in the diagnosis of overheat-related behavior in Android-based systems.

This tool is designed to support debugging and traceability by preparing raw `dumpstate` logs for further automated analysis, temperature plotting, and system behavior insights.

---

## RF001 – Log Loader and Initial Structure

This first requirement (RF001) establishes the foundation of the Thermus tool, providing capabilities to load and classify logs, extract device metadata, decode SSRM blocks, and organize the processed output in a structured way.

---

### Features Implemented in RF001

- Automatic log format detection:
  - `robust` logs with `[COM]` and `[SET]` entries
  - SSRM-encoded logs (decoded and classified as `robust_decoded`)
  - `simple` logs with `SIOP::` markers
- SSRM decoding using base64 + gzip
- Device metadata extraction from `ro.*` tags
- Output folder auto-generation based on model and dump name
- Centralized `log_info.json` creation with relevant metadata
- Timestamp extraction of the dump initiation (`== dumpstate:`)

---

## Project Structure and Modules

```
thermus/
├── analysis/                      # dynamically created output folder (not versioned)
├── src/
│   ├── log_loader/
│   │   ├── log_config.py          # defines global paths like ANALYSIS_DIR
│   │   ├── log_device_detector.py # extracts metadata from the log (model, version, soc, etc.)
│   │   ├── log_format_detector.py # detects the type of log: robust, simple or SSRM
│   │   ├── log_file_loader.py     # loads the log from disk and returns lines
│   │   ├── log_info_saver.py      # saves metadata as log_info.json into analysis path
│   │   ├── log_ssrm_decoder.py    # decodes SSRM MEMORY DUMP blocks (base64 + gzip)
│   │   └── log_processor.py       # main orchestrator: calls all modules, prepares output
│   └── tests/
│       └── test_log_processor.py  # interactive test: prompts for log path and runs processing
├── requirements.txt
└── README.md
```

---

## Manual Test (Interactive)

To manually test RF001 in an interactive way:

```bash
python src/tests/test_log_processor.py
```

The script will:

1. Request a log file path
2. Detect the log format
3. Decode SSRM if needed
4. Extract device metadata
5. Generate a structured output in `analysis/<Model>/<DumpName>/`
6. Save a `log_info.json` file with all relevant metadata

---

## Example Output – log_info.json

```json
{
  "model": "SM-S938B",
  "dump_name": "dumpState_S938BXXE1AYAA_202503261458",
  "log_type": "robust",
  "log_path": ".../dumpState_S938BXXE1AYAA_202503261458.log",
  "ssrm_log_path": null,
  "analysis_output_dir": ".../analysis/SM-S938B/dumpState_S938BXXE1AYAA_202503261458",
  "device_info": {
    "manufacturer": "QTI",
    "model": "SM-S938B",
    "product_name": "pa3qxxx",
    "soc_model": "SM8750",
    "android_version": "15",
    "system_build_id": "91785860",
    "vendor_build_id": "91785862",
    "chipset": "qualcomm"
  },
  "dump_timestamp": "2025-03-26 14:58:21"
}
```

---

## Dependencies

Currently, all modules use only the Python standard library (`os`, `re`, `gzip`, `base64`, etc.). No external dependencies are required.

To regenerate `requirements.txt` when external libraries are added:

```bash
pip install pipreqs
pipreqs . --force --encoding=utf-8
```

---

## License

Internal Project – Sidia Instituto de Ciência e Tecnologia  
All rights reserved.

---

## ⚙️ System Dependencies (Linux/macOS)

Some Python packages used by Thermus (such as `matplotlib`, `pillow`, or `seaborn`) may require system libraries:

### Ubuntu / Debian:
```bash
sudo apt update
sudo apt install -y build-essential python3-dev libfreetype6-dev libpng-dev zlib1g-dev
```

### macOS (via Homebrew):
```bash
brew install freetype libpng zlib
```

> On Windows, most dependencies are bundled and installed automatically via `pip`.

