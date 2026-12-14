# TrendDuniya - automatic Hindi Shorts + Long videos
# Python 3.11 | Free workflow tools: Google News RSS, Gemini API, Edge TTS, FFmpeg, Wikimedia Commons

import os
import re
import json
import time
import html
import asyncio
import random
import subprocess
from pathlib import Path
from urllib.parse import quote

import requests
import feedparser
import edge_tts
from PIL import Image, ImageDraw, ImageFont, ImageFilter

from google.oauth2.credentials import Credentials
from google.auth.transport.requests import Request
from googleapiclient.discovery import build
from googleapiclient.http import MediaFileUpload

CHANNEL_NAME = "TrendDuniya"
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "").strip()
GEMINI_MODEL = os.getenv("GEMINI_MODEL", "gemini-3.8-flash").strip()
VOICE = os.getenv("TTS_VOICE", "hi-IN-SwaraNeural")
VOICE_RATE = os.getenv("TTS_RATE", "+12%")
SHORT_PRIVACY = os.getenv("SHORT_PRIVACY", "public")
LONG_PRIVACY = os.getenv("LONG_PRIVACY", "public")

BASE = Path(__file__).resolve().parent
OUT = BASE / "output"
ASSETS = OUT / "assets"
LOGO_PATH = BASE / "TrendDuniya_logo.png"
OUT.mkdir(exist_ok=True)
ASSETS.mkdir(exist_ok=True)

SCOPES = ["https://www.googleapis.com/auth/youtube.upload"]

FEEDS = {
    "Top News": "https://news.google.com/rss?hl=hi-IN&gl=IN&ceid=IN:hi",
    "Technology & AI": "https://news.google.com/rss/search?q=technology+OR+AI&hl=hi-IN&gl=IN&ceid=IN:hi",
    "Entertainment": "https://news.google.com/rss/headlines/section/topic/ENTERTAINMENT?hl=hi-IN&gl=IN&ceid=IN:hi",
    "Sports": "https://news.google.com/rss/headlines/section/topic/SPORTS?hl=hi-IN&gl=IN&ceid=IN:hi",
    "Education": "https://news.google.com/rss/search?q=education&hl=hi-IN&gl=IN&ceid=IN:hi",
    "Science & Facts": "https://news.google.com/rss/search?q=science+OR+space&hl=hi-IN&gl=IN&ceid=IN:hi",
}


