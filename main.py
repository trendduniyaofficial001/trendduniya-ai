import os
import re
import json
import html
import asyncio
import datetime
import subprocess
import textwrap
from pathlib import Path
from urllib.parse import urlparse

import requests
import feedparser
import edge_tts
from PIL import Image, ImageDraw, ImageFont

from google.oauth2.credentials import Credentials
from google.auth.transport.requests import Request
from googleapiclient.discovery import build
from googleapiclient.http import MediaFileUpload


# ==========================================
# TREND DUNIYA - FREE AUTOMATION
# ==========================================

CHANNEL_NAME = "TrendDuniya"
GEMINI_MODEL = os.getenv("GEMINI_MODEL", "gemini-3.8-flash")
VOICE = "hi-IN-SwaraNeural"

BASE = Path("output")
BASE.mkdir(exist_ok=True)

FEEDS = {
    "Top News": "https://news.google.com/rss?hl=hi-IN&gl=IN&ceid=IN:hi",
    "Technology & AI": "https://news.google.com/rss/search?q=Technology+OR+Artificial+Intelligence&hl=hi-IN&gl=IN&ceid=IN:hi",
    "Entertainment": "https://news.google.com/rss/search?q=Entertainment&hl=hi-IN&gl=IN&ceid=IN:hi",
    "Sports": "https://news.google.com/rss/search?q=Sports&hl=hi-IN&gl=IN&ceid=IN:hi",
    "Education": "https://news.google.com/rss/search?q=Education&hl=hi-IN&gl=IN&ceid=IN:hi",
    "Science & Facts": "https://news.google.com/rss/search?q=Science+OR+Space&hl=hi-IN&gl=IN&ceid=IN:hi"
}


def run_command(command):
    subprocess.run(command, check=True)


def get_font(size):
    possible = [
        "/usr/share/fonts/truetype/noto/NotoSansDevanagari-Regular.ttf",
        "/usr/share/fonts/truetype/noto/NotoSansDevanagariUI-Regular.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
    ]

    for path in possible:
        if os.path.exists(path):
            return ImageFont.truetype(path, size)

    raise RuntimeError("Hindi font nahi mila. Workflow me fonts-noto-core install hona chahiye.")


# ==========================================
# 1. TRENDING TOPICS
# ==========================================

def get_trending_topics():
    topics = []
    seen = set()

    for category, url in FEEDS.items():
        try:
            feed = feedparser.parse(url)

            for entry in feed.entries[:5]:
                title = html.unescape(entry.get("title", "")).strip()
                link = entry.get("link", "")
                summary = html.unescape(
                    re.sub(r"<[^>]+>", " ", entry.get("summary", ""))
                ).strip()

                key = title.lower()

                if title and key not in seen:
                    seen.add(key)
                    topics.append({
                        "category": category,
                        "title": title,
                        "summary": summary[:1200],
                        "link": link,
                        "published": entry.get("published", "")
                    })

        except Exception as error:
            print("RSS error:", category, str(error))

    return topics


# ==========================================
# 2. GEMINI AI SCRIPT GENERATION
# ==========================================

def ask_gemini(prompt):
    import time

    api_key = os.getenv("GEMINI_API_KEY")

    if not api_key:
        raise RuntimeError("GEMINI_API_KEY GitHub Secret nahi mila.")

    models = [
        GEMINI_MODEL,
        "gemini-3.5-flash-lite"
    ]

    last_error = ""

    for model in dict.fromkeys(models):
        url = (
            "https://generativelanguage.googleapis.com/v1beta/"
            f"models/{model}:generateContent"
        )

        payload = {
            "contents": [{
                "parts": [{"text": prompt}]
            }],
            "generationConfig": {
                "temperature": 0.7,
                "responseMimeType": "application/json",
                "maxOutputTokens": 12000
            }
        }

        for attempt in range(3):
            try:
                print(f"Gemini model: {model}, attempt: {attempt + 1}")

                response = requests.post(
                    url,
                    headers={
                        "x-goog-api-key": api_key,
                        "Content-Type": "application/json"
                    },
                    json=payload,
                    timeout=180
                )

                if response.ok:
                    data = response.json()
                    result = data["candidates"][0]["content"]["parts"][0]["text"]
                    return json.loads(result)

                last_error = (
                    f"Model {model}: HTTP {response.status_code}: "
                    + response.text[:1000]
                )

                if response.status_code not in (429, 500, 502, 503, 504):
                    break

            except Exception as error:
                last_error = str(error)

            if attempt < 2:
                wait = 15 * (attempt + 1)
                print(f"Retrying after {wait} seconds...")
                time.sleep(wait)

        print(f"Trying next model: {model}")

    raise RuntimeError("All Gemini attempts failed: " + last_error)

    url = (
        "https://generativelanguage.googleapis.com/v1beta/"
        f"models/{GEMINI_MODEL}:generateContent"
    )

    payload = {
        "contents": [{
            "parts": [{"text": prompt}]
        }],
        "generationConfig": {
            "temperature": 0.7,
            "responseMimeType": "application/json",
            "maxOutputTokens": 12000
        }
    }

    response = requests.post(
        url,
        headers={
            "x-goog-api-key": api_key,
            "Content-Type": "application/json"
        },
        json=payload,
        timeout=180
    )

    if not response.ok:
        raise RuntimeError(
            f"Gemini API error {response.status_code}: {response.text[:1500]}"
        )

    data = response.json()

    try:
        result = data["candidates"][0]["content"]["parts"][0]["text"]
        return json.loads(result)
    except Exception:
        raise RuntimeError(
            "Gemini ka response valid JSON nahi tha: "
            + json.dumps(data, ensure_ascii=False)[:1500]
        )


