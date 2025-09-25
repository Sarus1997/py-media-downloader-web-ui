from fastapi import FastAPI, Form, Request
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from utils.audio_downloader import download_audio
from utils.video_downloader import download_video
import os

app = FastAPI()

# สร้างโฟลเดอร์ downloads ถ้าไม่มี
os.makedirs("static/downloads", exist_ok=True)

# เสิร์ฟ static files
app.mount("/static", StaticFiles(directory="static"), name="static")

templates = Jinja2Templates(directory="templates")

@app.get("/")
def home(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})

@app.post("/download")
def download(request: Request, url: str = Form(...), mode: str = Form(...), bitrate: str = Form("320K")):
    try:
        if mode == "video":
            file_path = download_video(url)
        else:
            file_path = download_audio(url, audio_bitrate=bitrate)
        file_url = "/" + file_path.replace("\\", "/")
        return templates.TemplateResponse("index.html", {"request": request, "success": True, "file_url": file_url})
    except Exception as e:
        return templates.TemplateResponse("index.html", {"request": request, "error": str(e)})
