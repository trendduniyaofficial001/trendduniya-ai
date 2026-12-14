import os
import re
import json
import html
import time
import math
import asyncio
import datetime
import subprocess
import textwrap
from pathlib import Path
from urllib.parse import quote

import requests
import feedparser
import edge_tts
from PIL import Image, ImageDraw, ImageFont, ImageEnhance, ImageFilter

from google.oauth2.credentials import Credentials
from google.auth.transport.requests import Request
from googleapiclient.discovery import build
from googleapiclient.http import MediaFileUpload


# =========================================================
# TREND DUNIYA - FREE AUTOMATED HINDI NEWS VIDEO SYSTEM
# =========================================================

CHANNEL_NAME = "TrendDuniya"
GEMINI_MODEL = os.getenv("GEMINI_MODEL", "gemini-3.8-flash")
BACKUP_MODELS = ["gemini-3.6-flash", "gemini-3.5-flash-lite"]
VOICE = "hi-IN-SwaraNeural"
VOICE_RATE = "+14%"       # Female Hindi voice: slightly faster
VOICE_PITCH = "+2Hz"

BASE = Path("output")
BASE.mkdir(exist_ok=True)
ASSETS = BASE / "assets"
ASSETS.mkdir(exist_ok=True)

WIKIMEDIA_API = "https://commons.wikimedia.org/w/api.php"
SESSION = requests.Session()
SESSION.headers.update({"User-Agent": "TrendDuniyaBot/1.0 (automated educational/news video)"})

FEEDS = {
    "Top News": "https://news.google.com/rss?hl=hi-IN&gl=IN&ceid=IN:hi",
    "Technology & AI": "https://news.google.com/rss/search?q=Technology+OR+Artificial+Intelligence&hl=hi-IN&gl=IN&ceid=IN:hi",
    "Entertainment": "https://news.google.com/rss/search?q=Entertainment&hl=hi-IN&gl=IN&ceid=IN:hi",
    "Sports": "https://news.google.com/rss/search?q=Sports&hl=hi-IN&gl=IN&ceid=IN:hi",
    "Education": "https://news.google.com/rss/search?q=Education&hl=hi-IN&gl=IN&ceid=IN:hi",
    "Science & Facts": "https://news.google.com/rss/search?q=Science+OR+Space&hl=hi-IN&gl=IN&ceid=IN:hi"
}

# ------------------------- utilities -------------------------

def run_command(command):
    subprocess.run(command, check=True)

def get_font(size):
    candidates = [
        "/usr/share/fonts/truetype/noto/NotoSansDevanagari-Regular.ttf",
        "/usr/share/fonts/truetype/noto/NotoSansDevanagariUI-Regular.ttf",
        "/usr/share/fonts/opentype/noto/NotoSansDevanagari-Regular.ttf"
    ]
    for path in candidates:
        if os.path.exists(path):
            return ImageFont.truetype(path, size)
    raise RuntimeError("Hindi font nahi mila. Workflow me fonts-noto-core install hona chahiye.")

def clean_json(raw):
    raw = raw.strip()
    raw = re.sub(r"^```(?:json)?\s*", "", raw)
    raw = re.sub(r"\s*```$", "", raw)
    return json.loads(raw)

def safe_name(value):
    return re.sub(r"[^a-zA-Z0-9_-]+", "_", value)[:60]

def wrap_text(draw, text, font, max_width):
    words = str(text).split()
    lines, current = [], ""
    for word in words:
        trial = (current + " " + word).strip()
        if draw.textbbox((0, 0), trial, font=font)[2] <= max_width:
            current = trial
        else:
            if current:
                lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines

def split_narration(text, limit=145):
    sentences = [p.strip() for p in re.split(r"(?<=[।!?])\s+|\n+", text) if p.strip()]
    result = []
    for sentence in sentences:
        if len(sentence) <= limit:
            result.append(sentence)
            continue
        words, current = sentence.split(), ""
        for word in words:
            trial = (current + " " + word).strip()
            if len(trial) <= limit:
                current = trial
            else:
                if current:
                    result.append(current)
                current = word
        if current:
            result.append(current)
    return result[:45] or [text.strip()[:limit]]

# ------------------------- trending topics -------------------------

