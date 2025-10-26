import requests
import os

def download_direct(url, dest_folder, progress_callback=None):
    local_name = os.path.join(dest_folder, os.path.basename(url.split('?')[0]) or "media")
    with requests.get(url, stream=True, timeout=30) as r:
        r.raise_for_status()
        total = int(r.headers.get('content-length', 0))
        downloaded = 0
        with open(local_name, 'wb') as f:
            for chunk in r.iter_content(1024*64):
                if chunk:
                    f.write(chunk)
                    downloaded += len(chunk)
                    if progress_callback and total > 0:
                        progress_callback(downloaded / total)
    return local_name
