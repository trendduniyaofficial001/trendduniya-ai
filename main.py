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

def get_latin_font(size):
    candidates = [
        "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
        "/usr/share/fonts/truetype/liberation2/LiberationSans-Regular.ttf",
    ]
    for path in candidates:
        if os.path.exists(path):
            return ImageFont.truetype(path, size)
    return ImageFont.load_default()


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
IMAGE_EXTENSIONS = (".jpg", ".jpeg", ".png", ".webp")


def _plain_meta(value, default=""):
    value = re.sub(r"<[^>]+>", " ", str(value or ""))
    return html.unescape(re.sub(r"\s+", " ", value)).strip() or default


def _allowed_commons_license(meta):
    """Only reuse licences suitable for edited/monetized video; reject NC/ND."""
    name = _plain_meta((meta.get("LicenseShortName") or {}).get("value", "")).lower()
    url = _plain_meta((meta.get("LicenseUrl") or {}).get("value", "")).lower()
    combined = name + " " + url
    if any(x in combined for x in ("noncommercial", "non-commercial", "-nc", "/nc", "no derivatives", "no-derivatives", "-nd", "/nd")):
        return False
    return any(x in combined for x in ("cc0", "public domain", "cc by", "cc-by", "creativecommons.org/licenses/by"))


def find_commons_media(search_term, index):
    """Find a freely reusable Commons video first, then a real still photograph."""
    if not search_term:
        return None
    for media_query, extensions, media_kind in (
        ("video", VIDEO_EXTENSIONS, "video"),
        ("image", IMAGE_EXTENSIONS, "image")
    ):
        try:
            params = {
                "action": "query", "format": "json", "generator": "search",
                "gsrsearch": f'{search_term} filemime:{media_query}', "gsrnamespace": 6,
                "gsrlimit": 18, "prop": "imageinfo",
                "iiprop": "url|extmetadata|mediatype"
            }
            response = SESSION.get(WIKIMEDIA_API, params=params, timeout=40)
            response.raise_for_status()
            pages = list(response.json().get("query", {}).get("pages", {}).values())
            for page in pages:
                info = (page.get("imageinfo") or [{}])[0]
                url = info.get("url", "")
                suffix = Path(url.split("?")[0]).suffix.lower()
                if not url or suffix not in extensions:
                    continue
                meta = info.get("extmetadata", {})
                if not _allowed_commons_license(meta):
                    continue
                target = ASSETS / f"commons_{media_kind}_{index}{suffix}"
                with SESSION.get(url, stream=True, timeout=(20, 150)) as r:
                    r.raise_for_status()
                    size = 0
                    with target.open("wb") as f:
                        for chunk in r.iter_content(1024 * 512):
                            if chunk:
                                size += len(chunk)
                                if size > 100 * 1024 * 1024:
                                    raise RuntimeError("Commons media exceeded 100 MB limit")
                                f.write(chunk)
                if not target.exists() or target.stat().st_size < 5000:
                    target.unlink(missing_ok=True)
                    continue
                title = page.get("title", "Commons media")
                artist = _plain_meta((meta.get("Artist") or {}).get("value"), "Author not listed")
                license_name = _plain_meta((meta.get("LicenseShortName") or {}).get("value"), "Licence listed on file page")
                license_url = _plain_meta((meta.get("LicenseUrl") or {}).get("value"), "")
                page_url = "https://commons.wikimedia.org/wiki/" + quote(title.replace(" ", "_"))
                credit = f"{title} — {artist} — {license_name} {license_url} — {page_url}"
                print(f"Commons {media_kind} found: {title}")
                return {"path": target, "kind": media_kind, "credit": credit, "source_page": page_url}
        except Exception as exc:
            print(f"Commons {media_query} search failed:", str(exc)[:180])
    return None


def _allowed_openverse_license(item):
    lic = str(item.get("license", "")).lower().replace("-", "").replace("_", "")
    # Openverse metadata is not a legal guarantee; accept only common commercial-friendly licences.
    return lic in {"cc0", "pdm", "by", "by sa", "bysa"} or lic == "bysa"