def get_trending_topics():
    topics, seen = [], set()
    for category, url in FEEDS.items():
        try:
            print("RSS:", category)
            feed = feedparser.parse(url)
            for entry in feed.entries[:6]:
                title = html.unescape(entry.get("title", "")).strip()
                if not title or title.lower() in seen:
                    continue
                seen.add(title.lower())
                summary = html.unescape(re.sub(r"<[^>]+>", " ", entry.get("summary", "")))
                topics.append({
                    "category": category,
                    "title": title,
                    "summary": re.sub(r"\s+", " ", summary).strip()[:1800],
                    "link": entry.get("link", ""),
                    "published": entry.get("published", "")
                })
        except Exception as exc:
            print("RSS error:", category, str(exc))
    return topics

# ------------------------- Gemini -------------------------

def ask_gemini(prompt):
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        raise RuntimeError("GEMINI_API_KEY GitHub Secret nahi mila.")

    last_error = "No response"
    for model in dict.fromkeys([GEMINI_MODEL] + BACKUP_MODELS):
        endpoint = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent"
        payload = {
            "contents": [{"parts": [{"text": prompt}]}],
            "generationConfig": {
                "temperature": 0.65,
                "responseMimeType": "application/json",
                "maxOutputTokens": 12000
            }
        }
        for attempt in range(3):
            try:
                print(f"Gemini {model} attempt {attempt + 1}/3")
                response = SESSION.post(
                    endpoint,
                    headers={"x-goog-api-key": api_key, "Content-Type": "application/json"},
                    json=payload,
                    timeout=180
                )
                if response.ok:
                    data = response.json()
                    return clean_json(data["candidates"][0]["content"]["parts"][0]["text"])
                last_error = f"{model}: HTTP {response.status_code}: {response.text[:900]}"
                print(last_error)
                if response.status_code not in (429, 500, 502, 503, 504):
                    break
            except Exception as exc:
                last_error = str(exc)
                print("Gemini connection error:", last_error)
            if attempt < 2:
                time.sleep(12 * (attempt + 1))
    raise RuntimeError("All Gemini models failed: " + last_error)

def make_scripts(topic, all_topics):
    headlines = "\n".join(
        f"- {x['category']}: {x['title']} | {x['summary']}" for x in all_topics[:14]
    )
    prompt = f"""
आप TrendDuniya हिंदी न्यूज़ चैनल के लेखक और वीडियो एडिटर हैं।

मुख्य विषय: {topic['title']}
श्रेणी: {topic['category']}
RSS जानकारी: {topic['summary']}
स्रोत लिंक: {topic['link']}

दूसरे उपलब्ध ट्रेंड:
{headlines}

दो अलग-अलग स्क्रिप्ट बनाएं:
1) short: 45-60 सेकंड, तेज़ लेकिन साफ़ बोलने योग्य हिंदी, पहले 3 सेकंड में hook।
2) long: लगभग 3-5 मिनट, संदर्भ, उपलब्ध तथ्य, प्रभाव, निष्कर्ष और स्वाभाविक transitions।

नियम:
- RSS में उपलब्ध जानकारी से आगे बढ़कर अपुष्ट तथ्य न गढ़ें।
- ताज़ा घटना की तारीख/आंकड़ा तभी लिखें जब स्रोत में हो।
- किसी अनुमान को तथ्य न बताएं।
- छोटे, स्पष्ट वाक्य लिखें जिन्हें महिला न्यूज़ प्रेज़ेंटर स्वाभाविक ढंग से पढ़ सके।
- हर स्क्रिप्ट को 5-10 visual scenes में बांटें। हर scene के लिए छोटा visual_search शब्दसमूह दें।
- JSON में short और long के title, narration, description, tags और scenes दें।
- scenes एक array हो; हर item में "caption" (छोटा हिंदी caption) और "visual_search" (सरल English search terms) हो।
- केवल valid JSON दें, Markdown नहीं।

उदाहरण संरचना:
{{
 "short": {{"title":"...", "narration":"...", "description":"...", "tags":["..."], "scenes":[{{"caption":"...", "visual_search":"...", "sound_search":"...", "scene_type":"rain|fire|lightning|waterfall|earthquake|space|general"}}]}},
 "long": {{"title":"...", "narration":"...", "description":"...", "tags":["..."], "scenes":[{{"caption":"...", "visual_search":"...", "sound_search":"...", "scene_type":"rain|fire|lightning|waterfall|earthquake|space|general"}}]}}
}}
"""
    result = ask_gemini(prompt)
    for kind in ("short", "long"):
        for field in ("title", "narration", "description"):
            if not result.get(kind, {}).get(field):
                raise RuntimeError(f"Gemini response me {kind}.{field} missing hai.")
        if not isinstance(result[kind].get("scenes"), list):
            result[kind]["scenes"] = []
    return result

