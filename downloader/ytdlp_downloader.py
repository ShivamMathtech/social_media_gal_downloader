import yt_dlp as ytdlp
import os

def download_with_ytdlp(url, dest_folder, progress_callback=None):
    ydl_opts = {
        'outtmpl': os.path.join(dest_folder, '%(title).200s.%(ext)s'),
        'quiet': True,
        'noplaylist': True,
        'format': 'best'
    }

    metadata = {}

    def progress_hook(d):
        if d['status'] == 'downloading' and progress_callback:
            total = d.get('total_bytes') or d.get('total_bytes_estimate') or 0
            downloaded = d.get('downloaded_bytes', 0)
            if total > 0:
                progress_callback(downloaded / total)

    ydl_opts['progress_hooks'] = [progress_hook]

    with ytdlp.YoutubeDL(ydl_opts) as ydl:
        info = ydl.extract_info(url, download=False)
        metadata.update(info)
        ydl.download([url])
        filepath = ydl.prepare_filename(info)
        return filepath, metadata
