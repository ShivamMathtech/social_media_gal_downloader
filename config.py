import os
import tempfile
import logging

# Temp folder for downloads
TEMP_DIR = tempfile.mkdtemp(prefix="social_downloader_prod_")

# Max concurrent downloads
MAX_THREADS = 4

# Logs folder
LOGS_DIR = os.path.join(os.path.dirname(__file__), "logs")
os.makedirs(LOGS_DIR, exist_ok=True)

# Logging setup
logging.basicConfig(
    filename=os.path.join(LOGS_DIR, "downloader.log"),
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s"
)