# ------------------------- topic-based moving visuals + synced SFX -------------------------

VIDEO_EXTENSIONS = (".webm", ".ogv", ".mp4", ".mov", ".m4v")


def infer_scene_type(scene):
    explicit = str(scene.get("scene_type", "")).lower().strip()
    allowed = {"rain", "fire", "lightning", "waterfall", "earthquake", "space", "general"}
    if explicit in allowed:
        return explicit
    text = " ".join(str(scene.get(k, "")) for k in ("caption", "visual_search", "sound_search")).lower()
    patterns = {
        "rain": ("rain", "बारिश", "वर्षा", "monsoon"),
        "fire": ("fire", "flame", "आग", "ज्वाला"),
        "lightning": ("lightning", "thunder", "बिजली", "आकाशीय"),
        "waterfall": ("waterfall", "झरना", "water flow", "river"),
        "earthquake": ("earthquake", "भूकंप", "building shake", "seismic"),
        "space": ("space", "earth", "sun", "planet", "अंतरिक्ष", "सूर्य", "पृथ्वी")
    }
    for kind, words in patterns.items():
        if any(w in text for w in words):
            return kind
    return "general"


def find_commons_video(search_term, index):
    """Download a freely licensed moving file from Wikimedia Commons when available."""
    if not search_term:
        return None
    try:
        params = {
            "action": "query", "format": "json", "generator": "search",
            "gsrsearch": f'{search_term} filemime:video', "gsrnamespace": 6,
            "gsrlimit": 12, "prop": "imageinfo", "iiprop": "url|extmetadata"
        }
        response = SESSION.get(WIKIMEDIA_API, params=params, timeout=35)
        response.raise_for_status()
        pages = list(response.json().get("query", {}).get("pages", {}).values())
        for page in pages:
            info = (page.get("imageinfo") or [{}])[0]
            url = info.get("url", "")
            if not url or not any(url.lower().split("?")[0].endswith(ext) for ext in VIDEO_EXTENSIONS):
                continue
            target = ASSETS / f"commons_video_{index}{Path(url.split('?')[0]).suffix.lower()}"
            with SESSION.get(url, stream=True, timeout=(20, 150)) as r:
                r.raise_for_status()
                size = 0
                with target.open("wb") as f:
                    for chunk in r.iter_content(1024 * 1024):
                        if chunk:
                            size += len(chunk)
                            if size > 120 * 1024 * 1024:
                                raise RuntimeError("Commons clip exceeded 120 MB limit")
                            f.write(chunk)
            meta = info.get("extmetadata", {})
            license_name = meta.get("LicenseShortName", {}).get("value", "License details on Commons")
            artist = re.sub(r"<[^>]+>", "", meta.get("Artist", {}).get("value", "Author not listed"))
            page_url = "https://commons.wikimedia.org/wiki/" + quote(page.get("title", "").replace(" ", "_"))
            return {"path": target, "credit": f"{page.get('title','')} — {artist} — {license_name} — {page_url}"}
    except Exception as exc:
        print("Commons moving-video search failed:", str(exc)[:220])
    return None


def collect_scene_videos(scenes, fallback_topic):
    items, credits = [], []
    for i, scene in enumerate(scenes):
        kind = infer_scene_type(scene)
        term = str(scene.get("visual_search", "")).strip() or f"{fallback_topic} {kind} video"
        item = find_commons_video(term, i)
        items.append(item)
        if item:
            credits.append(item["credit"])
            print(f"Scene {i+1}: real moving Commons clip — {term}")
        else:
            print(f"Scene {i+1}: no suitable moving clip; will create labelled {kind} simulation")
    return items, credits