def make_scripts(topic, all_topics):
    headlines = "\n".join(
        f"- {item['category']}: {item['title']} | {item['summary']}"
        for item in all_topics[:12]
    )

    prompt = f"""
आप TrendDuniya नाम के हिंदी YouTube चैनल के लेखक हैं।

आज का चुना हुआ विषय:
श्रेणी: {topic['category']}
हेडलाइन: {topic['title']}
RSS जानकारी: {topic['summary']}
मूल स्रोत लिंक: {topic['link']}

अन्य उपलब्ध ट्रेंडिंग हेडलाइन्स:
{headlines}

काम:
इस विषय पर दो अलग-अलग मौलिक हिंदी वीडियो स्क्रिप्ट लिखें।

1. SHORT:
- लगभग 45 से 60 सेकंड की बोलने योग्य स्क्रिप्ट।
- शुरुआत में आकर्षक Hook हो।
- आसान और स्वाभाविक हिंदी।
- अंत में छोटा Subscribe संदेश।

2. LONG:
- लगभग 3 से 5 मिनट की विस्तृत स्क्रिप्ट।
- शुरुआत में Hook।
- विषय का संदर्भ, उपलब्ध जानकारी, प्रभाव और निष्कर्ष।
- बातों को दोहराकर लंबाई न बढ़ाएं।
- केवल उपलब्ध जानकारी पर आधारित रहें।
- अपुष्ट बात को सच की तरह न बताएं।
- अनुमान को स्पष्ट रूप से अनुमान कहें।
- स्रोत में जानकारी न हो तो कोई आंकड़ा, तारीख या दावा न गढ़ें।

दोनों स्क्रिप्ट की भाषा प्राकृतिक हिंदी हो।
किसी दूसरे चैनल की स्क्रिप्ट की नकल न करें।

सिर्फ वैध JSON लौटाएं, Markdown नहीं।
इस JSON format का पालन करें:
{{
  "short": {{
    "title": "YouTube Short title",
    "narration": "पूरी हिंदी स्क्रिप्ट",
    "description": "हिंदी विवरण",
    "tags": ["tag1", "tag2"]
  }},
  "long": {{
    "title": "YouTube Long title",
    "narration": "पूरी विस्तृत हिंदी स्क्रिप्ट",
    "description": "हिंदी विवरण",
    "tags": ["tag1", "tag2"]
  }}
}}
"""

    return ask_gemini(prompt)


# ==========================================
# 3. HINDI AI VOICE
# ==========================================

async def make_voice(text, filename):
    communicate = edge_tts.Communicate(
        text=text,
        voice=VOICE,
        rate="+0%",
        volume="+0%"
    )
    await communicate.save(str(filename))


def audio_duration(filename):
    result = subprocess.check_output([
        "ffprobe", "-v", "error",
        "-show_entries", "format=duration",
        "-of", "default=noprint_wrappers=1:nokey=1",
        str(filename)
    ], text=True)

    return float(result.strip())


# ==========================================
# 4. VIDEO SLIDES
# ==========================================

def wrap_text(draw, text, font, max_width):
    words = text.split()
    lines = []
    current = ""

    for word in words:
        test = (current + " " + word).strip()
        width = draw.textbbox((0, 0), test, font=font)[2]

        if width <= max_width:
            current = test
        else:
            if current:
                lines.append(current)
            current = word

    if current:
        lines.append(current)

    return lines


