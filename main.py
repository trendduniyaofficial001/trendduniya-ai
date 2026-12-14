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
 "short": {{"title":"...", "narration":"...", "description":"...", "tags":["..."], "scenes":[{{"caption":"...", "visual_search":"..."} }]}},
 "long": {{"title":"...", "narration":"...", "description":"...", "tags":["..."], "scenes":[{{"caption":"...", "visual_search":"..."} }]}}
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

# ------------------------- free images from Wikimedia Commons -------------------------

def find_commons_image(search_term, index):
    if not search_term:
        return None
    try:
        params = {
            "action": "query", "format": "json", "generator": "search",
            "gsrsearch": search_term, "gsrnamespace": 6, "gsrlimit": 8,
            "prop": "imageinfo", "iiprop": "url|extmetadata", "iiurlwidth": 1600
        }
        data = SESSION.get(WIKIMEDIA_API, params=params, timeout=35).json()
        pages = list(data.get("query", {}).get("pages", {}).values())
        for page in pages:
            info = (page.get("imageinfo") or [{}])[0]
            url = info.get("thumburl") or info.get("url")
            if not url or not re.search(r"\.(jpg|jpeg|png|webp)(?:\?|$)", url, re.I):
                continue
            content = SESSION.get(url, timeout=45)
            content.raise_for_status()
            path = ASSETS / f"commons_{index}.jpg"
            path.write_bytes(content.content)
            meta = info.get("extmetadata", {})
            license_name = meta.get("LicenseShortName", {}).get("value", "Wikimedia Commons")
            artist = re.sub(r"<[^>]+>", "", meta.get("Artist", {}).get("value", "Author not listed"))
            page_url = "https://commons.wikimedia.org/wiki/" + quote(page.get("title", "").replace(" ", "_"))
            return {"path": path, "title": page.get("title", ""), "license": license_name, "artist": artist, "url": page_url}
    except Exception as exc:
        print("Commons image search failed:", str(exc)[:250])
    return None

def collect_scene_images(scenes, fallback_topic):
    found, credits = [], []
    for i, scene in enumerate(scenes):
        term = str(scene.get("visual_search", "")).strip() or fallback_topic
        item = find_commons_image(term, i)
        found.append(item)
        if item:
            credits.append(
                f"{item['title']} — {item['artist']} — {item['license']} — {item['url']}"
            )
        else:
            credits.append(None)
        print("Scene image", i + 1, "found" if item else "animated graphic fallback")
    return found, [x for x in credits if x]

# ------------------------- voice and audio -------------------------

async def make_voice(text, filename):
    speaker = edge_tts.Communicate(
        text=text, voice=VOICE, rate=VOICE_RATE, pitch=VOICE_PITCH, volume="+0%"
    )
    await speaker.save(str(filename))

def audio_duration(filename):
    result = subprocess.check_output([
        "ffprobe", "-v", "error", "-show_entries", "format=duration",
        "-of", "default=noprint_wrappers=1:nokey=1", str(filename)
    ], text=True)
    return float(result.strip())

def create_soft_music(filename, duration):
    # Original, generated low-volume ambient tones; no commercial music track.
    # ffmpeg's sine sources are mixed into a quiet, simple background bed.
    run_command([
        "ffmpeg", "-y",
        "-f", "lavfi", "-i", f"sine=frequency=110:duration={duration}",
        "-f", "lavfi", "-i", f"sine=frequency=164.81:duration={duration}",
        "-filter_complex",
        "[0:a]volume=0.035,lowpass=f=450[a0];[1:a]volume=0.018,lowpass=f=650[a1];[a0][a1]amix=inputs=2:duration=longest,afade=t=in:st=0:d=2,afade=t=out:st=" + str(max(0, duration-3)) + ":d=3",
        "-c:a", "libmp3lame", "-q:a", "7", str(filename)
    ])

# ------------------------- visual scene artwork -------------------------

def make_scene_image(caption, image_info, filename, vertical, scene_no, total):
    width, height = (1080, 1920) if vertical else (1280, 720)
    if image_info:
        try:
            source = Image.open(image_info["path"]).convert("RGB")
            ratio = max(width / source.width, height / source.height)
            source = source.resize((int(source.width * ratio), int(source.height * ratio)), Image.Resampling.LANCZOS)
            left = (source.width - width) // 2
            top = (source.height - height) // 2
            image = source.crop((left, top, left + width, top + height))
            image = ImageEnhance.Color(image).enhance(0.82)
            image = ImageEnhance.Brightness(image).enhance(0.62)
        except Exception:
            image = Image.new("RGB", (width, height), (14, 20, 36))
    else:
        # Original graphic fallback, not a stock image.
        image = Image.new("RGB", (width, height), (12, 18, 34))
        draw0 = ImageDraw.Draw(image)
        for y in range(height):
            shade = int(16 + 20 * y / height)
            draw0.line((0, y, width, y), fill=(shade, shade + 4, shade + 18))
        draw0.ellipse((int(width*.58), int(height*.16), int(width*1.18), int(height*.76)), outline=(130, 35, 48), width=12)
        draw0.ellipse((int(width*.66), int(height*.23), int(width*1.1), int(height*.67)), outline=(55, 75, 110), width=5)

    draw = ImageDraw.Draw(image, "RGBA")
    # Dark lower caption panel and red news accent.
    panel_top = int(height * (0.66 if vertical else 0.62))
    draw.rectangle((0, panel_top, width, height), fill=(5, 8, 18, 205))
    draw.rectangle((0, 0, width, 15), fill=(225, 35, 48, 255))
    title_font = get_font(42 if vertical else 30)
    caption_font = get_font(58 if vertical else 43)
    small_font = get_font(28 if vertical else 22)
    draw.text((48, 45), CHANNEL_NAME.upper(), font=title_font, fill=(255, 75, 82, 255), stroke_width=1)
    draw.text((48, 115), f"TOP STORY  •  {scene_no:02d}/{total:02d}", font=small_font, fill=(235, 235, 245, 240))
    lines = wrap_text(draw, caption, caption_font, width - 100)
    line_h = 82 if vertical else 58
    y = panel_top + 65
    for line in lines[:4]:
        draw.text((50, y), line, font=caption_font, fill=(255, 255, 255, 255), stroke_width=2, stroke_fill=(0, 0, 0, 180))
        y += line_h
    draw.text((48, height - 78), "खबरें • जानकारी • ट्रेंड", font=small_font, fill=(225, 225, 235, 240))
    image.save(filename, quality=92)

