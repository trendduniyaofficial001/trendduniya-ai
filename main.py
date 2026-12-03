import os
import re
import json
import html
import time
import asyncio
import datetime
import subprocess
from pathlib import Path

import requests
import feedparser
import edge_tts
from PIL import Image, ImageDraw, ImageFont

from google.oauth2.credentials import Credentials
from google.auth.transport.requests import Request
from googleapiclient.discovery import build
from googleapiclient.http import MediaFileUpload


# ==========================================
# TREND DUNIYA SETTINGS
# ==========================================

CHANNEL_NAME = "TrendDuniya"

GEMINI_MODEL = os.getenv(
    "GEMINI_MODEL",
    "gemini-3.8-flash"
)

BACKUP_MODELS = [
    "gemini-3.6-flash",
    "gemini-3.5-flash-lite"
]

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


# ==========================================
# GENERAL FUNCTIONS
# ==========================================

def run_command(command):
    subprocess.run(command, check=True)


def get_font(size):
    possible = [
        "/usr/share/fonts/truetype/noto/NotoSansDevanagari-Regular.ttf",
        "/usr/share/fonts/truetype/noto/NotoSansDevanagariUI-Regular.ttf"
    ]

    for path in possible:
        if os.path.exists(path):
            return ImageFont.truetype(path, size)

    raise RuntimeError("Hindi font nahi mila.")


def clean_json(text):
    text = text.strip()

    text = re.sub(r"^```json\s*", "", text)
    text = re.sub(r"^```\s*", "", text)
    text = re.sub(r"\s*```$", "", text)

    return json.loads(text)


# ==========================================
# 1. TRENDING TOPICS
# ==========================================

def get_trending_topics():
    topics = []
    seen = set()

    for category, url in FEEDS.items():
        try:
            print("Searching:", category)

            feed = feedparser.parse(url)

            for entry in feed.entries[:5]:

                title = html.unescape(
                    entry.get("title", "")
                ).strip()

                link = entry.get("link", "")

                summary = html.unescape(
                    re.sub(
                        r"<[^>]+>",
                        " ",
                        entry.get("summary", "")
                    )
                ).strip()

                if not title:
                    continue

                key = title.lower()

                if key in seen:
                    continue

                seen.add(key)

                topics.append({
                    "category": category,
                    "title": title,
                    "summary": summary[:1500],
                    "link": link,
                    "published": entry.get("published", "")
                })

        except Exception as error:
            print("RSS error:", category, str(error))

    return topics


# ==========================================
# 2. GEMINI AI WITH RETRY + BACKUP
# ==========================================

def ask_gemini(prompt):

    api_key = os.getenv("GEMINI_API_KEY")

    if not api_key:
        raise RuntimeError(
            "GEMINI_API_KEY GitHub Secret nahi mila."
        )

    models = list(dict.fromkeys(
        [GEMINI_MODEL] + BACKUP_MODELS
    ))

    last_error = ""

    for model in models:

        url = (
            "https://generativelanguage.googleapis.com/"
            f"v1beta/models/{model}:generateContent"
        )

        payload = {
            "contents": [{
                "parts": [{
                    "text": prompt
                }]
            }],
            "generationConfig": {
                "temperature": 0.7,
                "responseMimeType": "application/json",
                "maxOutputTokens": 12000
            }
        }

        for attempt in range(3):

            try:
                print(
                    f"Gemini: {model} | Attempt {attempt + 1}/3"
                )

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

                    try:
                        result = (
                            data["candidates"][0]
                            ["content"]["parts"][0]["text"]
                        )

                        return clean_json(result)

                    except Exception as error:
                        last_error = (
                            "Invalid Gemini JSON response: "
                            + str(error)
                        )

                        print(last_error)
                        break

                last_error = (
                    f"Model {model}: HTTP "
                    f"{response.status_code}: "
                    + response.text[:1200]
                )

                print(last_error)

                if response.status_code not in (
                    429, 500, 502, 503, 504
                ):
                    break

            except Exception as error:
                last_error = str(error)
                print("Gemini connection error:", last_error)

            if attempt < 2:
                wait = 15 * (attempt + 1)

                print(
                    f"Waiting {wait} seconds before retry..."
                )

                time.sleep(wait)

        print("Trying backup model...")

    raise RuntimeError(
        "All Gemini models failed: " + last_error
    )