def make_slide(text, filename, vertical=False):
    width, height = (1080, 1920) if vertical else (1280, 720)

    image = Image.new("RGB", (width, height), (13, 17, 29))
    draw = ImageDraw.Draw(image)

    title_font = get_font(58 if vertical else 42)
    body_font = get_font(48 if vertical else 36)
    small_font = get_font(30 if vertical else 25)

    draw.rectangle(
        (0, 0, width, 18),
        fill=(220, 35, 45)
    )

    draw.text(
        (55, 65),
        CHANNEL_NAME,
        font=title_font,
        fill=(245, 55, 65)
    )

    draw.text(
        (55, 165),
        "आज की खास जानकारी",
        font=small_font,
        fill=(190, 195, 210)
    )

    max_width = width - 120
    lines = wrap_text(draw, text, body_font, max_width)

    line_height = 75 if vertical else 58
    total_height = len(lines) * line_height
    y = max(350, (height - total_height) // 2)

    for line in lines:
        draw.text(
            (60, y),
            line,
            font=body_font,
            fill=(255, 255, 255)
        )
        y += line_height

    draw.text(
        (55, height - 100),
        "ऐसी ही जानकारी के लिए Subscribe करें",
        font=small_font,
        fill=(220, 220, 220)
    )

    image.save(filename, quality=92)


def make_paragraphs(narration):
    parts = [
        p.strip()
        for p in re.split(r"\n+", narration)
        if p.strip()
    ]

    if not parts:
        parts = [narration.strip()]

    # Bahut zyada slides na banein
    return parts[:18]


def make_video(narration, audio_file, output_file, vertical=False):
    paragraphs = make_paragraphs(narration)
    duration = audio_duration(audio_file)

    folder = BASE / ("short_slides" if vertical else "long_slides")
    folder.mkdir(exist_ok=True)

    slide_files = []

    for index, paragraph in enumerate(paragraphs):
        slide = folder / f"slide_{index:02d}.jpg"
        make_slide(paragraph, slide, vertical)
        slide_files.append(slide)

    total_chars = sum(max(1, len(p)) for p in paragraphs)
    concat_file = folder / "slides.txt"

    with open(concat_file, "w", encoding="utf-8") as file:
        for slide, paragraph in zip(slide_files, paragraphs):
            seconds = duration * len(paragraph) / total_chars
            file.write(f"file '{slide.resolve()}'\n")
            file.write(f"duration {seconds:.3f}\n")

        file.write(f"file '{slide_files[-1].resolve()}'\n")

    size = "1080:1920" if vertical else "1280:720"

    run_command([
        "ffmpeg", "-y",
        "-f", "concat",
        "-safe", "0",
        "-i", str(concat_file),
        "-i", str(audio_file),
        "-vf", f"scale={size}:force_original_aspect_ratio=decrease,"
               f"pad={size}:(ow-iw)/2:(oh-ih)/2,fps=30,format=yuv420p",
        "-c:v", "libx264",
        "-preset", "veryfast",
        "-c:a", "aac",
        "-b:a", "128k",
        "-shortest",
        "-movflags", "+faststart",
        str(output_file)
    ])


# ==========================================
# 5. LONG VIDEO THUMBNAIL
# ==========================================

def make_thumbnail(title, filename):
    image = Image.new("RGB", (1280, 720), (13, 17, 29))
    draw = ImageDraw.Draw(image)

    draw.rectangle((0, 0, 1280, 18), fill=(220, 35, 45))

    draw.text(
        (65, 55),
        "TREND DUNIYA",
        font=get_font(58),
        fill=(245, 55, 65)
    )

    lines = wrap_text(
        draw,
        title,
        get_font(68),
        1120
    )

    y = 250

    for line in lines[:4]:
        draw.text(
            (65, y),
            line,
            font=get_font(68),
            fill="white"
        )
        y += 95

    draw.text(
        (65, 630),
        "पूरी जानकारी के लिए वीडियो देखें",
        font=get_font(32),
        fill=(220, 220, 220)
    )

    image.save(filename, quality=95)


# ==========================================
# 6. YOUTUBE LOGIN AND UPLOAD
# ==========================================

def youtube_login():
    if not Path("client_secret.json").exists():
        raise RuntimeError("client_secret.json nahi mila.")

    if not Path("token.json").exists():
        raise RuntimeError("token.json nahi mila.")

    credentials = Credentials.from_authorized_user_file(
        "token.json",
        ["https://www.googleapis.com/auth/youtube.upload"]
    )

    if credentials.expired and credentials.refresh_token:
        credentials.refresh(Request())

    if not credentials.valid:
        raise RuntimeError(
            "YouTube token invalid/expired hai. Naya OAuth token banana hoga."
        )

    return build(
        "youtube",
        "v3",
        credentials=credentials,
        cache_discovery=False
    )


def upload_video(youtube, video_file, title, description, tags, is_short=False):
    clean_tags = [
        re.sub(r"[^\w\u0900-\u097F]", "", str(tag))[:30]
        for tag in tags[:15]
    ]

    if is_short:
        title = title[:85]
        if "#Shorts" not in title:
            title += " #Shorts"

    body = {
        "snippet": {
            "title": title[:100],
            "description": description[:4500],
            "tags": clean_tags,
            "categoryId": "25",
            "defaultLanguage": "hi",
            "defaultAudioLanguage": "hi"
        },
        "status": {
            "privacyStatus": "public",
            "selfDeclaredMadeForKids": False
        }
    }

    media = MediaFileUpload(
        str(video_file),
        mimetype="video/mp4",
        chunksize=8 * 1024 * 1024,
        resumable=True
    )

    request = youtube.videos().insert(
        part="snippet,status",
        body=body,
        media_body=media
    )

    response = None

    while response is None:
        status, response = request.next_chunk()

        if status:
            print(
                "Upload progress:",
                int(status.progress() * 100),
                "%"
            )

    video_id = response["id"]

    print("Uploaded:", title)
    print("YouTube link: https://www.youtube.com/watch?v=" + video_id)

    return video_id


# ==========================================
# 7. COMPLETE DAILY PROCESS
# ==========================================

def main():
    print("\n================================")
    print("       TREND DUNIYA AI")
    print("================================\n")

    today = datetime.date.today().isoformat()

    print("1. Trending topics search...")

    topics = get_trending_topics()

    if not topics:
        raise RuntimeError("RSS se koi topic nahi mila.")

    # Sabse pehle mile topic ko select karna
    selected = topics[0]

    print("Selected category:", selected["category"])
    print("Selected topic:", selected["title"])

    print("\n2. Gemini Hindi scripts bana raha hai...")

    scripts = make_scripts(selected, topics)

    short_data = scripts["short"]
    long_data = scripts["long"]

    source_links = "\n".join(
        item["link"] for item in topics[:8] if item.get("link")
    )

    short_description = (
        short_data.get("description", "")
        + "\n\nस्रोत / अधिक जानकारी:\n"
        + source_links
        + "\n\n#Shorts #TrendDuniya"
    )

    long_description = (
        long_data.get("description", "")
        + "\n\nस्रोत / अधिक जानकारी:\n"
        + source_links
        + "\n\nTrendDuniya पर ऐसी ही जानकारी के लिए Subscribe करें।"
    )

    # Scripts save
    script_file = BASE / f"scripts_{today}.json"

    with open(script_file, "w", encoding="utf-8") as file:
        json.dump(scripts, file, ensure_ascii=False, indent=2)

    print("\n3. Hindi AI voice bana rahe hain...")

    short_audio = BASE / "short.mp3"
    long_audio = BASE / "long.mp3"

    asyncio.run(make_voice(
        short_data["narration"],
        short_audio
    ))

    asyncio.run(make_voice(
        long_data["narration"],
        long_audio
    ))

    print("\n4. Short video bana rahe hain...")

    short_video = BASE / f"TrendDuniya_Short_{today}.mp4"

    make_video(
        short_data["narration"],
        short_audio,
        short_video,
        vertical=True
    )

    print("\n5. Long video bana rahe hain...")

    long_video = BASE / f"TrendDuniya_Long_{today}.mp4"

    make_video(
        long_data["narration"],
        long_audio,
        long_video,
        vertical=False
    )

    thumbnail = BASE / f"thumbnail_{today}.jpg"

    make_thumbnail(
        long_data["title"],
        thumbnail
    )

    print("\n6. YouTube login...")

    youtube = youtube_login()

    print("\n7. Short upload...")

    short_id = upload_video(
        youtube,
        short_video,
        short_data["title"],
        short_description,
        short_data.get("tags", []),
        is_short=True
    )

    print("\n8. Long upload...")

    long_id = upload_video(
        youtube,
        long_video,
        long_data["title"],
        long_description,
        long_data.get("tags", []),
        is_short=False
    )

    try:
        youtube.thumbnails().set(
            videoId=long_id,
            media_body=MediaFileUpload(
                str(thumbnail),
                mimetype="image/jpeg"
            )
        ).execute()

        print("Long video thumbnail uploaded.")

    except Exception as error:
        print("Thumbnail upload nahi hua:", str(error))

    print("\n================================")
    print("TREND DUNIYA PROCESS COMPLETE")
    print("Short:", short_id)
    print("Long:", long_id)
    print("================================")


if __name__ == "__main__":
    try:
        main()
    except Exception as error:
        print("\nPROCESS FAILED:")
        print(str(error))
        raise