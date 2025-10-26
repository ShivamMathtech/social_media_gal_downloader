# Social Downloader 

An interactive, production-ready Streamlit app to preview and download public media (videos, images, audio) from supported platforms. Built for speed, scalability, and maintainability.

⚠️ Important: Only use this app to download content you own or have permission to download.

Features

✅ Download videos, images, audio from public URLs

✅ Gallery preview with thumbnails and metadata

✅ Live progress bars for downloads

✅ Selectable files for individual downloads

✅ Parallel downloads using ThreadPoolExecutor

✅ Automatic logging for errors and download activity

✅ Temporary storage with automatic cleanup

✅ Production-ready structure and Docker support

Folder Structure
```social_downloader_prod/
├─ app.py                  # Main Streamlit app
├─ config.py               # App configuration and logging
├─ downloader/
│   ├─ __init__.py
│   ├─ direct_downloader.py
│   ├─ ytdlp_downloader.py
│   └─ async_download.py   # Parallel download handler
├─ logs/                   # Logs (auto-created)
├─ static/                 # Optional static files
├─ requirements.txt        
└─ README.md
```
Installation

Clone the repository:

git clone <https://github.com/ShivamMathtech/social_media_gal_downloader.git>
cd social_downloader_prod


Create a virtual environment (optional but recommended):

python -m venv venv
source venv/bin/activate   # Linux/Mac
venv\Scripts\activate      # Windows


Install dependencies:

pip install --upgrade pip
pip install -r requirements.txt

Usage

Run the Streamlit app:

streamlit run app.py


Enter public media URLs (one per line).

Click Preview & Download to generate a gallery view.

Select the files you want to download.

Click Download to save the files locally.

Configuration

config.py contains:

TEMP_DIR        # Temporary folder for downloads
MAX_THREADS     # Maximum concurrent downloads
LOGS_DIR        # Folder for logs