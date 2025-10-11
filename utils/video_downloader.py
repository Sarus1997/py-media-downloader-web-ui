import os
import shutil
from yt_dlp import YoutubeDL
from .progress import progress_hook

def download_video(url: str, format_id: str = "best", output_dir: str = "static/downloads", filename_template: str = "%(title)s.%(ext)s"):
    """ดาวน์โหลดวิดีโอแบบเลือก format ได้"""
    os.makedirs(output_dir, exist_ok=True)
    ffmpeg_ok = shutil.which("ffmpeg") is not None

    opts = {
        "outtmpl": os.path.join(output_dir, filename_template),
        "format": format_id,
        "merge_output_format": "mp4" if ffmpeg_ok else None,
        "noplaylist": True,
        "quiet": False,
        "no_warnings": True,
        "progress_hooks": [progress_hook],
    }

    with YoutubeDL(opts) as ydl:
        ydl.download([url])
        info = ydl.extract_info(url, download=False)
        filename = ydl.prepare_filename(info)
        if ffmpeg_ok and not filename.endswith(".mp4"):
            filename = os.path.splitext(filename)[0] + ".mp4"
    return filename