def _draw_sim_frame(kind, frame_no, width, height, caption, scene_no, total):
    """Create a genuinely animated, clearly-labelled illustrative scene (never a still zoom)."""
    import random
    rng = random.Random(1000 + frame_no // 3)
    palettes = {
        "rain": (12, 25, 48), "fire": (30, 10, 4), "lightning": (8, 15, 35),
        "waterfall": (5, 35, 52), "earthquake": (26, 25, 31), "space": (3, 6, 25),
        "general": (12, 18, 34)
    }
    image = Image.new("RGB", (width, height), palettes[kind])
    d = ImageDraw.Draw(image, "RGBA")
    t = frame_no / 12.0
    # Atmospheric moving background
    for y in range(0, height, max(12, height // 60)):
        shade = int(14 + 16 * y / height)
        d.line((0, y, width, y), fill=(shade//2, shade, shade+18, 255), width=max(1, height//400))
    if kind == "rain":
        for j in range(180):
            x = (j * 83 + int(t * (260 + j % 90))) % width
            y = (j * 47 + int(t * (520 + j % 130))) % height
            d.line((x, y, x-9, y+34), fill=(125, 190, 235, 190), width=max(2, width//700))
        d.rectangle((0, int(height*.72), width, height), fill=(10, 25, 39, 210))
    elif kind == "fire":
        base = int(height*.83)
        for j in range(34):
            x = int((j + .5) * width / 34)
            h = int(height*(.12 + .18*(.5+.5*math.sin(t*5+j*1.7))))
            d.ellipse((x-width*.035, base-h, x+width*.035, base+height*.06), fill=(255, rng.randint(75,150), 8, 210))
            d.ellipse((x-width*.018, base-h*.65, x+width*.018, base+height*.015), fill=(255, 220, 80, 220))
        d.rectangle((0, base, width, height), fill=(18, 8, 4, 255))
    elif kind == "lightning":
        d.polygon([(width*.70,0),(width*.62,height*.28),(width*.70,height*.28),(width*.57,height*.63),(width*.76,height*.35),(width*.68,height*.35)], fill=(245,245,255,230 if frame_no%30<5 else 0))
        if frame_no % 30 < 4:
            d.rectangle((0,0,width,height), fill=(210,220,255,45))
        d.polygon([(0,height*.78),(width*.18,height*.48),(width*.34,height*.78),(width*.52,height*.45),(width*.75,height*.80),(width,height*.55),(width,height),(0,height)], fill=(5,12,22,255))
    elif kind == "waterfall":
        for j in range(46):
            x = int(width*(.35 + .3*j/46))
            y = int((j*73 + t*420) % height)
            d.line((x, y, x+int(8*math.sin(t+j)), y+height*.42), fill=(95,205,240,190), width=max(3,width//300))
        d.ellipse((width*.2,height*.72,width*.8,height*.98), fill=(40,145,190,180))
        for j in range(50):
            x = int((j*97 + t*180) % width); y = int(height*(.7 + .25*((j*13)%17)/17))
            d.ellipse((x,y,x+8,y+5), fill=(190,235,255,180))
    elif kind == "earthquake":
        shift = int(10*math.sin(t*22))
        for j in range(5):
            x = int(width*(.08+j*.19)) + shift
            bw = int(width*.12); top = int(height*(.25+(j%2)*.12))
            d.rectangle((x,top,x+bw,height*.83), fill=(75,83,99,255), outline=(185,190,205,255), width=4)
            for wx in range(x+12, x+bw-8, 24):
                for wy in range(top+20, int(height*.78), 35):
                    d.rectangle((wx,wy,wx+9,wy+15), fill=(255,205,90,210))
        d.line((0,height*.84,width,height*.84), fill=(220,60,55,255), width=8)
    elif kind == "space":
        cx, cy = int(width*.53), int(height*.42)
        r = int(min(width,height)*.24)
        d.ellipse((cx-r,cy-r,cx+r,cy+r), fill=(30,105,185,255), outline=(120,195,255,255), width=7)
        d.arc((cx-r,cy-r,cx+r,cy+r), start=int(t*50)%360, end=(int(t*50)+190)%360, fill=(85,205,130,255), width=18)
        sx, sy = int(width*.84), int(height*.18)
        d.ellipse((sx-int(r*.42),sy-int(r*.42),sx+int(r*.42),sy+int(r*.42)), fill=(255,190,70,255))
        for j in range(100):
            x=(j*131)%width; y=(j*67)%height
            d.ellipse((x,y,x+3,y+3), fill=(235,240,255,180))
    else:
        # Generic moving newsroom data-wave animation
        mid = int(height*.45)
        pts=[]
        for x in range(0,width,8):
            y=mid+int(height*.08*math.sin(x/width*12+t*2))
            pts.append((x,y))
        d.line(pts, fill=(235,45,60,230), width=7)
        for j in range(12):
            x=int((j*width/12 + t*95) % width)
            d.ellipse((x-7,mid-7,x+7,mid+7), fill=(245,245,255,220))
    # News lower-third; the main visual remains visible above it.
    band_y = int(height*.82)
    d.rectangle((0,0,width,int(height*.012)), fill=(225,35,48,255))
    d.rectangle((0,band_y,width,height), fill=(4,8,18,225))
    small = get_font(max(16, width//48))
    cap = get_font(max(22, width//32))
    d.text((int(width*.035),int(height*.035)), "TREND DUNIYA  |  TOP STORY", font=small, fill=(255,90,95,255))
    d.text((int(width*.035),band_y+int(height*.025)), caption[:75], font=cap, fill=(255,255,255,255), stroke_width=1, stroke_fill=(0,0,0,255))
    d.text((int(width*.035),int(height*.955)), "ILLUSTRATIVE ANIMATION / SIMULATION", font=small, fill=(255,215,100,255))
    return image


def create_simulation_video(kind, caption, duration, filename, vertical):
    width, height = (540, 960) if vertical else (960, 540)
    fps = 12
    total = max(24, int(duration * fps))
    frames_dir = filename.parent / (filename.stem + "_frames")
    frames_dir.mkdir(parents=True, exist_ok=True)
    for n in range(total):
        frame = _draw_sim_frame(kind, n, width, height, caption, 1, 1)
        frame.save(frames_dir / f"f_{n:04d}.jpg", quality=84)
    run_command([
        "ffmpeg", "-y", "-framerate", str(fps), "-i", str(frames_dir / "f_%04d.jpg"),
        "-t", f"{duration:.3f}", "-vf", f"scale={1080 if vertical else 1280}:{1920 if vertical else 720},fps=30,format=yuv420p",
        "-an", "-c:v", "libx264", "-preset", "veryfast", "-crf", "25", str(filename)
    ])


def create_scene_sfx(kind, duration, filename):
    # Locally synthesized effects: no paid library/API and no external copyrighted track.
    dur = f"{duration:.3f}"
    if kind == "rain":
        src = f"anoisesrc=color=pink:amplitude=0.22:duration={dur},highpass=f=500,lowpass=f=6500,volume=0.34"
    elif kind == "fire":
        src = f"anoisesrc=color=brown:amplitude=0.30:duration={dur},highpass=f=120,lowpass=f=1800,volume=0.30"
    elif kind == "lightning":
        src = f"anoisesrc=color=brown:amplitude=0.55:duration={dur},lowpass=f=180,afade=t=in:st=0:d=0.15,volume=0.50"
    elif kind == "waterfall":
        src = f"anoisesrc=color=pink:amplitude=0.24:duration={dur},highpass=f=180,lowpass=f=4200,volume=0.32"
    elif kind == "earthquake":
        # Low structural rumble plus a repeating emergency alert tone.
        rumble = f"anoisesrc=color=brown:amplitude=0.42:duration={dur},lowpass=f=260,volume=0.34"
        run_command(["ffmpeg", "-y", "-f", "lavfi", "-i", rumble, "-f", "lavfi", "-i", f"sine=frequency=880:sample_rate=44100:duration={dur}", "-filter_complex", "[1:a]volume=0.10, tremolo=f=1.2:d=0.9[beep];[0:a][beep]amix=inputs=2:duration=first,afade=t=in:st=0:d=0.2,afade=t=out:st=" + str(max(0.1, duration-0.45)) + ":d=0.4[a]", "-map", "[a]", "-ar", "44100", "-ac", "2", str(filename)])
        return
    elif kind == "space":
        src = f"sine=frequency=72:sample_rate=44100:duration={dur},volume=0.09,tremolo=f=0.7:d=0.7"
    else:
        src = f"anoisesrc=color=pink:amplitude=0.05:duration={dur},lowpass=f=700,volume=0.08"
    run_command(["ffmpeg", "-y", "-f", "lavfi", "-i", src, "-af", "afade=t=in:st=0:d=0.25,afade=t=out:st=" + str(max(0.1, duration-0.45)) + ":d=0.4", "-ar", "44100", "-ac", "2", str(filename)])


def create_lowerthird(caption, vertical, filename):
    width, height = (1080, 1920) if vertical else (1280, 720)
    overlay = Image.new("RGBA", (width, height), (0, 0, 0, 0))
    d = ImageDraw.Draw(overlay, "RGBA")
    top = int(height * (0.78 if vertical else 0.79))
    d.rectangle((0, top, width, height), fill=(3, 7, 17, 218))
    d.rectangle((0, top, int(width * .22), top + max(9, height // 90)), fill=(225, 35, 48, 255))
    font = get_font(42 if vertical else 32)
    small = get_font(26 if vertical else 20)
    d.text((int(width*.035), top + int(height*.025)), caption[:68], font=font, fill=(255,255,255,255), stroke_width=1, stroke_fill=(0,0,0,255))
    d.text((int(width*.035), height - int(height*.045)), "TREND DUNIYA  •  ताज़ा अपडेट", font=small, fill=(255,215,100,255))
    overlay.save(filename)


def _normalize_video_clip(source, duration, output, vertical, caption):
    size = "1080:1920" if vertical else "1280:720"
    overlay = output.with_name(output.stem + "_lowerthird.png")
    create_lowerthird(caption, vertical, overlay)
    # Use actual moving footage and a news lower-third. No zoompan/still-photo fallback.
    run_command([
        "ffmpeg", "-y", "-stream_loop", "-1", "-i", str(source), "-i", str(overlay), "-t", f"{duration:.3f}",
        "-filter_complex", f"[0:v]scale={size}:force_original_aspect_ratio=increase,crop={size},fps=30[base];[base][1:v]overlay=0:0:format=auto,format=yuv420p[v]",
        "-map", "[v]", "-an", "-c:v", "libx264", "-preset", "veryfast", "-crf", "24", str(output)
    ])


def render_animated_video(narration, scenes, video_infos, audio_file, output_file, vertical=False):
    total_audio = audio_duration(audio_file)
    scenes = [x for x in scenes if isinstance(x, dict)] or [{"caption": x} for x in split_narration(narration, 100)]
    scenes = scenes[:18]
    weights = [max(18, len(str(x.get("caption", "")))) for x in scenes]
    weight_total = sum(weights) or 1
    folder = BASE / (safe_name(output_file.stem) + "_scenes")
    folder.mkdir(exist_ok=True)
    video_clips, sfx_clips = [], []
    for i, scene in enumerate(scenes):
        caption = str(scene.get("caption", "")).strip() or f"खबर का दृश्य {i+1}"
        kind = infer_scene_type(scene)
        duration = max(2.0, total_audio * weights[i] / weight_total)
        clip = folder / f"scene_{i:02d}.mp4"
        item = video_infos[i] if i < len(video_infos) else None
        if item and Path(item["path"]).exists():
            try:
                _normalize_video_clip(item["path"], duration, clip, vertical, caption)
                visual_source = "Commons moving video"
            except Exception as exc:
                print("Video conversion failed; using labelled simulation:", str(exc)[:180])
                create_simulation_video(kind, caption, duration, clip, vertical)
                visual_source = "labelled simulation"
        else:
            create_simulation_video(kind, caption, duration, clip, vertical)
            visual_source = "labelled simulation"
        sfx = folder / f"sfx_{i:02d}.wav"
        create_scene_sfx(kind, duration, sfx)
        video_clips.append(clip); sfx_clips.append(sfx)
        print(f"Scene {i+1}/{len(scenes)} | type={kind} | visual={visual_source} | SFX=generated {kind}")

    concat_video = folder / "video_concat.txt"
    concat_audio = folder / "sfx_concat.txt"
    for listfile, files in ((concat_video, video_clips), (concat_audio, sfx_clips)):
        with listfile.open("w", encoding="utf-8") as f:
            for item in files:
                f.write("file '" + str(item.resolve()).replace("'", "'\\''") + "'\n")
    silent_video = folder / "joined_video.mp4"
    joined_sfx = folder / "joined_sfx.wav"
    run_command(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", str(concat_video), "-c", "copy", str(silent_video)])
    run_command(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", str(concat_audio), "-c", "copy", str(joined_sfx)])
    music_file = folder / "ambient.mp3"
    create_soft_music(music_file, total_audio + 2)
    logo = Path("TrendDuniya_logo.png")
    inputs = ["ffmpeg", "-y", "-i", str(silent_video), "-i", str(audio_file), "-i", str(joined_sfx), "-i", str(music_file)]
    if logo.exists():
        inputs += ["-i", str(logo)]
    if logo.exists():
        filtergraph = "[1:a]volume=1.0,apad[voice];[2:a]volume=0.20[sfx];[3:a]volume=0.045[bed];[voice][sfx][bed]amix=inputs=3:duration=first:dropout_transition=2[a];[4:v]scale=105:-1[logo];[0:v][logo]overlay=W-w-24:24:format=auto[v]"
        maps = ["-map", "[v]", "-map", "[a]"]
    else:
        filtergraph = "[1:a]volume=1.0,apad[voice];[2:a]volume=0.20[sfx];[3:a]volume=0.045[bed];[voice][sfx][bed]amix=inputs=3:duration=first:dropout_transition=2[a]"
        maps = ["-map", "0:v:0", "-map", "[a]"]
    run_command(inputs + ["-filter_complex", filtergraph] + maps + ["-t", f"{total_audio:.3f}", "-c:v", "libx264", "-preset", "veryfast", "-crf", "24", "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", str(output_file)])
    if not output_file.exists() or output_file.stat().st_size < 10000:
        raise RuntimeError("Final video create nahi hui; upload roka gaya.")
    print("Topic-based video created:", output_file)

# ------------------------- thumbnail -------------------------

def make_thumbnail(title, filename):
    image = Image.new("RGB", (1280, 720), (12, 18, 34))
    draw = ImageDraw.Draw(image)
    draw.rectangle((0, 0, 1280, 16), fill=(225, 35, 48))
    draw.text((60, 50), "TREND DUNIYA", font=get_font(58), fill=(255, 65, 75))
    lines = wrap_text(draw, title, get_font(66), 1120)
    y = 245
    for line in lines[:4]:
        draw.text((60, y), line, font=get_font(66), fill="white", stroke_width=2, stroke_fill=(0, 0, 0))
        y += 92
    draw.text((60, 635), "पूरी जानकारी के लिए वीडियो देखें", font=get_font(30), fill=(225, 225, 235))
    image.save(filename, quality=95)

# ------------------------- YouTube -------------------------

def youtube_login():
    if not Path("client_secret.json").exists() or not Path("token.json").exists():
        raise RuntimeError("YouTube client_secret.json ya token.json missing hai.")
    creds = Credentials.from_authorized_user_file(
        "token.json", ["https://www.googleapis.com/auth/youtube.upload"]
    )
    if creds.expired and creds.refresh_token:
        creds.refresh(Request())
    if not creds.valid:
        raise RuntimeError("YouTube token invalid ya expired hai.")
    return build("youtube", "v3", credentials=creds, cache_discovery=False)

def upload_video(youtube, video_file, title, description, tags, is_short=False):
    if not Path(video_file).exists():
        raise RuntimeError("Upload video file nahi mili.")
    clean_tags = [str(tag)[:30] for tag in (tags or [])[:15]]
    if is_short and "#Shorts" not in title:
        title = title[:85] + " #Shorts"
    body = {
        "snippet": {
            "title": title[:100],
            "description": description[:4500],
            "tags": clean_tags,
            "categoryId": "25",
            "defaultLanguage": "hi",
            "defaultAudioLanguage": "hi"
        },
        "status": {"privacyStatus": "public", "selfDeclaredMadeForKids": False}
    }
    media = MediaFileUpload(str(video_file), mimetype="video/mp4", chunksize=8 * 1024 * 1024, resumable=True)
    request = youtube.videos().insert(part="snippet,status", body=body, media_body=media)
    response = None
    while response is None:
        status, response = request.next_chunk()
        if status:
            print("Upload progress:", int(status.progress() * 100), "%")
    video_id = response["id"]
    print("Uploaded:", title, "https://www.youtube.com/watch?v=" + video_id)
    return video_id

# ------------------------- voice + audio helpers -------------------------

async def make_voice(text, output_file):
    """Generate the Hindi female presenter narration using free Edge TTS."""
    narration = str(text or "").strip()
    if not narration:
        raise RuntimeError("Gemini narration empty hai; voice generate nahi ho sakti.")
    output_file = Path(output_file)
    output_file.parent.mkdir(parents=True, exist_ok=True)
    communicate = edge_tts.Communicate(
        text=narration,
        voice=VOICE,
        rate=VOICE_RATE,
        pitch=VOICE_PITCH
    )
    await communicate.save(str(output_file))
    if not output_file.exists() or output_file.stat().st_size < 1000:
        raise RuntimeError("Edge TTS ne valid voice audio create nahi ki.")
    print(f"Hindi female presenter voice created: {output_file}")

def audio_duration(audio_file):
    """Read audio duration through ffprobe; fail early if audio is invalid."""
    result = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration",
         "-of", "default=noprint_wrappers=1:nokey=1", str(audio_file)],
        check=True, capture_output=True, text=True
    )
    try:
        duration = float(result.stdout.strip())
    except (TypeError, ValueError):
        raise RuntimeError(f"Audio duration read nahi hui: {audio_file}")
    if duration <= 0:
        raise RuntimeError("Generated narration audio duration zero hai.")
    return duration

def create_soft_music(filename, duration):
    """Create a subtle royalty-free ambient bed locally with FFmpeg."""
    duration = max(1.0, float(duration))
    run_command([
        "ffmpeg", "-y", "-f", "lavfi",
        "-i", f"sine=frequency=110:sample_rate=44100:duration={duration:.3f}",
        "-af", "volume=0.035,lowpass=f=420,tremolo=f=0.18:d=0.35,afade=t=in:st=0:d=1.2",
        "-ar", "44100", "-ac", "2", str(filename)
    ])

# ------------------------- full daily run -------------------------

def process_video(kind, data, today, topic_title, source_links, vertical):
    audio = BASE / f"{kind}.mp3"
    video = BASE / f"TrendDuniya_{kind.title()}_{today}.mp4"
    asyncio.run(make_voice(data["narration"], audio))
    scenes = data.get("scenes") or [{"caption": p, "visual_search": topic_title} for p in split_narration(data["narration"], 110)]
    video_infos, credits = collect_scene_videos(scenes[:18], topic_title)
    render_animated_video(data["narration"], scenes[:18], video_infos, audio, video, vertical)
    description = data["description"] + "\n\nस्रोत / अधिक जानकारी:\n" + source_links
    if credits:
        description += "\n\nवीडियो श्रेय (Wikimedia Commons):\n" + "\n".join(credits[:18])
    if vertical:
        description += "\n\n#Shorts #TrendDuniya"
    else:
        description += "\n\nTrendDuniya को Subscribe करें।"
    return video, description

def main():
    print("\n========== TREND DUNIYA AI ==========\n")
    today = datetime.date.today().isoformat()
    print("1. Trending topics...")
    topics = get_trending_topics()
    if not topics:
        raise RuntimeError("RSS se koi topic nahi mila.")
    selected = topics[0]
    print("Selected:", selected["category"], "-", selected["title"])

    print("2. Gemini scripts...")
    scripts = make_scripts(selected, topics)
    source_links = "\n".join(x["link"] for x in topics[:8] if x.get("link"))
    with open(BASE / f"scripts_{today}.json", "w", encoding="utf-8") as f:
        json.dump(scripts, f, ensure_ascii=False, indent=2)

    print("3. Short video: voice, free visuals, motion, captions...")
    short_video, short_description = process_video(
        "short", scripts["short"], today, selected["title"], source_links, True
    )

    print("4. Long video: voice, free visuals, motion, captions...")
    long_video, long_description = process_video(
        "long", scripts["long"], today, selected["title"], source_links, False
    )

    thumbnail = BASE / f"thumbnail_{today}.jpg"
    make_thumbnail(scripts["long"]["title"], thumbnail)

    print("5. Connecting YouTube...")
    youtube = youtube_login()

    print("6. Uploading Short...")
    short_id = upload_video(
        youtube, short_video, scripts["short"]["title"], short_description,
        scripts["short"].get("tags", []), True
    )

    print("7. Uploading Long...")
    long_id = upload_video(
        youtube, long_video, scripts["long"]["title"], long_description,
        scripts["long"].get("tags", []), False
    )

    print("8. Uploading thumbnail...")
    try:
        youtube.thumbnails().set(
            videoId=long_id,
            media_body=MediaFileUpload(str(thumbnail), mimetype="image/jpeg")
        ).execute()
        print("Thumbnail uploaded.")
    except Exception as exc:
        print("Thumbnail upload warning:", str(exc))

    print("\n========== PROCESS COMPLETE ==========")
    print("Short: https://www.youtube.com/watch?v=" + short_id)
    print("Long: https://www.youtube.com/watch?v=" + long_id)

if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        print("\nPROCESS FAILED:", str(exc))
        raise
