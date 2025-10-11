from fastapi import FastAPI, Request, Form
from fastapi.templating import Jinja2Templates
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from utils.audio_downloader import download_audio
from utils.video_downloader import download_video
import shutil

app = FastAPI()

app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")

@app.get("/", response_class=HTMLResponse)
async def index(request: Request):
    ffmpeg_ok = shutil.which("ffmpeg") is not None
    return templates.TemplateResponse(
        "index.html",
        {"request": request, "ffmpeg_ok": ffmpeg_ok}
    )

@app.post("/download", response_class=HTMLResponse)
async def download(
    request: Request,
    url: str = Form(...),
    mode: str = Form(...),
    bitrate: str = Form("320K")
):
    ffmpeg_ok = shutil.which("ffmpeg") is not None
    try:
        if mode == "audio":
            file_path = download_audio(url, audio_bitrate=bitrate)
        else:
            file_path = download_video(url)

        file_url = "/" + file_path.replace("\\", "/")

        return templates.TemplateResponse(
            "index.html",
            {
                "request": request,
                "success": True,
                "file_url": file_url,
                "ffmpeg_ok": ffmpeg_ok,
            },
        )
    except Exception as e:
        return templates.TemplateResponse(
            "index.html",
            {
                "request": request,
                "error": str(e),
                "ffmpeg_ok": ffmpeg_ok,
            },
        )
