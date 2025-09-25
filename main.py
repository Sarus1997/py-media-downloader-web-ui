from fastapi import FastAPI, Request, Form
from fastapi.templating import Jinja2Templates
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from utils.audio_downloader import download_audio
from utils.video_downloader import download_video

app = FastAPI()

# mount static files
app.mount("/static", StaticFiles(directory="static"), name="static")

# Jinja2 templates
templates = Jinja2Templates(directory="templates")

@app.get("/", response_class=HTMLResponse)
async def index(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})

@app.get("/about", response_class=HTMLResponse)
async def about(request: Request):
    return templates.TemplateResponse("pages/about.html", {"request": request})

@app.get("/contact", response_class=HTMLResponse)
async def contact(request: Request):
    return templates.TemplateResponse("pages/contact.html", {"request": request})

@app.post("/download", response_class=HTMLResponse)
async def download(request: Request,
                   url: str = Form(...),
                   mode: str = Form(...),
                   bitrate: str = Form("320K")):
    try:
        if mode == "audio":
            file_path = download_audio(url, audio_bitrate=bitrate)
        else:
            file_path = download_video(url)
        file_url = "/" + file_path.replace("\\", "/")
        return templates.TemplateResponse("index.html", {
            "request": request,
            "success": True,
            "file_url": file_url
        })
    except Exception as e:
        return templates.TemplateResponse("index.html", {
            "request": request,
            "error": str(e)
        })
