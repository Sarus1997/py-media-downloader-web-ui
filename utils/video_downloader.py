import os
import shutil
from yt_dlp import YoutubeDL
from .progress import progress_hook

def download_video(
    url: str,
    output_dir: str = "static/downloads",
    filename_template: str = "%(title)s.%(ext)s"
):
    """ดาวน์โหลดวิดีโอ (ถ้ามี ffmpeg → รวมเป็น MP4, ถ้าไม่มี → ดาวน์โหลดไฟล์เดียวที่เล่นได้)"""
    os.makedirs(output_dir, exist_ok=True)

    ffmpeg_ok = shutil.which("ffmpeg") is not None

    if ffmpeg_ok:
        # มี ffmpeg → รวมเสียงและภาพเป็น mp4
        fmt = "bestvideo+bestaudio/best"
        merge_fmt = "mp4"
    else:
        # ไม่มี ffmpeg → เอา format ที่มีทั้งภาพและเสียงในตัว
        fmt = "best"
        merge_fmt = None

    opts = {
        "outtmpl": os.path.join(output_dir, filename_template),
        "format": fmt,
        "merge_output_format": merge_fmt,
        "noplaylist": True,
        "quiet": False,
        "no_warnings": True,
        "progress_hooks": [progress_hook],
    }

    with YoutubeDL(opts) as ydl:
        ydl.download([url])
        info = ydl.extract_info(url, download=False)
        filename = ydl.prepare_filename(info)

        # ถ้ามี ffmpeg และไฟล์ยังไม่ลงท้ายด้วย .mp4 → แก้ชื่อไฟล์ให้ถูก
        if ffmpeg_ok and not filename.endswith(".mp4"):
            filename = os.path.splitext(filename)[0] + ".mp4"

        return filename