def run_cmd(command):
    result = subprocess.run(command, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    if result.returncode != 0:
        raise RuntimeError("Command failed:\n" + " ".join(command) + "\n" + result.stderr[-4000:])
    return result.stdout.strip()


def clean_text(value):
    value = html.unescape(re.sub(r"<[^>]+>", " ", str(value or "")))
    return re.sub(r"\s+", " ", value).strip()


def get_topics():
    topics = []
    for category, url in FEEDS.items():
        try:
            feed = feedparser.parse(url)
            for entry in feed.entries[:8]:
                title = clean_text(entry.get("title", ""))
                summary = clean_text(entry.get("summary", ""))
                link = entry.get("link", "")
                if title:
                    topics.append({"category": category, "title": title, "summary": summary[:900], "link": link})
        except Exception as exc:
            print(f"RSS warning [{category}]: {exc}")
    if not topics:
        raise RuntimeError("Google News RSS se koi topic nahi mila. RSS connection baad mein retry karein.")
    # Keep a good spread and avoid repeating identical headlines within one run.
    unique = []
    seen = set()
    for item in topics:
        key = item["title"].lower()
        if key not in seen:
            seen.add(key)
            unique.append(item)
    return unique


def choose_topic(topics):
    # Prefer the first available recent RSS headline; rotate category preference naturally.
    return topics[0]


def parse_json_response(text):
    text = (text or "").strip()
    text = re.sub(r"^```(?:json)?\s*", "", text, flags=re.I)
    text = re.sub(r"\s*```$", "", text)
    start, end = text.find("{"), text.rfind("}")
    if start < 0 or end <= start:
        raise ValueError("Gemini ne valid JSON object nahi diya: " + text[:500])
    return json.loads(text[start:end + 1])


def ask_gemini(topic, all_topics):
    if not GEMINI_API_KEY:
        raise RuntimeError("GEMINI_API_KEY GitHub Secret nahi mila.")

    headline_lines = "\n".join(
        "- " + item["category"] + ": " + item["title"] + " | " + item["summary"][:260]
        for item in all_topics[:12]
    )

    # JSON braces are deliberately avoided in the f-string prompt example to prevent brace syntax errors.
    prompt = f"""
आप TrendDuniya हिंदी न्यूज़ चैनल के लेखक हैं। नीचे दिए गए RSS स्रोतों के आधार पर एक ही चुने हुए विषय पर दो अलग स्क्रिप्ट लिखें। भाषा साफ़, स्वाभाविक और बोलने योग्य हिंदी हो। महिला न्यूज़ प्रेज़ेंटर के लिए छोटे वाक्य लिखें।

मुख्य विषय: {topic['title']}
श्रेणी: {topic['category']}
RSS सारांश: {topic['summary']}
स्रोत लिंक: {topic['link']}

दूसरे उपलब्ध ट्रेंड:
{headline_lines}

आवश्यकताएँ:
1. short narration 45-60 सेकंड का हो। पहले 3 सेकंड में मजबूत लेकिन तथ्य-आधारित hook हो।
2. long narration लगभग 3-5 मिनट का हो। संदर्भ, उपलब्ध तथ्य, प्रभाव, निष्कर्ष और स्वाभाविक transitions हों।
3. RSS में उपलब्ध जानकारी से आगे बढ़कर अपुष्ट तथ्य न गढ़ें। तारीख/आंकड़ा तभी लिखें जब RSS सामग्री में मौजूद हो। अनुमान को तथ्य न बताएं।
4. हर स्क्रिप्ट को 5-10 visual scenes में बाँटें। हर scene में छोटा हिंदी caption और सरल English visual_search शब्दसमूह हो।
5. title, narration, description, tags और scenes दोनों स्क्रिप्ट में दें। tags array हो। scenes array हो।
6. केवल valid JSON लौटाएँ। Markdown fences या अतिरिक्त टिप्पणी न दें।
7. JSON की संरचना में top-level keys short और long हों। हर एक के अंदर title, narration, description, tags, scenes हों। हर scene के अंदर caption और visual_search हों।
"""

    models = [GEMINI_MODEL, "gemini-3.6-flash", "gemini-3.5-flash-lite"]
    last_error = "unknown error"
    for model in dict.fromkeys(models):
        endpoint = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent?key={GEMINI_API_KEY}"
        payload = {
            "contents": [{"parts": [{"text": prompt}]}],
            "generationConfig": {"temperature": 0.7, "responseMimeType": "application/json", "maxOutputTokens": 12000},
        }
        for attempt in range(3):
            try:
                response = requests.post(endpoint, json=payload, timeout=120)
                if response.status_code in (429, 500, 502, 503, 504):
                    last_error = f"{model}: HTTP {response.status_code} {response.text[:500]}"
                    time.sleep(5 * (attempt + 1))
                    continue
                if not response.ok:
                    last_error = f"{model}: HTTP {response.status_code} {response.text[:1000]}"
                    break
                data = response.json()
                text = data["candidates"][0]["content"]["parts"][0]["text"]
                result = parse_json_response(text)
                validate_scripts(result)
                print(f"Gemini model used: {model}")
                return result
            except Exception as exc:
                last_error = f"{model}: {exc}"
                time.sleep(3)
    raise RuntimeError("All Gemini attempts failed: " + last_error)


def validate_scripts(result):
    for kind in ("short", "long"):
        block = result.get(kind)
        if not isinstance(block, dict):
            raise ValueError(f"Gemini response me {kind} object missing hai.")
        for field in ("title", "narration", "description"):
            if not isinstance(block.get(field), str) or not block[field].strip():
                raise ValueError(f"Gemini response me {kind}.{field} missing hai.")
        if not isinstance(block.get("tags"), list):
            block["tags"] = ["TrendDuniya", "Hindi News"]
        if not isinstance(block.get("scenes"), list) or len(block["scenes"]) < 3:
            raise ValueError(f"Gemini response me {kind}.scenes valid array nahi hai.")
        block["scenes"] = [
            {"caption": clean_text(scene.get("caption", "खास अपडेट")),
             "visual_search": clean_text(scene.get("visual_search", "news background"))}
            for scene in block["scenes"] if isinstance(scene, dict)
        ][:10]
        if len(block["scenes"]) < 3:
            raise ValueError(f"Gemini response me {kind} ke scenes kam hain.")


def find_font():
    candidates = [
        "/usr/share/fonts/truetype/noto/NotoSansDevanagari-Regular.ttf",
        "/usr/share/fonts/truetype/noto/NotoSansDevanagariUI-Regular.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
    ]
    for path in candidates:
        if Path(path).exists():
            return path
    return None

FONT_PATH = find_font()


def get_font(size):
    try:
        return ImageFont.truetype(FONT_PATH, size) if FONT_PATH else ImageFont.load_default()
    except Exception:
        return ImageFont.load_default()


def wrap_text(draw, text, font, max_width):
    words = str(text).split()
    lines, current = [], ""
    for word in words:
        test = (current + " " + word).strip()
        if draw.textbbox((0, 0), test, font=font)[2] <= max_width or not current:
            current = test
        else:
            lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


def find_wikimedia_image(search_term, output_path):
    """Download a real, freely licensed photo from Wikimedia Commons."""
    terms = []
    for term in (search_term, re.sub(r"\b(photo|image|picture|background|illustration|graphic)\b", "", search_term, flags=re.I).strip(), "news event photography"):
        term = clean_text(term)
        if term and term.lower() not in [x.lower() for x in terms]:
            terms.append(term)

    headers = {"User-Agent": "TrendDuniyaBot/1.1 (automated video visual search)"}
    api = "https://commons.wikimedia.org/w/api.php"
    for term in terms:
        try:
            params = {
                "action": "query", "format": "json", "generator": "search",
                "gsrsearch": term + " filetype:bitmap", "gsrnamespace": 6,
                "gsrlimit": 12, "prop": "imageinfo", "iiprop": "url|extmetadata",
                "iiurlwidth": 1600,
            }
            response = requests.get(api, params=params, headers=headers, timeout=30)
            response.raise_for_status()
            pages = list(response.json().get("query", {}).get("pages", {}).values())
            random.shuffle(pages)
            for page in pages:
                info = (page.get("imageinfo") or [{}])[0]
                url = info.get("thumburl") or info.get("url")
                if not url:
                    continue
                image_response = requests.get(url, headers=headers, timeout=35)
                image_response.raise_for_status()
                content = image_response.content
                if len(content) < 12000:
                    continue
                Path(output_path).write_bytes(content)
                meta = info.get("extmetadata", {})
                artist = clean_text(meta.get("Artist", {}).get("value", "Wikimedia Commons"))
                license_name = clean_text(meta.get("LicenseShortName", {}).get("value", "license details on Wikimedia Commons"))
                page_url = page.get("canonicalurl", "https://commons.wikimedia.org/")
                print(f"PHOTO OK: {term} | {license_name} | {artist[:100]} | {page_url}")
                return str(output_path)
        except Exception as exc:
            print(f"Photo search warning [{term}]: {exc}")
    return None



def find_commons_media(search_term, media_kind, output_path):
    """Find a freely licensed video or audio asset on Wikimedia Commons."""
    query_type = "video" if media_kind == "video" else "audio"
    headers = {"User-Agent": "TrendDuniyaBot/1.2 (automated educational news video)"}
    api = "https://commons.wikimedia.org/w/api.php"
    terms = [clean_text(search_term), clean_text(re.sub(r"\b(news|event|footage|clip|sound|effect)\b", "", search_term, flags=re.I))]
    for term in dict.fromkeys(t for t in terms if t):
        try:
            params = {"action":"query", "format":"json", "generator":"search",
                      "gsrsearch":f"{term} filetype:{query_type}", "gsrnamespace":6,
                      "gsrlimit":10, "prop":"imageinfo", "iiprop":"url|extmetadata"}
            data=requests.get(api, params=params, headers=headers, timeout=25)
            data.raise_for_status()
            pages=list(data.json().get("query",{}).get("pages",{}).values())
            random.shuffle(pages)
            for page in pages:
                info=(page.get("imageinfo") or [{}])[0]
                url=info.get("url")
                if not url: continue
                r=requests.get(url, headers=headers, timeout=60, stream=True)
                r.raise_for_status()
                with open(output_path,"wb") as f:
                    for chunk in r.iter_content(1024*256):
                        if chunk: f.write(chunk)
                if Path(output_path).stat().st_size < 30000:
                    Path(output_path).unlink(missing_ok=True); continue
                ext=clean_text(info.get("mime", ""))
                print(f"{media_kind.upper()} ASSET: {term} | {page.get('title','')} | {url}")
                return str(output_path)
        except Exception as exc:
            print(f"Commons {media_kind} search warning [{term}]: {exc}")
    return None


def scene_sound_query(scene):
    text=(scene.get("visual_search","")+" "+scene.get("caption","")).lower()
    rules=[
        (("rain","बारिश","storm","monsoon"),"rain falling sound"),
        (("thunder","lightning","बिजली"),"thunderstorm thunder sound"),
        (("fire","आग","burning"),"fire crackling sound"),
        (("waterfall","झरना","river","flood","पानी"),"waterfall flowing water sound"),
        (("earthquake","भूकंप"),"earthquake rumbling sound effect"),
        (("space","earth","sun","planet","सूर्य","पृथ्वी"),"space ambient sound"),
        (("wind","हवा"),"strong wind blowing sound"),
    ]
    for words, query in rules:
        if any(word in text for word in words): return query
    return "news ambience sound effect"

def make_background(path, size, seed_text):
    """Use the downloaded photograph as the actual scene, not a blurred backdrop."""
    width, height = size
    if not path or not Path(path).exists():
        raise RuntimeError("Real photo nahi mili. Text-only background banane ke bajay run roka gaya.")
    try:
        image = Image.open(path).convert("RGB")
        ratio = max(width / image.width, height / image.height)
        image = image.resize((int(image.width * ratio), int(image.height * ratio)), Image.Resampling.LANCZOS)
        left = max(0, (image.width - width) // 2)
        top = max(0, (image.height - height) // 2)
        image = image.crop((left, top, left + width, top + height))
    except Exception as exc:
        raise RuntimeError(f"Downloaded photo open nahi hui: {exc}")

    # Darken the photograph only enough to keep Hindi captions readable.
    shade = Image.new("RGBA", size, (0, 0, 0, 72))
    image = Image.alpha_composite(image.convert("RGBA"), shade)
    return image


def create_scene_image(scene, title, index, total, output_path, size):
    width, height = size
    search = scene.get("visual_search", "news event photography")
    photo_path = ASSETS / f"visual_{index}_{width}.jpg"
    downloaded = find_wikimedia_image(search, photo_path)
    if not downloaded:
        # Try the story title as a second search before failing; never silently make a text-only scene.
        downloaded = find_wikimedia_image(title + " news photography", photo_path)
    if not downloaded:
        raise RuntimeError(f"Scene {index} ke liye real photo nahi mili: {search}")

    image = make_background(downloaded, size, search)
    draw = ImageDraw.Draw(image, "RGBA")

    # Brand strip.
    header_h = int(height * 0.085)
    draw.rectangle((0, 0, width, header_h), fill=(125, 8, 22, 220))
    brand_font = get_font(max(22, int(width * 0.038)))
    draw.text((int(width * 0.05), int(header_h * 0.22)), CHANNEL_NAME.upper(), font=brand_font, fill=(255, 255, 255, 255))
    counter = f"{index}/{total}"
    counter_font = get_font(max(18, int(width * 0.028)))
    box = draw.textbbox((0, 0), counter, font=counter_font)
    draw.text((width - (box[2] - box[0]) - int(width * 0.05), int(header_h * 0.27)), counter, font=counter_font, fill=(255, 240, 240, 255))

    # Small headline at the top so the photo remains the main visual.
    title_font = get_font(max(25, int(width * (0.040 if height > width else 0.040))))
    caption_font = get_font(max(34, int(width * (0.060 if height > width else 0.052))))
    margin = int(width * 0.055)
    title_lines = wrap_text(draw, title, title_font, width - 2 * margin)[:2]
    title_y = header_h + int(height * 0.035)
    title_panel_h = int(height * (0.15 if height > width else 0.22))
    draw.rounded_rectangle((margin - 10, title_y - 10, width - margin + 10, title_y + title_panel_h), radius=22, fill=(0, 0, 0, 125))
    for line in title_lines:
        draw.text((margin, title_y), line, font=title_font, fill=(255, 255, 255, 255), stroke_width=1, stroke_fill=(0, 0, 0, 220))
        title_y += int(title_font.size * 1.3)

    # Bold lower-third caption; photograph remains visible behind it.
    caption_lines = wrap_text(draw, scene.get("caption", "खास अपडेट"), caption_font, width - 2 * margin)[:3]
    line_h = int(caption_font.size * 1.35)
    panel_h = len(caption_lines) * line_h + int(height * 0.055)
    panel_top = height - int(height * 0.19) - panel_h
    panel_top = max(int(height * 0.55), panel_top)
    panel_bottom = min(height - int(height * 0.07), panel_top + panel_h)
    draw.rounded_rectangle((margin - 12, panel_top, width - margin + 12, panel_bottom), radius=26, fill=(135, 8, 24, 225), outline=(255, 255, 255, 180), width=2)
    y = panel_top + int(height * 0.025)
    for line in caption_lines:
        draw.text((margin, y), line, font=caption_font, fill=(255, 255, 255, 255), stroke_width=1, stroke_fill=(0, 0, 0, 180))
        y += line_h

    footer_font = get_font(max(17, int(width * 0.024)))
    draw.text((margin, height - int(height * 0.055)), "पूरी खबर के लिए जुड़े रहें | TrendDuniya", font=footer_font, fill=(255, 255, 255, 245), stroke_width=1, stroke_fill=(0, 0, 0, 200))
    image.convert("RGB").save(output_path, quality=94)
    return output_path


def audio_duration(path):
    value = run_cmd(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "default=noprint_wrappers=1:nokey=1", str(path)])
    return float(value)


async def make_voice(text, output_path):
    communicate = edge_tts.Communicate(text=text, voice=VOICE, rate=VOICE_RATE, volume="+0%")
    await communicate.save(str(output_path))


def render_video(script, kind, topic_title):
    short = kind == "short"
    size = (1080, 1920) if short else (1280, 720)
    fps = 25
    tag = "short" if short else "long"
    audio_path = OUT / f"{tag}_voice.mp3"
    asyncio.run(make_voice(script["narration"], audio_path))
    total_audio = audio_duration(audio_path)
    scenes = script["scenes"][:10]
    transition = 0.45 if len(scenes) > 1 else 0.0
    segment_seconds = (total_audio + transition * (len(scenes) - 1)) / len(scenes)
    clip_paths = []

    for index, scene in enumerate(scenes, start=1):
        clip_path = OUT / f"{tag}_scene_{index:02d}.mp4"
        # First try a real moving clip matching this scene; use a photo only if Commons has no clip.
        video_path = ASSETS / f"{tag}_visual_{index:02d}.webm"
        found_video = find_commons_media(scene.get("visual_search", "news footage"), "video", video_path)
        if found_video:
            vf = (f"scale={size[0]}:{size[1]}:force_original_aspect_ratio=increase,"
                  f"crop={size[0]}:{size[1]},fps={fps},setsar=1,"
                  f"fade=t=in:st=0:d=0.25,format=yuv420p")
            run_cmd(["ffmpeg","-y","-stream_loop","-1","-i",found_video,"-t",f"{segment_seconds:.3f}",
                     "-vf",vf,"-an","-c:v","libx264","-preset","veryfast","-crf","24",
                     "-pix_fmt","yuv420p","-r",str(fps),str(clip_path)])
        else:
            image_path = OUT / f"{tag}_scene_{index:02d}.jpg"
            create_scene_image(scene, script["title"], index, len(scenes), image_path, size)
            frames = max(25, int(segment_seconds * fps))
            zoom = "min(zoom+0.00045,1.08)" if index % 2 else "max(zoom-0.00025,1.0)"
            vf = (f"zoompan=z='{zoom}':d={frames}:x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':"
                  f"s={size[0]}x{size[1]}:fps={fps},fade=t=in:st=0:d=0.25,format=yuv420p")
            run_cmd(["ffmpeg","-y","-loop","1","-i",str(image_path),"-vf",vf,"-t",f"{segment_seconds:.3f}",
                     "-an","-c:v","libx264","-preset","veryfast","-crf","23","-pix_fmt","yuv420p",
                     "-r",str(fps),str(clip_path)])
        clip_paths.append(clip_path)

    # Join scenes with visible cross-fade transitions instead of a plain hard cut.
    if len(clip_paths) == 1:
        silent_path = clip_paths[0]
    else:
        inputs = []
        for clip in clip_paths:
            inputs.extend(["-i", str(clip)])
        filters = []
        previous = "[0:v]"
        for i in range(1, len(clip_paths)):
            output_label = f"[xf{i}]"
            offset = segment_seconds * i - transition * i
            filters.append(f"{previous}[{i}:v]xfade=transition=fade:duration={transition}:offset={offset:.3f}{output_label}")
            previous = output_label
        silent_path = OUT / f"{tag}_silent.mp4"
        run_cmd(["ffmpeg", "-y", *inputs, "-filter_complex", ";".join(filters),
                 "-map", previous, "-an", "-c:v", "libx264", "-preset", "veryfast",
                 "-crf", "23", "-pix_fmt", "yuv420p", "-r", str(fps), str(silent_path)])

    final_path = OUT / f"TrendDuniya_{tag}.mp4"

    # Add a quiet, topic-matched ambience/effect track beneath the Hindi narration.
    # If a free sound effect cannot be found, narration still renders normally.
    sound_paths=[]
    for index, scene in enumerate(scenes, start=1):
        sound_path=ASSETS / f"{tag}_sound_{index:02d}.ogg"
        if find_commons_media(scene_sound_query(scene), "audio", sound_path):
            sound_paths.append(sound_path)
        else:
            sound_paths.append(None)
    valid_sounds=[x for x in sound_paths if x]
    mix_audio=audio_path
    if valid_sounds:
        # Loop the available ambient effect under the narration; keep it quiet.
        effects=OUT / f"{tag}_effects.m4a"
        effect_inputs=[]
        for item in valid_sounds: effect_inputs += ["-i",str(item)]
        labels="".join(f"[{i}:a]" for i in range(len(valid_sounds)))
        filter_audio=f"{labels}concat=n={len(valid_sounds)}:v=0:a=1,volume=0.16[fx]"
        run_cmd(["ffmpeg","-y",*effect_inputs,"-filter_complex",filter_audio,"-t",f"{total_audio:.3f}",
                 "-c:a","aac",str(effects)])
        mix_audio=OUT / f"{tag}_mixed_audio.m4a"
        run_cmd(["ffmpeg","-y","-i",str(audio_path),"-i",str(effects),"-filter_complex",
                 "[0:a]volume=1.0[voice];[1:a]volume=0.22[fx];[voice][fx]amix=inputs=2:duration=first:dropout_transition=2[a]",
                 "-map","[a]","-c:a","aac","-b:a","160k",str(mix_audio)])

    if LOGO_PATH.exists():
        # Add the supplied TrendDuniya emblem as a persistent corner watermark.
        # The logo is kept small and semi-transparent so it does not dominate the news visuals.
        logo_width = 112 if short else 104
        logo_y = 118 if short else 92
        filter_graph = (
            f"[1:v]scale={logo_width}:{logo_width},format=rgba,"
            "colorchannelmixer=aa=0.88[brand];"
            f"[0:v][brand]overlay=x=W-w-30:y={logo_y}:format=auto[v]"
        )
        run_cmd([
            "ffmpeg", "-y", "-i", str(silent_path), "-loop", "1", "-i", str(LOGO_PATH),
            "-i", str(mix_audio), "-filter_complex", filter_graph,
            "-map", "[v]", "-map", "2:a:0", "-c:v", "libx264", "-preset", "veryfast",
            "-crf", "22", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "128k",
            "-shortest", "-movflags", "+faststart", str(final_path)
        ])
    else:
        print("LOGO WARNING: TrendDuniya_logo.png repo ke root mein nahi mili; watermark skip hua.")
        run_cmd([
            "ffmpeg", "-y", "-i", str(silent_path), "-i", str(audio_path),
            "-map", "0:v:0", "-map", "1:a:0", "-c:v", "copy", "-c:a", "aac",
            "-b:a", "128k", "-shortest", "-movflags", "+faststart", str(final_path)
        ])
    return final_path


def make_thumbnail(script):
    size = (1280, 720)
    thumb_photo = find_wikimedia_image(script["title"] + " news photography", ASSETS / "thumbnail_visual.jpg")
    if not thumb_photo:
        raise RuntimeError("Thumbnail ke liye real photo nahi mili.")
    image = make_background(thumb_photo, size, "news")
    draw = ImageDraw.Draw(image)
    draw.rectangle((0, 0, 1280, 105), fill=(145, 5, 25, 240))
    draw.text((60, 25), "TREND DUNIYA", font=get_font(52), fill="white")
    title_font = get_font(66)
    lines = wrap_text(draw, script["title"], title_font, 1120)[:4]
    y = 230
    for line in lines:
        draw.text((64, y), line, font=title_font, fill="white", stroke_width=2, stroke_fill=(0, 0, 0))
        y += 88
    path = OUT / "thumbnail.jpg"
    image.convert("RGB").save(path, quality=92)
    return path


def youtube_service():
    token_path = BASE / "token.json"
    client_path = BASE / "client_secret.json"
    if not token_path.exists() or not client_path.exists():
        raise RuntimeError("client_secret.json ya token.json nahi mila. GitHub Secrets check karein.")
    token_data = json.loads(token_path.read_text(encoding="utf-8"))
    credentials = Credentials.from_authorized_user_info(token_data, SCOPES)
    if credentials.expired and credentials.refresh_token:
        credentials.refresh(Request())
        token_path.write_text(credentials.to_json(), encoding="utf-8")
    if not credentials.valid:
        raise RuntimeError("YouTube token valid nahi hai. Naya OAuth token banana padega.")
    return build("youtube", "v3", credentials=credentials, cache_discovery=False)


def upload_video(service, video_path, script, kind):
    title = clean_text(script["title"])
    if kind == "short" and "#Shorts" not in title:
        title = (title[:85] + " #Shorts").strip()
    tags = [clean_text(tag).replace("#", "") for tag in script.get("tags", []) if clean_text(tag)]
    tags = list(dict.fromkeys((tags + ["TrendDuniya", "Hindi News", "Shorts" if kind == "short" else "News"])[:20]))
    body = {
        "snippet": {
            "title": title[:100],
            "description": (clean_text(script["description"]) + "\n\nस्रोत: Google News RSS\n\n#TrendDuniya #HindiNews")[:5000],
            "tags": tags,
            "categoryId": "25",
            "defaultLanguage": "hi",
            "defaultAudioLanguage": "hi",
        },
        "status": {"privacyStatus": SHORT_PRIVACY if kind == "short" else LONG_PRIVACY, "selfDeclaredMadeForKids": False},
    }
    media = MediaFileUpload(str(video_path), chunksize=-1, resumable=True, mimetype="video/mp4")
    request = service.videos().insert(part="snippet,status", body=body, media_body=media)
    response = None
    while response is None:
        status, response = request.next_chunk()
        if status:
            print(f"Upload {kind}: {int(status.progress() * 100)}%")
    video_id = response.get("id")
    print(f"Uploaded {kind}: https://www.youtube.com/watch?v={video_id}")
    return video_id


def upload_thumbnail(service, video_id, path):
    try:
        service.thumbnails().set(videoId=video_id, media_body=MediaFileUpload(str(path), mimetype="image/jpeg")).execute()
    except Exception as exc:
        print("Thumbnail warning (video upload successful ho sakta hai):", exc)


def main():
    print("=" * 48)
    print("TREND DUNIYA - HINDI AI NEWS VIDEO")
    print("=" * 48)
    topics = get_topics()
    topic = choose_topic(topics)
    print("Selected topic:", topic["title"])
    scripts = ask_gemini(topic, topics)

    short_video = render_video(scripts["short"], "short", topic["title"])
    long_video = render_video(scripts["long"], "long", topic["title"])
    thumbnail = make_thumbnail(scripts["long"])

    # Keep generated scripts locally in the Actions artifact workspace for debugging.
    (OUT / "scripts.json").write_text(json.dumps(scripts, ensure_ascii=False, indent=2), encoding="utf-8")

    service = youtube_service()
    short_id = upload_video(service, short_video, scripts["short"], "short")
    long_id = upload_video(service, long_video, scripts["long"], "long")
    upload_thumbnail(service, long_id, thumbnail)

    print("DONE - both videos uploaded")
    print("Short:", f"https://www.youtube.com/watch?v={short_id}")
    print("Long:", f"https://www.youtube.com/watch?v={long_id}")


if __name__ == "__main__":
    main()