def find_openverse_image(search_term, index):
    """Anonymous Openverse fallback for real photos; no API key required."""
    if not search_term:
        return None
    try:
        response = SESSION.get(
            "https://api.openverse.org/v1/images/",
            params={"q": search_term, "page_size": 20, "license": "cc0,by,by-sa,pdm", "mature": "false"},
            timeout=35,
        )
        response.raise_for_status()
        results = response.json().get("results", [])
        for item in results:
            if not _allowed_openverse_license(item):
                continue
            url = item.get("url") or ""
            if not url.startswith("https://"):
                continue
            ext = "." + str(item.get("filetype") or "jpg").lower().lstrip(".")
            if ext not in IMAGE_EXTENSIONS:
                ext = ".jpg"
            target = ASSETS / f"openverse_image_{index}{ext}"
            try:
                with SESSION.get(url, stream=True, timeout=(20, 90)) as r:
                    r.raise_for_status()
                    size = 0
                    with target.open("wb") as f:
                        for chunk in r.iter_content(1024 * 256):
                            if chunk:
                                size += len(chunk)
                                if size > 30 * 1024 * 1024:
                                    raise RuntimeError("Openverse image exceeded 30 MB limit")
                                f.write(chunk)
                if not target.exists() or target.stat().st_size < 5000:
                    target.unlink(missing_ok=True)
                    continue
            except Exception:
                target.unlink(missing_ok=True)
                continue
            title = _plain_meta(item.get("title"), "Openverse image")
            creator = _plain_meta(item.get("creator"), "Author not listed")
            license_name = str(item.get("license", "unknown"))
            license_url = str(item.get("license_url", ""))
            page_url = str(item.get("foreign_landing_url") or item.get("detail_url") or "https://openverse.org/")
            credit = f"{title} — {creator} — {license_name} {license_url} — {page_url} (Openverse)"
            print(f"Openverse image found: {title} ({license_name})")
            return {"path": target, "kind": "image", "credit": credit, "source_page": page_url}
    except Exception as exc:
        print("Openverse image search failed:", str(exc)[:180])
    return None



def _download_media(url, target, max_mb=100):
    if not url or not str(url).startswith('https://'):
        return False
    try:
        with SESSION.get(url, stream=True, timeout=(20, 120)) as r:
            r.raise_for_status()
            size = 0
            with target.open('wb') as f:
                for chunk in r.iter_content(1024 * 512):
                    if chunk:
                        size += len(chunk)
                        if size > max_mb * 1024 * 1024:
                            raise RuntimeError('media too large')
                        f.write(chunk)
        if target.exists() and target.stat().st_size >= 5000:
            return True
    except Exception:
        pass
    target.unlink(missing_ok=True)
    return False


def find_pexels_media(search_term, index):
    key = os.getenv('PEXELS_API_KEY', '').strip()
    if not key or not search_term:
        return None
    headers = {'Authorization': key}
    for kind, endpoint in [('video', 'https://api.pexels.com/videos/search'), ('image', 'https://api.pexels.com/v1/search')]:
        try:
            r = SESSION.get(endpoint, headers=headers, params={'query': search_term, 'per_page': 12}, timeout=30)
            r.raise_for_status(); data = r.json()
            results = data.get('videos' if kind == 'video' else 'photos', [])
            for item in results:
                if kind == 'video':
                    files = sorted(item.get('video_files', []), key=lambda x: (x.get('width', 0), x.get('height', 0)), reverse=True)
                    url = next((x.get('link') for x in files if x.get('link')), '')
                    ext = '.mp4'
                else:
                    url = (item.get('src') or {}).get('large2x') or (item.get('src') or {}).get('large') or ''
                    ext = '.jpg'
                target = ASSETS / f'pexels_{kind}_{index}{ext}'
                if _download_media(url, target, 100):
                    page = item.get('url', 'https://www.pexels.com/')
                    creator = item.get('user', {}).get('name', 'Pexels contributor') if kind == 'video' else item.get('photographer', 'Pexels contributor')
                    return {'path': target, 'kind': kind, 'credit': f'{creator} — Pexels free media — {page}', 'source_page': page}
        except Exception as exc:
            print('Pexels search failed:', str(exc)[:140])
    return None


