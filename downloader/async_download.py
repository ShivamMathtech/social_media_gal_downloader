from downloader.direct_downloader import download_direct
from downloader.ytdlp_downloader import download_with_ytdlp
from config import MAX_THREADS
from concurrent.futures import ThreadPoolExecutor, as_completed

def process_url(url, dest_folder, use_yt_dlp=True, progress_callback=None):
    try:
        if url.lower().endswith(('.jpg','.jpeg','.png','.gif','.webp','.mp4','.webm','.m4a','.mp3','.mov','.mkv')):
            path = download_direct(url, dest_folder, progress_callback)
            return {"url": url, "path": path, "metadata": None, "success": True}
        else:
            if not use_yt_dlp:
                return {"url": url, "path": None, "metadata": None, "success": False, "error": "yt-dlp disabled"}
            path, meta = download_with_ytdlp(url, dest_folder, progress_callback)
            return {"url": url, "path": path, "metadata": meta, "success": True}
    except Exception as e:
        return {"url": url, "path": None, "metadata": None, "success": False, "error": str(e)}

def process_urls_parallel(urls, dest_folder, use_yt_dlp=True):
    results = []
    with ThreadPoolExecutor(max_workers=MAX_THREADS) as executor:
        future_to_url = {executor.submit(process_url, url, dest_folder, use_yt_dlp): url for url in urls}
        for future in as_completed(future_to_url):
            res = future.result()
            results.append(res)
    return results