# ==========================================
# 3. SHORT + LONG HINDI SCRIPTS
# ==========================================

def make_scripts(topic, all_topics):

    headlines = "\n".join(
        f"- {item['category']}: {item['title']} "
        f"| {item['summary']}"
        for item in all_topics[:12]
    )

    prompt = f"""
आप TrendDuniya हिंदी YouTube चैनल के लेखक हैं।

आज का मुख्य विषय:
श्रेणी: {topic['category']}
हेडलाइन: {topic['title']}
जानकारी: {topic['summary']}
स्रोत: {topic['link']}

अन्य ट्रेंडिंग विषय:
{headlines}

आपको दो अलग-अलग मौलिक हिंदी वीडियो स्क्रिप्ट बनानी हैं।

SHORT VIDEO:
- 45 से 60 सेकंड की स्क्रिप्ट।
- पहले 3 सेकंड में आकर्षक Hook।
- सरल और बोलने योग्य हिंदी।
- रोचक जानकारी।
- अंत में छोटा Subscribe संदेश।

LONG VIDEO:
- लगभग 3 से 5 मिनट की स्क्रिप्ट।
- आकर्षक शुरुआत।
- विषय का पूरा संदर्भ।
- महत्वपूर्ण तथ्य और प्रभाव।
- अलग-अलग पैराग्राफ।
- स्पष्ट निष्कर्ष।
- अनावश्यक दोहराव नहीं।

महत्वपूर्ण नियम:
- केवल उपलब्ध जानकारी पर आधारित रहें।
- कोई नकली आंकड़ा या तारीख न बनाएं।
- अपुष्ट दावों को सच की तरह न बताएं।
- अनुमान को अनुमान बताएं।
- स्क्रिप्ट मौलिक हो।
- भाषा प्राकृतिक हिंदी हो।

केवल JSON लौटाएं। Markdown नहीं।

Format:

{{
  "short": {{
    "title": "Short title",
    "narration": "पूरी हिंदी स्क्रिप्ट",
    "description": "वीडियो विवरण",
    "tags": ["tag1", "tag2"]
  }},
  "long": {{
    "title": "Long title",
    "narration": "पूरी विस्तृत हिंदी स्क्रिप्ट",
    "description": "वीडियो विवरण",
    "tags": ["tag1", "tag2"]
  }}
}}
"""

    result = ask_gemini(prompt)

    for key in ("short", "long"):

        if key not in result:
            raise RuntimeError(
                f"Gemini response me {key} missing hai."
            )

        for field in ("title", "narration", "description"):
            if not result[key].get(field):
                raise RuntimeError(
                    f"{key} me {field} missing hai."
                )

    return result


# ==========================================
# 4. HINDI AI VOICE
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
        "ffprobe",
        "-v", "error",
        "-show_entries", "format=duration",
        "-of", "default=noprint_wrappers=1:nokey=1",
        str(filename)
    ], text=True)

    return float(result.strip())


# ==========================================
# 5. HINDI TEXT WRAPPING
# ==========================================

def wrap_text(draw, text, font, max_width):

    words = text.split()

    lines = []
    current = ""

    for word in words:

        test = (current + " " + word).strip()

        width = draw.textbbox(
            (0, 0),
            test,
            font=font
        )[2]

        if width <= max_width:
            current = test

        else:
            if current:
                lines.append(current)

            current = word

    if current:
        lines.append(current)

    return lines


