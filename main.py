from fastapi import FastAPI, Request, Form
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
from utils.audio_downloader import download_audio
from utils.video_downloader import download_video
from yt_dlp import YoutubeDL
import shutil

app = FastAPI()
app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")

class FetchRequest(BaseModel):
    url: str

@app.get("/", response_class=HTMLResponse)
async def index(request: Request):
    ffmpeg_ok = shutil.which("ffmpeg") is not None
    return templates.TemplateResponse("index.html", {"request": request, "ffmpeg_ok": ffmpeg_ok})

@app.post("/fetch_info")
async def fetch_info(req: FetchRequest):
    try:
        with YoutubeDL({"quiet": True, "no_warnings": True}) as ydl:
            info = ydl.extract_info(req.url, download=False)
        formats = []
        for f in info.get("formats", []):
            if f.get("vcodec") != "none" and f.get("acodec") != "none":
                resolution = f.get("format_note") or f"{f.get('height', '?')}p"
                formats.append({
                    "format_id": f["format_id"],
                    "ext": f["ext"],
                    "resolution": resolution,
                })
        return JSONResponse({
            "title": info.get("title"),
            "thumbnail": info.get("thumbnail"),
            "formats": formats or [{"format_id": "best", "ext": "mp4", "resolution": "Auto"}],
        })
    except Exception as e:
        return JSONResponse({"error": str(e)})

@app.post("/download", response_class=HTMLResponse)
async def download(
    request: Request,
    url: str = Form(...),
    mode: str = Form(...),
    format_id: str = Form("best"),
    bitrate: str = Form("320K")
):
    ffmpeg_ok = shutil.which("ffmpeg") is not None
    try:
        if mode == "audio":
            file_path = download_audio(url, audio_bitrate=bitrate)
        else:
            file_path = download_video(url, format_id=format_id)
        file_url = "/" + file_path.replace("\\", "/")
        return templates.TemplateResponse("index.html", {
            "request": request,
            "success": True,
            "file_url": file_url,
            "ffmpeg_ok": ffmpeg_ok,
        })
    except Exception as e:
        return templates.TemplateResponse("index.html", {
            "request": request,
            "error": str(e),
            "ffmpeg_ok": ffmpeg_ok,
        })
