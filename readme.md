# Media Downloader Web UI

### โปรเจกต์ Python สำหรับดาวน์โหลด Video และ Audio จาก Platform ต่าง ๆ ด้วย yt-dlp รองรับการดาวน์โหลดคุณภาพสูง และสามารถแปลงไฟล์ออดิโอเป็น MP3 ได้ โดยที่ถ้ามี ffmpeg ติดตั้งอยู่ในระบบด้วย จะทำให้ได้รับไฟล์ที่มีคุณภาพมากขึ้น 


## คุณสมบัติ

- ดาวน์โหลดวิดีโอความคมชัดสูงสุด พร้อม audio รวมเป็นไฟล์ MP4
- ดาวน์โหลดไฟล์ออดิโอคุณภาพสูงสุด พร้อมแปลงเป็น MP3 (ถ้ามี ffmpeg)
- แสดงความคืบหน้าของการดาวน์โหลดแบบเรียลไทม์
- รองรับการดาวน์โหลดไฟล์เดี่ยว ไม่รวม playlist

## การติดตั้ง

1. ** Clone โปรเจกต์ **

```bash
gir clone https://github.com/Sarus1997/py-media-downloader-web-ui

cd py-media-downloader-web-ui
```

2. ติดตั้ง Python dependencies

```bash
pip install -r requirements.txt
```

### โดยมี Packages ที่เกี่ยวข้อง เช่น

- fastapi
- uvicorn
- jinja2
- yt-dlp

#### อัพเกรด yt-dlp ด้วยคำสั่ง

```bash
python -m pip install -U yt-dlp
```

#### การตรวจสอบ yt-dlp รายละเอียดการรองรับ โดยใช้คําสั่ง

```bash
yt-dlp --list-extractors 
```

#### ตัวอย่างเว็บไซต์ยอดนิยมที่ yt-dlp รองรับ

- YouTube (รวมทั้ง playlist, channel, livestreams)
- Facebook (วิดีโอแบบ public)
- Instagram (reels, videos, stories)
- TikTok
- Twitter / X (วิดีโอและ GIF)
- SoundCloud
- Vimeo
- Twitch (VOD, livestreams)
- Bilibili
- DailyMotion

#### ถ้าอยากเช็คเว็บใดเว็บหนึ่ง เช่น youtube หรือ tiktok:

```bash
yt-dlp --list-extractors | grep youtube
yt-dlp --list-extractors | grep tiktok
```

# การรันโปรเจกต์

```bash
uvicorn main:app --reload
```

---

# ติดตั้ง ffmpeg (ไม่บังคับ)

## ขั้นตอนดาวน์โหลด ffmpeg Essentials (สำหรับ Windows 7 ขึ้นไป)

1. ไปที่ [https://www.gyan.dev/ffmpeg/builds/](https://www.gyan.dev/ffmpeg/builds/)

2. เลือก Release Essentials (พอเพียงสำหรับใช้งานทั่วไป เช่น mp3/mp4 conversion) เลือก `ffmpeg-git-essentials.7z` 

```makefile
    แตกไฟล์ไปยังโฟลเดอร์ ffmpeg

    C:\ffmpeg
```

3. เข้าไปในโฟลเดอร์ bin ของ ffmpeg

- จะเห็นไฟล์: `ffmpeg.exe`, `ffplay.exe`, `ffprobe.exe`
- ตัวอย่าง path:

```makefile
    C:\ffmpeg\bin\ffmpeg.exe
```

4. เพิ่ม ffmpeg ลงใน System PATH

- กด Win + S → พิมพ์ Environment Variables → Edit the system environment variables
- กด Environment Variables → System variables → เลือก Path → Edit → New → ใส่ path:

```makefile
    C:\ffmpeg\bin
```

- กด OK ทุกหน้าต่าง

5. ทดสอบใน CMD เปิด Command Prompt ใหม่ แล้วพิมพ์:

```cmd
    ffmpeg -version
```

- ถ้าแสดง version → ติดตั้งเรียบร้อย ✅

## หลังติดตั้งแล้ว yt-dlp จะสามารถ:

- แปลง Audio → mp3
- Merge Video HEVC + Audio → mp4

** ถ้ามี ffmpeg จะได้คุณภาพสูงสุด ** 

| ตัวแปร        | คำอธิบาย                                    | ค่าเริ่มต้น   |
| ------------- | ------------------------------------------- | ------------- |
| URL           | ลิงก์ YouTube ที่ต้องการดาวน์โหลด           | `-`             |
| MODE          | เลือกโหมดดาวน์โหลด `"video"` หรือ `"audio"` | `"audio"`     |
| OUTPUT_DIR    | โฟลเดอร์สำหรับบันทึกไฟล์                    | `"downloads"` |
| AUDIO_BITRATE | คุณภาพไฟล์ MP3 (kbps)                       | `"320K"`      |

## หมายเหตุ: 

- ถ้า ไม่มี ffmpeg → audio จะถูกดาวน์โหลดเป็นไฟล์ต้นฉบับ (.webm/.m4a)
- โปรแกรมนี้ ไม่รองรับ playlist
- การดาวน์โหลดขึ้นอยู่กับข้อกำหนดและนโยบายของแต่ละเว็บไซต์

## ข้อมูลเพิ่มเติม:

- `__pycache__` เป็นโฟลเดอร์ที่ Python สร้างขึ้นเพื่อเก็บ ไฟล์ bytecode (.pyc)
- ไฟล์เหล่านี้ช่วยให้ Python รันเร็วขึ้น แต่ ไม่จำเป็นสำหรับการแชร์หรือเก็บใน Git
- การเก็บไว้ใน repo จะทำให้ repo มีขนาดใหญ่ขึ้นโดยไม่จำเป็น
- ควรลบ `__pycache__` เมื่อใช้งานเสร็จสมบูรณ์ เพื่อประหยัดหน่วยความจํา ดังนั้น แม้คุณลบ __pycache__ แล้ว ถ้ารันสคริปต์ Python อีกครั้ง Python จะสร้างโฟลเดอร์และไฟล์ .pyc ใหม่ทันที