def make_paragraphs(narration):

    raw_parts = [
        p.strip()
        for p in re.split(r"[\n।!?]+", narration)
        if p.strip()
    ]

    parts = []

    for part in raw_parts:

        if len(part) <= 160:
            parts.append(part)

        else:
            words = part.split()
            current = ""

            for word in words:

                test = (current + " " + word).strip()

                if len(test) <= 150:
                    current = test

                else:
                    if current:
                        parts.append(current)

                    current = word

            if current:
                parts.append(current)

    if not parts:
        parts = [narration.strip()]

    return parts[:40]


# ==========================================
# 6. VIDEO SLIDE DESIGN
# ==========================================

def make_slide(text, filename, vertical=False):

    width, height = (
        (1080, 1920)
        if vertical
        else (1280, 720)
    )

    image = Image.new(
        "RGB",
        (width, height),
        (13, 17, 29)
    )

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

    lines = wrap_text(
        draw,
        text,
        body_font,
        width - 120
    )

    line_height = 75 if vertical else 58

    total_height = len(lines) * line_height

    y = max(
        350,
        (height - total_height) // 2
    )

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


# ==========================================
# 7. VIDEO CREATION WITH FFMPEG
# ==========================================

def make_video(
    narration,
    audio_file,
    output_file,
    vertical=False
):

    paragraphs = make_paragraphs(narration)

    if not paragraphs:
        raise RuntimeError("Video script empty hai.")

    duration = audio_duration(audio_file)

    folder = BASE / (
        "short_slides"
        if vertical
        else "long_slides"
    )

    folder.mkdir(exist_ok=True)

    slide_files = []

    for index, paragraph in enumerate(paragraphs):

        slide = folder / f"slide_{index:02d}.jpg"

        make_slide(
            paragraph,
            slide,
            vertical
        )

        slide_files.append(slide)

    total_chars = sum(
        max(1, len(p))
        for p in paragraphs
    )

    concat_file = folder / "slides.txt"

    with open(
        concat_file,
        "w",
        encoding="utf-8"
    ) as file:

        for slide, paragraph in zip(
            slide_files,
            paragraphs
        ):

            seconds = (
                duration * len(paragraph) / total_chars
            )

            file.write(
                f"file '{slide.resolve()}'\n"
            )

            file.write(
                f"duration {seconds:.3f}\n"
            )

        file.write(
            f"file '{slide_files[-1].resolve()}'\n"
        )

    size = (
        "1080:1920"
        if vertical
        else "1280:720"
    )

    run_command([
        "ffmpeg",
        "-y",

        "-f", "concat",
        "-safe", "0",
        "-i", str(concat_file),

        "-i", str(audio_file),

        "-vf",
        f"scale={size}:force_original_aspect_ratio=decrease,"
        f"pad={size}:(ow-iw)/2:(oh-ih)/2,"
        "fps=30,format=yuv420p",

        "-c:v", "libx264",
        "-preset", "veryfast",

        "-c:a", "aac",
        "-b:a", "128k",

        "-shortest",
        "-movflags", "+faststart",

        str(output_file)
    ])

    if not output_file.exists():
        raise RuntimeError("Video file create nahi hui.")

    print("Video created:", output_file)


# ==========================================
# 8. THUMBNAIL
# ==========================================

def make_thumbnail(title, filename):

    image = Image.new(
        "RGB",
        (1280, 720),
        (13, 17, 29)
    )

    draw = ImageDraw.Draw(image)

    draw.rectangle(
        (0, 0, 1280, 18),
        fill=(220, 35, 45)
    )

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
# 9. YOUTUBE LOGIN
# ==========================================