def find_pixabay_media(search_term, index):
    key = os.getenv('PIXABAY_API_KEY', '').strip()
    if not key or not search_term:
        return None
    for kind, endpoint in [('video', 'https://pixabay.com/api/videos/'), ('image', 'https://pixabay.com/api/')]:
        try:
            params = {'key': key, 'q': search_term, 'per_page': 20, 'safesearch': 'true'}
            r = SESSION.get(endpoint, params=params, timeout=30); r.raise_for_status()
            for item in r.json().get('hits', []):
                if kind == 'video':
                    variants = item.get('videos', {})
                    v = variants.get('large') or variants.get('medium') or variants.get('small') or {}
                    url = v.get('url', ''); ext = '.mp4'
                else:
                    url = item.get('largeImageURL') or item.get('webformatURL', ''); ext = '.jpg'
                target = ASSETS / f'pixabay_{kind}_{index}{ext}'
                if _download_media(url, target, 100):
                    page = item.get('pageURL', 'https://pixabay.com/')
                    return {'path': target, 'kind': kind, 'credit': f"Pixabay contributor — Pixabay Content License — {page}", 'source_page': page}
        except Exception as exc:
            print('Pixabay search failed:', str(exc)[:140])
    return None


def find_nasa_media(search_term, index):
    if not search_term:
        return None
    try:
        r = SESSION.get('https://images-api.nasa.gov/search', params={'q': search_term, 'media_type': 'image,video'}, timeout=30)
        r.raise_for_status()
        for item in r.json().get('collection', {}).get('items', [])[:15]:
            data = (item.get('data') or [{}])[0]
            media_type = data.get('media_type')
            if media_type not in ('image', 'video'):
                continue
            href = item.get('href', '')
            if not href:
                continue
            assets_r = SESSION.get(href, timeout=25); assets_r.raise_for_status()
            assets = assets_r.json()
            url = next((u for u in assets if str(u).lower().split('?')[0].endswith(('.mp4', '.jpg', '.jpeg', '.png'))), '')
            if not url:
                continue
            ext = Path(url.split('?')[0]).suffix.lower()
            target = ASSETS / f'nasa_{media_type}_{index}{ext}'
            if _download_media(url, target, 100):
                page = data.get('nasa_id') and f"https://images.nasa.gov/details/{data['nasa_id']}" or href
                credit = f"NASA — {data.get('title', 'NASA media')} — {page} (NASA media; check item-specific restrictions/third-party credits)"
                return {'path': target, 'kind': media_type, 'credit': credit, 'source_page': page}
    except Exception as exc:
        print('NASA search failed:', str(exc)[:140])
    return None


def find_archive_media(search_term, index):
    """Internet Archive: only accept records explicitly marked public domain or CC reuse."""
    if not search_term:
        return None
    try:
        r = SESSION.get('https://archive.org/advancedsearch.php', params={
            'q': f'({search_term}) AND mediatype:movies AND (licenseurl:*creativecommons.org* OR licenseurl:*publicdomain*)',
            'fl[]': ['identifier', 'title', 'creator', 'licenseurl'], 'rows': 12, 'output': 'json'
        }, timeout=35)
        r.raise_for_status()
        docs = r.json().get('response', {}).get('docs', [])
        for doc in docs:
            ident = doc.get('identifier')
            if not ident:
                continue
            md = SESSION.get(f'https://archive.org/metadata/{quote(ident)}', timeout=30)
            md.raise_for_status()
            files = md.json().get('files', [])
            fobj = next((x for x in files if str(x.get('name','')).lower().endswith(('.mp4','.webm','.ogv','.jpg','.jpeg','.png')) and int(x.get('size') or 0) < 100*1024*1024), None)
            if not fobj:
                continue
            name = fobj['name']; ext = Path(name).suffix.lower(); kind = 'video' if ext in VIDEO_EXTENSIONS else 'image'
            license_url = str(doc.get('licenseurl') or '')
            if not any(x in license_url.lower() for x in ('creativecommons.org/publicdomain', 'creativecommons.org/licenses/by', 'creativecommons.org/licenses/by-sa')):
                continue
            url = f'https://archive.org/download/{quote(ident)}/{quote(name)}'
            target = ASSETS / f'archive_{kind}_{index}{ext}'
            if _download_media(url, target, 100):
                page = f'https://archive.org/details/{ident}'
                return {'path': target, 'kind': kind, 'credit': f"{doc.get('title', ident)} — {doc.get('creator', 'Creator not listed')} — {license_url} — {page}", 'source_page': page}
    except Exception as exc:
        print('Internet Archive search failed:', str(exc)[:140])
    return None