def render_animated_video(narration, scenes, image_infos, audio_file, output_file, vertical=False):
    total_audio = audio_duration(audio_file)
    captions = [str(s.get("caption", "")).strip() for s in scenes if str(s.get("caption", "")).strip()]
    if not captions:
        captions = split_narration(narration, 110)
    # Use no more scenes than practical; each segment receives narration-time share.
    captions = captions[:18]
    if len(image_infos) < len(captions):
        image_infos = list(image_infos) + [None] * (len(captions) - len(image_infos))
    weights = [max(12, len(c)) for c in captions]
    weight_total = sum(weights)
    folder = BASE / (safe_name(output_file.stem) + "_frames")
    folder.mkdir(exist_ok=True)
    clips = []
    for i, caption in enumerate(captions):
        duration = max(2.8, total_audio * weights[i] / weight_total)
        still = folder / f"scene_{i:02d}.jpg"
        make_scene_image(caption, image_infos[i], still, vertical, i + 1, len(captions))
        clip = folder / f"clip_{i:02d}.mp4"
        # Gentle Ken Burns zoom/pan; alternating direction keeps scenes alive.
        zoom_expr = "min(zoom+0.0009,1.12)" if i % 2 == 0 else "if(lte(zoom,1.0),1.12,max(1.0,zoom-0.0009))"
        x_expr = "iw/2-(iw/zoom/2)" if i % 2 == 0 else "(iw-iw/zoom)*(on/ max(1,({}*30)))".format(duration)
        vf = (
            f"scale={('1080:1920' if vertical else '1280:720')}:force_original_aspect_ratio=increase,"
            f"crop={('1080:1920' if vertical else '1280:720')},"
            f"zoompan=z='{zoom_expr}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={max(1,int(duration*30))}:s={('1080x1920' if vertical else '1280x720')}:fps=30,"
            "fade=t=in:st=0:d=0.35,fade=t=out:st=" + str(max(0.5, duration-0.35)) + ":d=0.35,format=yuv420p"
        )
        run_command([
            "ffmpeg", "-y", "-loop", "1", "-i", str(still), "-t", f"{duration:.3f}",
            "-vf", vf, "-an", "-c:v", "libx264", "-preset", "veryfast",
            "-pix_fmt", "yuv420p", str(clip)
        ])
        clips.append(clip)

    concat_file = folder / "clips.txt"
    with open(concat_file, "w", encoding="utf-8") as f:
        for clip in clips:
            f.write(f"file '{clip.resolve()}'\n")

    silent_video = folder / "joined.mp4"
    run_command([
        "ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", str(concat_file),
        "-c", "copy", str(silent_video)
    ])

    music_file = folder / "ambient.mp3"
    create_soft_music(music_file, total_audio + 2)
    run_command([
        "ffmpeg", "-y", "-i", str(silent_video), "-i", str(audio_file), "-i", str(music_file),
        "-filter_complex",
        "[1:a]volume=1.0,apad[voice];[2:a]volume=0.12[bg];[voice][bg]amix=inputs=2:duration=first:dropout_transition=2[a]",
        "-map", "0:v:0", "-map", "[a]", "-t", str(total_audio),
        "-c:v", "copy", "-c:a", "aac", "-b:a", "160k",
        "-movflags", "+faststart", str(output_file)
    ])
    if not output_file.exists() or output_file.stat().st_size < 10000:
        raise RuntimeError("Final animated video create nahi hui.")
    print("Animated video created:", output_file)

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

# ------------------------- full daily run -------------------------

def process_video(kind, data, today, topic_title, source_links, vertical):
    audio = BASE / f"{kind}.mp3"
    video = BASE / f"TrendDuniya_{kind.title()}_{today}.mp4"
    asyncio.run(make_voice(data["narration"], audio))
    scenes = data.get("scenes") or [{"caption": p, "visual_search": topic_title} for p in split_narration(data["narration"], 110)]
    images, credits = collect_scene_images(scenes[:18], topic_title)
    render_animated_video(data["narration"], scenes[:18], images, audio, video, vertical)
    description = data["description"] + "\n\nस्रोत / अधिक जानकारी:\n" + source_links
    if credits:
        description += "\n\nचित्र श्रेय (Wikimedia Commons):\n" + "\n".join(credits[:18])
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