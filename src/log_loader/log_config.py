# thermus/src/log_loader/log_config.py

import os

"""
defines global paths used for storing analysis output
"""

# get the root of the Thermus project dynamically
PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))

# default analysis folder (created dynamically by the system)
ANALYSIS_DIR = os.path.join(PROJECT_ROOT, "analysis")