def collect_scene_videos(scenes, fallback_topic):
    items, credits = [], []
    providers = (
        ('Wikimedia Commons', find_commons_media),
        ('Internet Archive', find_archive_media),
        ('NASA Image and Video Library', find_nasa_media),
        ('Pexels', find_pexels_media),
        ('Pixabay', find_pixabay_media),
        ('Openverse', find_openverse_image),
    )
    for i, scene in enumerate(scenes):
        term = str(scene.get('visual_search', '')).strip()
        caption = str(scene.get('caption', '')).strip()
        candidates = []
        for q in (term, caption, fallback_topic):
            q = str(q or '').strip()
            if q and q not in candidates:
                candidates.append(q)
        item = None
        for candidate in candidates:
            for provider_name, search_fn in providers:
                item = search_fn(candidate, i)
                if item:
                    print(f'Scene {i+1}: media found from {provider_name}')
                    break
            if item:
                break
        items.append(item)
        if item:
            credits.append(item['credit'])
            print(f"Scene {i+1}: real {item['kind']} found — {item['source_page']}")
        else:
            print(f'Scene {i+1}: no verified reusable media found from configured sources')
    return items, credits


def create_lowerthird(caption, vertical, filename):
    width, height = (1080, 1920) if vertical else (1280, 720)
    overlay = Image.new("RGBA", (width, height), (0, 0, 0, 0))
    d = ImageDraw.Draw(overlay, "RGBA")
    headline_font = get_font(42 if vertical else 32)
    small = get_font(27 if vertical else 21)
    ticker_font = get_font(25 if vertical else 19)
    # News channel header and readable headline lower-third.
    d.rectangle((0, 0, width, int(height * .095)), fill=(4, 8, 18, 220))
    d.rectangle((0, 0, width, max(8, height // 180)), fill=(220, 25, 40, 255))
    latin_small = get_latin_font(18 if vertical else 16)
    d.text((int(width*.035), int(height*.025)), "TREND DUNIYA", font=latin_small, fill=(255,255,255,255))
    d.rectangle((int(width*.70), int(height*.022), int(width*.96), int(height*.078)), fill=(210,20,35,245))
    d.text((int(width*.72), int(height*.03)), "BREAKING NEWS", font=latin_small, fill=(255,255,255,255))
    top = int(height * (0.76 if vertical else 0.77))
    d.rectangle((0, top, width, int(height*.925)), fill=(3, 7, 17, 228))
    d.rectangle((0, top, int(width*.24), top + max(9, height//100)), fill=(225, 35, 48, 255))
    lines = wrap_text(d, caption, headline_font, int(width*.92))
    y = top + int(height*.025)
    for line in lines[:2]:
        d.text((int(width*.035), y), line, font=headline_font, fill=(255,255,255,255), stroke_width=1, stroke_fill=(0,0,0,255))
        y += int(height*.045)
    # Ticker band; a moving ticker is composited as a separate video layer below.
    d.rectangle((0, int(height*.925), width, height), fill=(190, 15, 30, 255))
    overlay.save(filename)
    ticker = Image.new("RGBA", (width * 3, height - int(height*.925)), (190, 15, 30, 255))
    td = ImageDraw.Draw(ticker)
    ticker_text = "   ताज़ा खबरें  •  सही जानकारी  •  देश-दुनिया की बड़ी खबरें  •  "
    for pos in (0, width, width * 2):
        td.text((pos + int(width*.035), int(ticker.height*.12)), ticker_text, font=ticker_font, fill=(255,255,255,255))
    ticker.save(filename.with_name(filename.stem + "_ticker.png"))


def create_anchor_overlay(vertical, filename):
    """Build a fixed presenter picture-in-picture from the selected pink-anchor portrait."""
    width, height = (1080, 1920) if vertical else (1280, 720)
    anchor_path = Path("TrendDuniya_anchor.png")
    if not anchor_path.exists():
        raise RuntimeError("TrendDuniya_anchor.png missing hai. Pink anchor asset ko main.py ke saath repo root me rakhein.")

    canvas = Image.new("RGBA", (width, height), (0, 0, 0, 0))
    source = Image.open(anchor_path).convert("RGB")
    panel_w = 430 if vertical else 300
    panel_h = int(panel_w * source.height / source.width)
    max_h = 570 if vertical else 390
    if panel_h > max_h:
        panel_h = max_h
        panel_w = int(panel_h * source.width / source.height)
    source = source.resize((panel_w, panel_h), Image.Resampling.LANCZOS)

    # Rounded dark frame with a red/gold broadcast edge.
    frame = Image.new("RGBA", (panel_w + 12, panel_h + 12), (8, 12, 22, 235))
    mask = Image.new("L", frame.size, 0)
    md = ImageDraw.Draw(mask)
    md.rounded_rectangle((0, 0, frame.width - 1, frame.height - 1), radius=22, fill=255)
    photo = Image.new("RGBA", (panel_w, panel_h), (0, 0, 0, 0))
    photo.paste(source, (0, 0))
    photo_mask = Image.new("L", photo.size, 0)
    ImageDraw.Draw(photo_mask).rounded_rectangle((0, 0, panel_w - 1, panel_h - 1), radius=18, fill=255)
    frame.alpha_composite(photo, (6, 6))
    frame.putalpha(mask)
    ImageDraw.Draw(frame).rounded_rectangle((1, 1, frame.width - 2, frame.height - 2), radius=21,
                                             outline=(235, 45, 55, 255), width=5)

    x = width - frame.width - 24
    y = int(height * 0.42) if vertical else 58
    if y + frame.height > int(height * 0.75):
        y = int(height * 0.75) - frame.height
    canvas.alpha_composite(frame, (x, max(8, y)))
    canvas.save(filename)


def _normalize_video_clip(source, duration, output, vertical, caption):
    size = "1080:1920" if vertical else "1280:720"
    overlay = output.with_name(output.stem + "_lowerthird.png")
    create_lowerthird(caption, vertical, overlay)
    ticker = overlay.with_name(overlay.stem + "_ticker.png")
    anchor = output.with_name(output.stem + "_anchor.png")
    create_anchor_overlay(vertical, anchor)
    run_command([
        "ffmpeg", "-y", "-stream_loop", "-1", "-i", str(source), "-i", str(overlay), "-i", str(ticker),
        "-loop", "1", "-i", str(anchor), "-t", f"{duration:.3f}",
        "-filter_complex", f"[0:v]scale={size}:force_original_aspect_ratio=increase,crop={size},fps=30[base];[base][1:v]overlay=0:0[tmp];[tmp][3:v]overlay=0:0[anchored];[anchored][2:v]overlay=x='W-mod(t*150\\,W+overlay_w)':y=H-h,format=yuv420p[v]",
        "-map", "[v]", "-an", "-c:v", "libx264", "-preset", "veryfast", "-crf", "24", str(output)
    ])


def _normalize_photo_clip(source, duration, output, vertical, caption):
    """Use the actual downloaded photograph as a still shot with the permanent presenter inset."""
    size = "1080:1920" if vertical else "1280:720"
    overlay = output.with_name(output.stem + "_lowerthird.png")
    create_lowerthird(caption, vertical, overlay)
    ticker = overlay.with_name(overlay.stem + "_ticker.png")
    anchor = output.with_name(output.stem + "_anchor.png")
    create_anchor_overlay(vertical, anchor)
    run_command([
        "ffmpeg", "-y", "-loop", "1", "-framerate", "30", "-i", str(source), "-i", str(overlay), "-i", str(ticker),
        "-loop", "1", "-i", str(anchor), "-t", f"{duration:.3f}",
        "-filter_complex", f"[0:v]scale={size}:force_original_aspect_ratio=increase,crop={size},setsar=1[base];[base][1:v]overlay=0:0[tmp];[tmp][3:v]overlay=0:0[anchored];[anchored][2:v]overlay=x='W-mod(t*150\\,W+overlay_w)':y=H-h,format=yuv420p[v]",
        "-map", "[v]", "-an", "-c:v", "libx264", "-preset", "veryfast", "-crf", "24", "-r", "30", str(output)
    ])


def render_animated_video(narration, scenes, video_infos, audio_file, output_file, vertical=False):
    total_audio = audio_duration(audio_file)
    scenes = [x for x in scenes if isinstance(x, dict)] or [{"caption": x, "visual_search": x} for x in split_narration(narration, 100)]
    scenes = scenes[:18]
    folder = BASE / (safe_name(output_file.stem) + "_scenes")
    folder.mkdir(exist_ok=True)
    matched = [(i, scene, video_infos[i]) for i, scene in enumerate(scenes)
               if i < len(video_infos) and video_infos[i] and Path(video_infos[i].get("path", "")).exists()]
    if not matched:
        raise RuntimeError("Kisi bhi scene ke liye licensed real photo/video nahi mila. Fake animation ke bajay upload roka gaya.")
    weights = [max(18, len(str(scene.get("caption", "")))) for _, scene, _ in matched]
    weight_total = sum(weights) or 1
    video_clips = []
    for matched_index, (i, scene, item) in enumerate(matched):
        caption = str(scene.get("caption", "")).strip() or f"खबर का दृश्य {i+1}"
        duration = max(2.0, total_audio * weights[matched_index] / weight_total)
        clip = folder / f"scene_{matched_index:02d}.mp4"
        if item.get("kind") == "image":
            _normalize_photo_clip(item["path"], duration, clip, vertical, caption)
            visual_source = "real licensed photo"
        else:
            _normalize_video_clip(item["path"], duration, clip, vertical, caption)
            visual_source = "real licensed moving video"
        video_clips.append(clip)
        print(f"Scene {i+1}/{len(scenes)} | visual={visual_source}")

    concat_video = folder / "video_concat.txt"
    with concat_video.open("w", encoding="utf-8") as f:
        for item in video_clips:
            f.write("file '" + str(item.resolve()).replace("'", "'\\''") + "'\n")
    silent_video = folder / "joined_video.mp4"
    run_command(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", str(concat_video), "-c", "copy", str(silent_video)])
    # Keep the report clean: no synthetic fire/rain noises or fake sound effects.
    logo = Path("TrendDuniya_logo.png")
    inputs = ["ffmpeg", "-y", "-i", str(silent_video), "-i", str(audio_file)]
    if logo.exists():
        inputs += ["-i", str(logo)]
        filtergraph = "[1:a]volume=1.0,apad[voice];[2:v]scale=105:-1[logo];[0:v][logo]overlay=W-w-24:24:format=auto[v]"
        maps = ["-map", "[v]", "-map", "[voice]"]
    else:
        filtergraph = "[1:a]volume=1.0,apad[voice]"
        maps = ["-map", "0:v:0", "-map", "[voice]"]
    run_command(inputs + ["-filter_complex", filtergraph] + maps + ["-t", f"{total_audio:.3f}", "-c:v", "libx264", "-preset", "veryfast", "-crf", "24", "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", str(output_file)])
    if not output_file.exists() or output_file.stat().st_size < 10000:
        raise RuntimeError("Final video create nahi hui; upload roka gaya.")
    print("Real-media news video created:", output_file)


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
    description = data["description"] + "\n\nदृश्य सूचना: उपयोग किए गए खुले लाइसेंस वाले फोटो/वीडियो विषय से संबंधित दृश्य हैं; इन्हें घटना के उसी स्थान/समय का प्रमाण न मानें।\n\nस्रोत / अधिक जानकारी:\n" + source_links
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

    print("3. Short video: Hindi voice, topic visuals, pink presenter inset, captions...")
    short_video, short_description = process_video(
        "short", scripts["short"], today, selected["title"], source_links, True
    )

    print("4. Long video: Hindi voice, topic visuals, pink presenter inset, captions...")
    long_video, long_description = process_video(
        "long", scripts["long"], today, selected["title"], source_links, False
    )

    thumbnail = BASE / f"thumbnail_{today}.jpg"
    make_thumbnail(scripts["long"]["title"], thumbnail)

    upload_enabled = os.getenv("UPLOAD_ENABLED", "true").strip().lower() in ("1", "true", "yes", "on")
    if not upload_enabled:
        print("UPLOAD_ENABLED=false: both videos rendered; YouTube upload intentionally skipped.")
        print("Short file:", short_video)
        print("Long file:", long_video)
        return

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