def youtube_login():

    if not Path("client_secret.json").exists():
        raise RuntimeError(
            "client_secret.json nahi mila."
        )

    if not Path("token.json").exists():
        raise RuntimeError(
            "token.json nahi mila."
        )

    credentials = Credentials.from_authorized_user_file(
        "token.json",
        ["https://www.googleapis.com/auth/youtube.upload"]
    )

    if credentials.expired and credentials.refresh_token:

        credentials.refresh(Request())

    if not credentials.valid:

        raise RuntimeError(
            "YouTube token invalid ya expired hai."
        )

    return build(
        "youtube",
        "v3",
        credentials=credentials,
        cache_discovery=False
    )


# ==========================================
# 10. YOUTUBE UPLOAD
# ==========================================

def upload_video(
    youtube,
    video_file,
    title,
    description,
    tags,
    is_short=False
):

    if not Path(video_file).exists():
        raise RuntimeError(
            "Upload video file nahi mili."
        )

    clean_tags = [
        str(tag)[:30]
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

    print(
        "YouTube link: "
        "https://www.youtube.com/watch?v=" + video_id
    )

    return video_id


# ==========================================
# 11. DAILY AUTOMATION
# ==========================================

def main():

    print("\n================================")
    print("       TREND DUNIYA AI")
    print("================================\n")

    today = datetime.date.today().isoformat()

    print("1. Searching trending topics...")

    topics = get_trending_topics()

    if not topics:

        raise RuntimeError(
            "RSS se koi topic nahi mila."
        )

    selected = topics[0]

    print("Selected category:", selected["category"])

    print("Selected topic:", selected["title"])

    print("\n2. Gemini Hindi scripts bana raha hai...")

    scripts = make_scripts(
        selected,
        topics
    )

    short_data = scripts["short"]
    long_data = scripts["long"]

    source_links = "\n".join(
        item["link"]
        for item in topics[:8]
        if item.get("link")
    )

    short_description = (
        short_data["description"]
        + "\n\nस्रोत / अधिक जानकारी:\n"
        + source_links
        + "\n\n#Shorts #TrendDuniya"
    )

    long_description = (
        long_data["description"]
        + "\n\nस्रोत / अधिक जानकारी:\n"
        + source_links
        + "\n\nTrendDuniya को Subscribe करें।"
    )

    script_file = BASE / f"scripts_{today}.json"

    with open(
        script_file,
        "w",
        encoding="utf-8"
    ) as file:

        json.dump(
            scripts,
            file,
            ensure_ascii=False,
            indent=2
        )

    print("\n3. Hindi AI voice bana rahe hain...")

    short_audio = BASE / "short.mp3"
    long_audio = BASE / "long.mp3"

    asyncio.run(
        make_voice(
            short_data["narration"],
            short_audio
        )
    )

    asyncio.run(
        make_voice(
            long_data["narration"],
            long_audio
        )
    )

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

    print("\n6. Connecting YouTube...")

    youtube = youtube_login()

    print("\n7. Uploading Short...")

    short_id = upload_video(
        youtube,
        short_video,
        short_data["title"],
        short_description,
        short_data.get("tags", []),
        is_short=True
    )

    print("\n8. Uploading Long video...")

    long_id = upload_video(
        youtube,
        long_video,
        long_data["title"],
        long_description,
        long_data.get("tags", []),
        is_short=False
    )

    print("\n9. Uploading Long thumbnail...")

    try:

        youtube.thumbnails().set(
            videoId=long_id,
            media_body=MediaFileUpload(
                str(thumbnail),
                mimetype="image/jpeg"
            )
        ).execute()

        print("Thumbnail uploaded.")

    except Exception as error:

        print(
            "Thumbnail upload failed:",
            str(error)
        )

    print("\n================================")
    print("TREND DUNIYA PROCESS COMPLETE")
    print("================================")

    print(
        "Short: https://www.youtube.com/watch?v="
        + short_id
    )

    print(
        "Long: https://www.youtube.com/watch?v="
        + long_id
    )


# ==========================================
# START
# ==========================================

if __name__ == "__main__":

    try:
        main()

    except Exception as error:

        print("\nPROCESS FAILED:")
        print(str(error))

        raise