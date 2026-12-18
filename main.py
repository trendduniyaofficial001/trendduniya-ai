import os
import re
import json
import html
import time
import asyncio
import datetime
import subprocess
import textwrap
import random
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
# TREND DUNIYA - FREE AUTOMATED HINDI NEWS VIDEO SYSTEM — QUALITY + UPLOAD SAFETY
# Keeps existing Gemini, Edge-TTS, YouTube OAuth and uploads.
# =========================================================

CHANNEL_NAME = "TrendDuniya"
GEMINI_MODEL = os.getenv("GEMINI_MODEL", "gemini-3.8-flash")
BACKUP_MODELS = ["gemini-3.6-flash", "gemini-3.5-flash-lite"]

VOICE = "hi-IN-SwaraNeural"
VOICE_RATE = "+14%"
VOICE_PITCH = "+2Hz"

BASE = Path("output")
BASE.mkdir(exist_ok=True)
ASSETS = BASE / "assets"
ASSETS.mkdir(exist_ok=True)

WIKIMEDIA_API = "https://commons.wikimedia.org/w/api.php"
SESSION = requests.Session()
SESSION.headers.update({
    "User-Agent": "TrendDuniyaBot/2.0 (automated Hindi news video; contact: project maintainer)"
})

# Provider rate-limit protection. Commons is deliberately last.
COMMONS_COOLDOWN_FILE = BASE / "commons_cooldown.json"
COMMONS_COOLDOWN_SECONDS = 15 * 60
COMMONS_MAX_SEARCHES_PER_RUN = 12
COMMONS_SEARCH_COUNT = 0
PROVIDER_TIMEOUT = (15, 45)
MAX_DOWNLOAD_MB = 100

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
    """Run FFmpeg and print its real diagnostic if a command fails."""
    result = subprocess.run(command, text=True, capture_output=True)
    if result.returncode != 0:
        if result.stdout:
            print("COMMAND STDOUT:\n" + result.stdout[-12000:])
        if result.stderr:
            print("COMMAND STDERR (last 12000 chars):\n" + result.stderr[-12000:])
        raise subprocess.CalledProcessError(
            result.returncode, command, output=result.stdout, stderr=result.stderr
        )
    if result.stderr and ("error" in result.stderr.lower() or "warning" in result.stderr.lower()):
        print(result.stderr[-3000:])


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
        "/usr/share/fonts/opentype/noto/NotoSansDevanagari-Regular.ttf",
    ]
    for path in candidates:
        if os.path.exists(path):
            return ImageFont.truetype(path, size)
    raise RuntimeError("Hindi font nahi mila. GitHub Actions workflow me fonts-noto-core install hona chahiye.")


def clean_json(raw):
    raw = raw.strip()
    raw = re.sub(r"^```(?:json)?\s*", "", raw)
    raw = re.sub(r"\s*```$", "", raw)
    return json.loads(raw)


def safe_name(value):
    return re.sub(r"[^a-zA-Z0-9_-]+", "_", str(value))[:60]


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
        current = ""
        for word in sentence.split():
            trial = (current + " " + word).strip()
            if len(trial) <= limit:
                current = trial
            else:
                if current:
                    result.append(current)
                current = word
        if current:
            result.append(current)
    return result[:45] or [str(text).strip()[:limit]]


def plain_meta(value, default=""):
    value = re.sub(r"<[^>]+>", " ", str(value or ""))
    return html.unescape(re.sub(r"\s+", " ", value)).strip() or default


def safe_request(method, url, **kwargs):
    kwargs.setdefault("timeout", PROVIDER_TIMEOUT)
    try:
        response = SESSION.request(method, url, **kwargs)
        response.raise_for_status()
        return response
    except requests.HTTPError as exc:
        status = getattr(exc.response, "status_code", None)
        if status == 429 and "commons.wikimedia.org" in url:
            set_commons_cooldown()
        raise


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
            print("RSS error:", category, str(exc)[:180])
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
                last_error = f"{model}: HTTP {response.status_code}: {response.text[:700]}"
                print(last_error)
                if response.status_code not in (429, 500, 502, 503, 504):
                    break
            except Exception as exc:
                last_error = str(exc)
                print("Gemini connection error:", last_error)
            if attempt < 2:
                time.sleep(10 * (attempt + 1))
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
2) long: 4-5 मिनट की बोलने योग्य हिंदी स्क्रिप्ट, लगभग 520-650 शब्द। संदर्भ, उपलब्ध तथ्य, प्रभाव, अलग-अलग पहलू, निष्कर्ष और स्वाभाविक transitions शामिल करें।

नियम:
- RSS में उपलब्ध जानकारी से आगे बढ़कर अपुष्ट तथ्य न गढ़ें।
- ताज़ा घटना की तारीख/आंकड़ा तभी लिखें जब स्रोत में हो।
- अनुमान को तथ्य न बताएं।
- छोटे, स्पष्ट वाक्य लिखें जिन्हें महिला न्यूज़ प्रेज़ेंटर स्वाभाविक ढंग से पढ़ सके।
- Short को 5-8 और Long को 8-12 visual scenes में बांटें। Long की स्क्रिप्ट 520 शब्द से कम न रखें, जब तक स्रोत सामग्री वास्तव में इतनी जानकारी न देती हो; ऐसी स्थिति में तथ्य न गढ़ें और उपलब्ध जानकारी के अनुसार छोटी स्क्रिप्ट दें।
- हर scene के लिए छोटा visual_search English शब्दसमूह दें; दृश्य मुख्य खबर से सीधे संबंधित हो।
- sound_search और scene_type भी दें, लेकिन बिना असली सत्यापित SFX फाइल के कोई घटना-ध्वनि न बनाएं।
- केवल valid JSON दें, Markdown नहीं।

संरचना:
{{
 "short": {{"title":"...", "narration":"...", "description":"...", "tags":["..."], "scenes":[{{"caption":"...", "visual_search":"...", "sound_search":"...", "scene_type":"general"}}]}},
 "long": {{"title":"...", "narration":"...", "description":"...", "tags":["..."], "scenes":[{{"caption":"...", "visual_search":"...", "sound_search":"...", "scene_type":"general"}}]}}
}}
"""
    result = ask_gemini(prompt)
    for kind in ("short", "long"):
        part = result.get(kind) or {}
        for field in ("title", "narration", "description"):
            if not part.get(field):
                raise RuntimeError(f"Gemini response me {kind}.{field} missing hai.")
        if not isinstance(part.get("scenes"), list):
            part["scenes"] = []
        # Reject obviously incomplete scripts; never pad with invented facts.
        words = len(str(part.get("narration", "")).split())
        if kind == "short" and words < 65:
            print(f"Warning: short narration is brief ({words} words); actual runtime may be under 45 seconds.")
        if kind == "long" and words < 300:
            print(f"Warning: long narration is short ({words} words); source material may not support 4-5 minutes.")
        result[kind] = part
    return result


# ------------------------- media search + licensing -------------------------

VIDEO_EXTENSIONS = (".webm", ".ogv", ".mp4", ".mov", ".m4v")
IMAGE_EXTENSIONS = (".jpg", ".jpeg", ".png", ".webp")


def commons_is_cooled_down():
    try:
        data = json.loads(COMMONS_COOLDOWN_FILE.read_text(encoding="utf-8"))
        until = float(data.get("until", 0))
        if time.time() < until:
            print("Wikimedia Commons cooldown active; skipping Commons.")
            return True
    except Exception:
        pass
    return False


def set_commons_cooldown():
    try:
        COMMONS_COOLDOWN_FILE.write_text(
            json.dumps({"until": time.time() + COMMONS_COOLDOWN_SECONDS}),
            encoding="utf-8"
        )
    except Exception:
        pass


def allowed_commons_license(meta):
    name = plain_meta((meta.get("LicenseShortName") or {}).get("value", "")).lower()
    url = plain_meta((meta.get("LicenseUrl") or {}).get("value", "")).lower()
    combined = name + " " + url
    if any(x in combined for x in (
        "noncommercial", "non-commercial", "-nc", "/nc",
        "no derivatives", "no-derivatives", "-nd", "/nd"
    )):
        return False
    return any(x in combined for x in (
        "cc0", "public domain", "cc by", "cc-by",
        "creativecommons.org/licenses/by/"
    ))


def download_media(url, target, max_mb=MAX_DOWNLOAD_MB):
    if not url or not str(url).startswith("https://"):
        return False
    try:
        with SESSION.get(url, stream=True, timeout=(15, 90)) as response:
            response.raise_for_status()
            size = 0
            with target.open("wb") as output:
                for chunk in response.iter_content(1024 * 512):
                    if chunk:
                        size += len(chunk)
                        if size > max_mb * 1024 * 1024:
                            raise RuntimeError("media too large")
                        output.write(chunk)
        if target.exists() and target.stat().st_size >= 5000:
            return True
    except Exception as exc:
        print("Download failed:", str(exc)[:120])
    target.unlink(missing_ok=True)
    return False


def find_commons_media(search_term, index):
    global COMMONS_SEARCH_COUNT
    if not search_term or COMMONS_SEARCH_COUNT >= COMMONS_MAX_SEARCHES_PER_RUN or commons_is_cooled_down():
        return None
    # One API request per scene, image+video results together.
    COMMONS_SEARCH_COUNT += 1
    try:
        params = {
            "action": "query", "format": "json", "generator": "search",
            "gsrsearch": str(search_term),
            "gsrnamespace": 6, "gsrlimit": 18, "prop": "imageinfo",
            "iiprop": "url|extmetadata|mediatype"
        }
        response = safe_request("GET", WIKIMEDIA_API, params=params, timeout=35)
        pages = list(response.json().get("query", {}).get("pages", {}).values())
        # Prefer actual moving video; accept still images as a backup.
        pages.sort(key=lambda p: 0 if str((p.get("imageinfo") or [{}])[0].get("mediatype")) == "VIDEO" else 1)
        for page in pages:
            info = (page.get("imageinfo") or [{}])[0]
            url = info.get("url", "")
            suffix = Path(url.split("?")[0]).suffix.lower()
            if not url or suffix not in VIDEO_EXTENSIONS + IMAGE_EXTENSIONS:
                continue
            meta = info.get("extmetadata", {})
            if not allowed_commons_license(meta):
                continue
            kind = "video" if suffix in VIDEO_EXTENSIONS else "image"
            target = ASSETS / f"commons_{kind}_{index}{suffix}"
            if not download_media(url, target):
                continue
            title = page.get("title", "Commons media")
            artist = plain_meta((meta.get("Artist") or {}).get("value"), "Author not listed")
            license_name = plain_meta((meta.get("LicenseShortName") or {}).get("value"), "Licence listed on file page")
            license_url = plain_meta((meta.get("LicenseUrl") or {}).get("value"), "")
            page_url = "https://commons.wikimedia.org/wiki/" + quote(title.replace(" ", "_"))
            credit = f"{title} — {artist} — {license_name} {license_url} — {page_url}"
            return {"path": target, "kind": kind, "credit": credit, "source_page": page_url, "provider": "Wikimedia Commons"}
    except Exception as exc:
        print("Commons search failed:", str(exc)[:160])
        if "429" in str(exc):
            set_commons_cooldown()
    return None


def allowed_openverse_license(item):
    lic = re.sub(r"[^a-z]", "", str(item.get("license", "")).lower())
    return lic in {"cc0", "pdm", "by", "bysa"}


def find_openverse_image(search_term, index):
    if not search_term:
        return None
    try:
        response = safe_request(
            "GET", "https://api.openverse.org/v1/images/",
            params={"q": search_term, "page_size": 8, "license": "cc0,by,by-sa,pdm", "mature": "false"},
            timeout=30
        )
        for item in response.json().get("results", []):
            if not allowed_openverse_license(item):
                continue
            url = item.get("url") or ""
            if not url.startswith("https://"):
                continue
            ext = "." + str(item.get("filetype") or "jpg").lower().lstrip(".")
            if ext not in IMAGE_EXTENSIONS:
                ext = ".jpg"
            target = ASSETS / f"openverse_image_{index}{ext}"
            if not download_media(url, target, 30):
                continue
            title = plain_meta(item.get("title"), "Openverse image")
            creator = plain_meta(item.get("creator"), "Author not listed")
            license_name = str(item.get("license", "unknown"))
            license_url = str(item.get("license_url", ""))
            page_url = str(item.get("foreign_landing_url") or item.get("detail_url") or "https://openverse.org/")
            credit = f"{title} — {creator} — {license_name} {license_url} — {page_url} (Openverse)"
            return {"path": target, "kind": "image", "credit": credit, "source_page": page_url, "provider": "Openverse"}
    except Exception as exc:
        print("Openverse search failed:", str(exc)[:150])
    return None


def find_pexels_media(search_term, index):
    key = os.getenv("PEXELS_API_KEY", "").strip()
    if not key or not search_term:
        return None
    headers = {"Authorization": key}
    for kind, endpoint in [
        ("video", "https://api.pexels.com/videos/search"),
        ("image", "https://api.pexels.com/v1/search")
    ]:
        try:
            response = safe_request("GET", endpoint, headers=headers,
                                    params={"query": search_term, "per_page": 8}, timeout=30)
            data = response.json()
            results = data.get("videos" if kind == "video" else "photos", [])
            for item in results:
                if kind == "video":
                    files = sorted(item.get("video_files", []),
                                   key=lambda x: (x.get("width", 0), x.get("height", 0)), reverse=True)
                    url = next((x.get("link") for x in files if x.get("link")), "")
                    ext = ".mp4"
                else:
                    url = (item.get("src") or {}).get("large") or ""
                    ext = ".jpg"
                target = ASSETS / f"pexels_{kind}_{index}{ext}"
                if download_media(url, target):
                    page = item.get("url", "https://www.pexels.com/")
                    creator = item.get("user", {}).get("name", "Pexels contributor") if kind == "video" else item.get("photographer", "Pexels contributor")
                    return {"path": target, "kind": kind,
                            "credit": f"{creator} — Pexels media — {page}",
                            "source_page": page, "provider": "Pexels"}
        except Exception as exc:
            print("Pexels search failed:", str(exc)[:140])
    return None


def find_pixabay_media(search_term, index):
    key = os.getenv("PIXABAY_API_KEY", "").strip()
    if not key or not search_term:
        return None
    for kind, endpoint in [
        ("video", "https://pixabay.com/api/videos/"),
        ("image", "https://pixabay.com/api/")
    ]:
        try:
            response = safe_request("GET", endpoint,
                                    params={"key": key, "q": search_term, "per_page": 8, "safesearch": "true"},
                                    timeout=30)
            for item in response.json().get("hits", []):
                if kind == "video":
                    variants = item.get("videos", {})
                    variant = variants.get("medium") or variants.get("small") or variants.get("large") or {}
                    url, ext = variant.get("url", ""), ".mp4"
                else:
                    url, ext = item.get("webformatURL", ""), ".jpg"
                target = ASSETS / f"pixabay_{kind}_{index}{ext}"
                if download_media(url, target):
                    page = item.get("pageURL", "https://pixabay.com/")
                    return {"path": target, "kind": kind,
                            "credit": f"Pixabay Content License — {page}",
                            "source_page": page, "provider": "Pixabay"}
        except Exception as exc:
            print("Pixabay search failed:", str(exc)[:140])
    return None


def find_nasa_media(search_term, index):
    if not search_term:
        return None
    try:
        response = safe_request(
            "GET", "https://images-api.nasa.gov/search",
            params={"q": search_term, "media_type": "image,video"}, timeout=30
        )
        for item in response.json().get("collection", {}).get("items", [])[:8]:
            data = (item.get("data") or [{}])[0]
            if data.get("media_type") not in ("image", "video"):
                continue
            href = item.get("href", "")
            if not href:
                continue
            assets_response = safe_request("GET", href, timeout=25)
            urls = assets_response.json()
            url = next((u for u in urls if str(u).lower().split("?")[0].endswith((".mp4", ".jpg", ".jpeg", ".png"))), "")
            if not url:
                continue
            ext = Path(url.split("?")[0]).suffix.lower()
            kind = "video" if ext == ".mp4" else "image"
            target = ASSETS / f"nasa_{kind}_{index}{ext}"
            if download_media(url, target):
                page = f"https://images.nasa.gov/details/{data['nasa_id']}" if data.get("nasa_id") else href
                credit = f"NASA — {data.get('title', 'NASA media')} — {page}; item-specific third-party restrictions must be checked"
                return {"path": target, "kind": kind, "credit": credit,
                        "source_page": page, "provider": "NASA"}
    except Exception as exc:
        print("NASA search failed:", str(exc)[:140])
    return None


def find_archive_media(search_term, index):
    if not search_term:
        return None
    try:
        response = safe_request(
            "GET", "https://archive.org/advancedsearch.php",
            params={
                "q": f'({search_term}) AND mediatype:movies AND (licenseurl:*creativecommons.org* OR licenseurl:*publicdomain*)',
                "fl[]": ["identifier", "title", "creator", "licenseurl"],
                "rows": 8, "output": "json"
            }, timeout=35
        )
        docs = response.json().get("response", {}).get("docs", [])
        for doc in docs:
            ident = doc.get("identifier")
            license_url = str(doc.get("licenseurl") or "")
            lic = license_url.lower()
            if not ident or not (
                "creativecommons.org/publicdomain" in lic or
                "creativecommons.org/licenses/by/" in lic or
                "creativecommons.org/licenses/by-sa/" in lic
            ):
                continue
            md_response = safe_request("GET", f"https://archive.org/metadata/{quote(ident)}", timeout=30)
            files = md_response.json().get("files", [])
            fobj = next((
                x for x in files
                if str(x.get("name", "")).lower().endswith(VIDEO_EXTENSIONS)
                and str(x.get("size", "0")).isdigit()
                and int(x.get("size") or 0) < MAX_DOWNLOAD_MB * 1024 * 1024
            ), None)
            if not fobj:
                continue
            name = fobj["name"]
            ext = Path(name).suffix.lower()
            target = ASSETS / f"archive_video_{index}{ext}"
            url = f"https://archive.org/download/{quote(ident)}/{quote(name)}"
            if download_media(url, target):
                page = f"https://archive.org/details/{ident}"
                return {"path": target, "kind": "video",
                        "credit": f"{doc.get('title', ident)} — {doc.get('creator', 'Creator not listed')} — {license_url} — {page}",
                        "source_page": page, "provider": "Internet Archive"}
    except Exception as exc:
        print("Internet Archive search failed:", str(exc)[:140])
    return None


def collect_scene_videos(scenes, fallback_topic):
    """Search several free/open providers with focused scene and story queries."""
    items, credits = [], []
    providers = []
    if os.getenv("PEXELS_API_KEY", "").strip():
        providers.append(("Pexels", find_pexels_media))
    if os.getenv("PIXABAY_API_KEY", "").strip():
        providers.append(("Pixabay", find_pixabay_media))
    providers.extend([
        ("Openverse", find_openverse_image),
        ("Internet Archive", find_archive_media),
    ])
    topic_text = str(fallback_topic).lower()
    if any(word in topic_text for word in ("space", "nasa", "moon", "mars", "planet", "satellite", "अंतरिक्ष", "चंद्र", "मंगल")):
        providers.append(("NASA", find_nasa_media))
    providers.append(("Wikimedia Commons", find_commons_media))

    for i, scene in enumerate(scenes):
        caption = str(scene.get("caption", "")).strip()
        primary = str(scene.get("visual_search", "")).strip()
        # Keep queries grounded in the actual scene; avoid searching vague words only.
        queries = []
        for q in (primary, caption, fallback_topic):
            q = re.sub(r"\s+", " ", q).strip(" ,.-")
            if q and q.lower() not in [x.lower() for x in queries]:
                queries.append(q[:120])
        item = None
        # Two query variants per scene are enough to improve recall without flooding providers.
        for query in queries[:2]:
            for provider_name, search_fn in providers:
                item = search_fn(query, i)
                if item:
                    print(f"Scene {i+1}: media found from {provider_name} using '{query}'")
                    break
            if item:
                break
        items.append(item)
        if item:
            credits.append(item["credit"])
            print(f"Scene {i+1}: {item['kind']} from {item.get('provider', provider_name)} — {item['source_page']}")
        else:
            print(f"Scene {i+1}: no matching openly licensed media after free-source search; branded info card will be used.")
        time.sleep(0.4)
    found = sum(1 for x in items if x)
    print(f"MEDIA SUMMARY: {found}/{len(items)} scenes have downloaded open-licensed visuals.")
    return items, credits


# ------------------------- graphics / anchor -------------------------

def create_lowerthird(caption, vertical, filename):
    width, height = (1080, 1920) if vertical else (1920, 1080)
    overlay = Image.new("RGBA", (width, height), (0, 0, 0, 0))
    draw = ImageDraw.Draw(overlay, "RGBA")
    latin = get_latin_font(24 if vertical else 30)
    # Broadcast header
    header_h = int(height * (0.075 if vertical else 0.105))
    draw.rectangle((0, 0, width, header_h), fill=(3, 8, 20, 238))
    draw.rectangle((0, 0, width, max(9, height // 125)), fill=(225, 25, 42, 255))
    draw.text((int(width*.035), int(header_h*.28)), "TREND DUNIYA", font=latin, fill=(255,255,255,255))
    pill = (int(width*.70), int(header_h*.20), int(width*.96), int(header_h*.82))
    draw.rounded_rectangle(pill, radius=12, fill=(205, 18, 36, 250))
    draw.text((int(width*.72), int(header_h*.32)), "BREAKING NEWS", font=latin, fill=(255,255,255,255))
    # Main caption band; intentionally wide and high-contrast for phone screens.
    top = int(height * (0.715 if vertical else 0.735))
    bottom = int(height * 0.925)
    draw.rectangle((0, top, width, bottom), fill=(3, 7, 17, 235))
    draw.rectangle((0, top, int(width*.30), top + max(10, height//95)), fill=(230, 32, 48, 255))
    font = get_font(54 if vertical else 48)
    max_text_width = int(width * (0.88 if vertical else 0.70))
    lines = wrap_text(draw, caption or "मुख्य खबर", font, max_text_width)[:3]
    line_h = int(font.size * 1.28)
    block_h = len(lines) * line_h
    y = top + max(18, (bottom-top-block_h)//2)
    for line in lines:
        draw.text((int(width*.035), y), line, font=font, fill=(255,255,255,255),
                  stroke_width=2, stroke_fill=(0,0,0,255))
        y += line_h
    # Scrolling ticker strip
    ticker_h = height - bottom
    draw.rectangle((0, bottom, width, height), fill=(190, 15, 30, 255))
    overlay.save(filename)
    ticker = Image.new("RGBA", (width * 3, ticker_h), (190, 15, 30, 255))
    td = ImageDraw.Draw(ticker)
    ticker_text = "   ताज़ा खबरें  •  सही जानकारी  •  देश-दुनिया की बड़ी खबरें  •  "
    ticker_font = get_font(27 if vertical else 25)
    for pos in (0, width, width * 2):
        td.text((pos + int(width*.035), int(ticker.height*.12)), ticker_text,
                font=ticker_font, fill=(255,255,255,255))
    ticker.save(filename.with_name(filename.stem + "_ticker.png"))


def create_anchor_overlay(vertical, filename):
    """Create a framed pink-anchor panel; FFmpeg adds subtle camera motion.

    Motion is limited to a gentle camera drift/scale of the portrait panel.
    A still PNG cannot produce real lip-sync, facial expressions, or natural
    independent hand/body movement; that requires an actual talking-avatar model.
    """
    anchor_path = Path("TrendDuniya_anchor.png")
    if not anchor_path.exists():
        raise RuntimeError("TrendDuniya_anchor.png missing hai. Pink anchor PNG ko repository root me rakhein.")
    source = Image.open(anchor_path).convert("RGB")
    panel_w = 455 if vertical else 500
    max_h = 760 if vertical else 690
    panel_h = int(panel_w * source.height / source.width)
    if panel_h > max_h:
        panel_h = max_h
        panel_w = int(panel_h * source.width / source.height)
    source = source.resize((panel_w, panel_h), Image.Resampling.LANCZOS)
    frame = Image.new("RGBA", (panel_w + 18, panel_h + 18), (5, 10, 22, 245))
    mask = Image.new("L", frame.size, 0)
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, frame.width-1, frame.height-1), radius=24, fill=255)
    photo = Image.new("RGBA", (panel_w, panel_h), (0, 0, 0, 0))
    photo.paste(source, (0, 0))
    frame.alpha_composite(photo, (9, 9))
    frame.putalpha(mask)
    d = ImageDraw.Draw(frame)
    d.rounded_rectangle((1, 1, frame.width-2, frame.height-2), radius=23,
                        outline=(230, 32, 48, 255), width=6)
    d.rounded_rectangle((7, 7, frame.width-8, frame.height-8), radius=19,
                        outline=(232, 184, 75, 210), width=2)
    frame.save(filename)


def create_fallback_scene(caption, vertical, filename, index):
    """Clearly branded editorial card, not unrelated stock footage or fake event footage."""
    width, height = (1080, 1920) if vertical else (1920, 1080)
    image = Image.new("RGB", (width, height), (10, 18, 34))
    draw = ImageDraw.Draw(image)
    # restrained broadcast texture
    for y in range(0, height, max(30, height // 24)):
        draw.line((0, y, width, y), fill=(18, 32, 54), width=1)
    draw.rectangle((0, 0, width, 14), fill=(220, 25, 42))
    draw.text((int(width*.07), int(height*.22)), "TREND DUNIYA", font=get_latin_font(34 if vertical else 28),
              fill=(245, 55, 70))
    draw.text((int(width*.07), int(height*.34)), "खबर से जुड़ी जानकारी", font=get_font(42 if vertical else 34),
              fill=(225,225,235))
    y = int(height*.45)
    for line in wrap_text(draw, caption or "मुख्य खबर", get_font(50 if vertical else 40), int(width*.84))[:4]:
        draw.text((int(width*.07), y), line, font=get_font(50 if vertical else 40),
                  fill="white", stroke_width=1, stroke_fill=(0,0,0))
        y += int(height*.065)
    draw.text((int(width*.07), int(height*.88)), "सांकेतिक सूचना कार्ड • वास्तविक घटना का दृश्य नहीं",
              font=get_font(24 if vertical else 20), fill=(185,195,210))
    image.save(filename, quality=92)


# ------------------------- scene rendering -------------------------

def _normalize_video_clip(source, duration, output, vertical, caption):
    size = "1080:1920" if vertical else "1920:1080"
    overlay = output.with_name(output.stem + "_lowerthird.png")
    create_lowerthird(caption, vertical, overlay)
    ticker = overlay.with_name(overlay.stem + "_ticker.png")
    anchor = output.with_name(output.stem + "_anchor.png")
    create_anchor_overlay(vertical, anchor)
    run_command([
        "ffmpeg", "-y", "-stream_loop", "-1", "-i", str(source), "-i", str(overlay),
        "-i", str(ticker), "-loop", "1", "-i", str(anchor), "-t", f"{duration:.3f}",
        "-filter_complex",
        f"[0:v]scale={size}:force_original_aspect_ratio=increase,crop={size},fps=30[base];"
        "[base][1:v]overlay=0:0[tmp];"
        "[3:v]scale=w='iw*(1+0.010*sin(t*1.15))':h='ih*(1+0.010*sin(t*1.15))':eval=frame[anchor_move];"
        + ("[tmp][anchor_move]overlay=x='W-w-22+5*sin(t*0.75)':y='H*0.39+5*sin(t*0.95)'[anchored];" if vertical else "[tmp][anchor_move]overlay=x='W-w-48+6*sin(t*0.75)':y='H-h-92+5*sin(t*0.95)'[anchored];")
        + "[anchored][2:v]overlay=x='W-mod(t*150\\,W+overlay_w)':y=H-h,format=yuv420p[v]",
        "-map", "[v]", "-an", "-c:v", "libx264", "-preset", "faster", "-crf", "21", "-pix_fmt", "yuv420p", "-movflags", "+faststart", str(output)
    ])


def _normalize_photo_clip(source, duration, output, vertical, caption):
    size = "1080:1920" if vertical else "1920:1080"
    overlay = output.with_name(output.stem + "_lowerthird.png")
    create_lowerthird(caption, vertical, overlay)
    ticker = overlay.with_name(overlay.stem + "_ticker.png")
    anchor = output.with_name(output.stem + "_anchor.png")
    create_anchor_overlay(vertical, anchor)
    run_command([
        "ffmpeg", "-y", "-loop", "1", "-framerate", "30", "-i", str(source), "-i", str(overlay),
        "-i", str(ticker), "-loop", "1", "-i", str(anchor), "-t", f"{duration:.3f}",
        "-filter_complex",
        f"[0:v]scale={size}:force_original_aspect_ratio=increase,crop={size},setsar=1[base];"
        "[base][1:v]overlay=0:0[tmp];"
        "[3:v]scale=w='iw*(1+0.010*sin(t*1.15))':h='ih*(1+0.010*sin(t*1.15))':eval=frame[anchor_move];"
        + ("[tmp][anchor_move]overlay=x='W-w-22+5*sin(t*0.75)':y='H*0.39+5*sin(t*0.95)'[anchored];" if vertical else "[tmp][anchor_move]overlay=x='W-w-48+6*sin(t*0.75)':y='H-h-92+5*sin(t*0.95)'[anchored];")
        + "[anchored][2:v]overlay=x='W-mod(t*150\\,W+overlay_w)':y=H-h,format=yuv420p[v]",
        "-map", "[v]", "-an", "-c:v", "libx264", "-preset", "veryfast", "-crf", "24",
        "-r", "30", "-pix_fmt", "yuv420p", "-movflags", "+faststart", str(output)
    ])


def audio_duration(audio_file):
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


def render_animated_video(narration, scenes, video_infos, audio_file, output_file, vertical=False):
    total_audio = audio_duration(audio_file)
    scenes = [x for x in scenes if isinstance(x, dict)] or [
        {"caption": x, "visual_search": x} for x in split_narration(narration, 100)
    ]
    scenes = scenes[:18]
    folder = BASE / (safe_name(output_file.stem) + "_scenes")
    folder.mkdir(exist_ok=True)

    # Keep every scene and its share of narration. Missing footage becomes an
    # explicitly labelled topic card, never unrelated media and never a crash.
    weights = [max(18, len(str(scene.get("caption", "")))) for scene in scenes]
    total_weight = sum(weights) or 1
    clips = []
    for i, scene in enumerate(scenes):
        item = video_infos[i] if i < len(video_infos) else None
        caption = str(scene.get("caption", "")).strip() or f"खबर का दृश्य {i+1}"
        duration = max(1.0, total_audio * weights[i] / total_weight)
        clip = folder / f"scene_{i:02d}.mp4"
        if item and Path(item.get("path", "")).exists():
            if item.get("kind") == "image":
                _normalize_photo_clip(item["path"], duration, clip, vertical, caption)
            else:
                _normalize_video_clip(item["path"], duration, clip, vertical, caption)
            print(f"Scene {i+1}: verified media used ({item.get('provider', 'source')})")
        else:
            card = folder / f"scene_{i:02d}_card.jpg"
            create_fallback_scene(caption, vertical, card, i)
            _normalize_photo_clip(card, duration, clip, vertical, caption)
            print(f"Scene {i+1}: labelled information card used; no matching licensed footage found.")
        clips.append(clip)

    concat_file = folder / "video_concat.txt"
    with concat_file.open("w", encoding="utf-8") as output:
        for clip in clips:
            output.write("file '" + str(clip.resolve()).replace("'", "'\\''") + "'\n")
    silent_video = folder / "joined_video.mp4"
    run_command([
        "ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", str(concat_file),
        "-c", "copy", str(silent_video)
    ])

    logo = Path("TrendDuniya_logo.png")
    inputs = ["ffmpeg", "-y", "-i", str(silent_video), "-i", str(audio_file)]
    # Apply loudness normalization inside the complex audio graph. Do not add
    # a separate -af here: FFmpeg rejects a second simple audio filter on the
    # same stream after it has already been processed by -filter_complex.
    audio_graph = "[1:a]volume=1.0,apad,loudnorm=I=-16:TP=-1.5:LRA=11[voice]"
    if logo.exists():
        inputs += ["-i", str(logo)]
        filtergraph = audio_graph + ";[2:v]scale=105:-1[logo];[0:v][logo]overlay=W-w-24:24:format=auto[v]"
        maps = ["-map", "[v]", "-map", "[voice]"]
    else:
        filtergraph = audio_graph
        maps = ["-map", "0:v:0", "-map", "[voice]"]
    run_command(inputs + ["-filter_complex", filtergraph] + maps + [
        "-t", f"{total_audio:.3f}", "-c:v", "libx264", "-preset", "faster",
        "-crf", "19", "-r", "30", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k",
        "-movflags", "+faststart", str(output_file)
    ])
    if not output_file.exists() or output_file.stat().st_size < 10000:
        raise RuntimeError("Final video create nahi hui; upload roka gaya.")
    probe = subprocess.run(
        ["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height", "-of", "json", str(output_file)],
        check=True, capture_output=True, text=True
    )
    stream = (json.loads(probe.stdout).get("streams") or [{}])[0]
    expected = (1080, 1920) if vertical else (1920, 1080)
    actual = (stream.get("width"), stream.get("height"))
    if actual != expected:
        raise RuntimeError(f"Video resolution mismatch: {actual}; expected {expected}. Upload roka gaya.")
    print(f"News video created: {output_file} | resolution={actual[0]}x{actual[1]} | audio={total_audio:.1f}s")


# ------------------------- thumbnail -------------------------

def make_thumbnail(title, filename):
    image = Image.new("RGB", (1280, 720), (12, 18, 34))
    draw = ImageDraw.Draw(image)
    draw.rectangle((0, 0, 1280, 16), fill=(225, 35, 48))
    draw.text((60, 50), "TREND DUNIYA", font=get_font(58), fill=(255, 65, 75))
    y = 245
    for line in wrap_text(draw, title, get_font(66), 1120)[:4]:
        draw.text((60, y), line, font=get_font(66), fill="white",
                  stroke_width=2, stroke_fill=(0, 0, 0))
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
        Path("token.json").write_text(creds.to_json(), encoding="utf-8")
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
    media = MediaFileUpload(str(video_file), mimetype="video/mp4",
                            chunksize=8 * 1024 * 1024, resumable=True)
    request = youtube.videos().insert(part="snippet,status", body=body, media_body=media)
    response = None
    while response is None:
        status, response = request.next_chunk()
        if status:
            print("Upload progress:", int(status.progress() * 100), "%")
    video_id = response["id"]
    print("Uploaded:", title, "https://www.youtube.com/watch?v=" + video_id)
    return video_id


# ------------------------- voice + audio -------------------------

async def make_voice(text, output_file):
    narration = str(text or "").strip()
    if not narration:
        raise RuntimeError("Gemini narration empty hai; voice generate nahi ho sakti.")
    output_file = Path(output_file)
    output_file.parent.mkdir(parents=True, exist_ok=True)
    communicate = edge_tts.Communicate(
        text=narration, voice=VOICE, rate=VOICE_RATE, pitch=VOICE_PITCH
    )
    await communicate.save(str(output_file))
    if not output_file.exists() or output_file.stat().st_size < 1000:
        raise RuntimeError("Edge TTS ne valid voice audio create nahi ki.")
    print(f"Hindi female presenter voice created: {output_file}")


def process_video(kind, data, today, topic_title, source_links, vertical):
    audio = BASE / f"{kind}.mp3"
    video = BASE / f"TrendDuniya_{kind.title()}_{today}.mp4"
    asyncio.run(make_voice(data["narration"], audio))
    scenes = data.get("scenes") or [
        {"caption": p, "visual_search": topic_title}
        for p in split_narration(data["narration"], 110)
    ]
    scenes = scenes[:18]
    video_infos, credits = collect_scene_videos(scenes, topic_title)
    render_animated_video(data["narration"], scenes, video_infos, audio, video, vertical)

    description = str(data["description"]) + (
        "\n\nदृश्य सूचना: उपलब्ध खुले लाइसेंस वाले फोटो/वीडियो विषय से संबंधित दृश्य हैं; "
        "इन्हें घटना के उसी स्थान/समय का प्रमाण न मानें। जिन दृश्यों के लिए उपयुक्त "
        "लाइसेंस प्राप्त मीडिया नहीं मिला, वहाँ स्पष्ट सूचना कार्ड दिखाया गया है।"
        "\n\nस्रोत / अधिक जानकारी:\n" + source_links
    )
    if credits:
        description += "\n\nमीडिया श्रेय:\n" + "\n".join(credits[:18])
    if vertical:
        description += "\n\n#Shorts #TrendDuniya"
    else:
        description += "\n\nTrendDuniya को Subscribe करें।"
    return video, description


# ------------------------- full daily run -------------------------

def main():
    print("\n========== TREND DUNIYA AI ==========\n")
    # Fail early with a clear message instead of creating broken/low-resolution files.
    for binary in ("ffmpeg", "ffprobe"):
        if subprocess.run(["bash", "-lc", f"command -v {binary}"], capture_output=True).returncode != 0:
            raise RuntimeError(f"{binary} install nahi hai; GitHub Actions me FFmpeg install step check karein.")
    today = datetime.date.today().isoformat()
    print("1. Trending topics...")
    topics = get_trending_topics()
    if not topics:
        raise RuntimeError("RSS se koi topic nahi mila.")
    # Choose a topic deterministically by date, avoiding always selecting the first RSS item.
    day_index = datetime.date.today().toordinal() % min(len(topics), 12)
    selected = topics[day_index]
    print("Selected:", selected["category"], "-", selected["title"])

    print("2. Gemini scripts...")
    scripts = make_scripts(selected, topics)
    source_links = "\n".join(x["link"] for x in topics[:8] if x.get("link"))
    with open(BASE / f"scripts_{today}.json", "w", encoding="utf-8") as output:
        json.dump(scripts, output, ensure_ascii=False, indent=2)

    print("3. Short video: Hindi voice, topic visuals, pink presenter portrait...")
    short_video, short_description = process_video(
        "short", scripts["short"], today, selected["title"], source_links, True
    )

    print("4. Long video: Hindi voice, topic visuals, pink presenter portrait...")
    long_video, long_description = process_video(
        "long", scripts["long"], today, selected["title"], source_links, False
    )

    thumbnail = BASE / f"thumbnail_{today}.jpg"
    make_thumbnail(scripts["long"]["title"], thumbnail)

    upload_enabled = os.getenv("UPLOAD_ENABLED", "false").strip().lower() in ("1", "true", "yes", "on")
    if not upload_enabled:
        print("UPLOAD_ENABLED=false: videos rendered; YouTube upload intentionally skipped.")
        print("Short file:", short_video)
        print("Long file:", long_video)
        return

    print("5. Connecting YouTube...")
    youtube = youtube_login()
    target = os.getenv("UPLOAD_TARGET", "short").strip().lower()
    if target not in ("short", "long"):
        raise RuntimeError("UPLOAD_TARGET sirf 'short' ya 'long' ho sakta hai. Ek run mein ek hi upload allowed hai.")
    try:
        if target == "short":
            print("6. Uploading Short (one upload maximum this run)...")
            video_id = upload_video(
                youtube, short_video, scripts["short"]["title"], short_description,
                scripts["short"].get("tags", []), True
            )
        else:
            print("6. Uploading Long (one upload maximum this run)...")
            video_id = upload_video(
                youtube, long_video, scripts["long"]["title"], long_description,
                scripts["long"].get("tags", []), False
            )
    except Exception as exc:
        message = str(exc)
        if "uploadLimitExceeded" in message or "exceeded the number of videos" in message:
            print("YOUTUBE DAILY UPLOAD LIMIT REACHED. No second upload will be attempted.")
            print("Both rendered files are safe in output/: ", short_video, long_video)
            print("Wait at least 24 hours and check YouTube Studio before enabling uploads again.")
            return
        raise
    print("Uploaded successfully:", "https://www.youtube.com/watch?v=" + video_id)
    if target == "long":
        print("7. Uploading thumbnail...")
        try:
            youtube.thumbnails().set(
                videoId=video_id,
                media_body=MediaFileUpload(str(thumbnail), mimetype="image/jpeg")
            ).execute()
            print("Thumbnail uploaded.")
        except Exception as exc:
            print("Thumbnail upload warning:", str(exc))
    print("\n========== PROCESS COMPLETE ==========")


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        print("\nPROCESS FAILED:", str(exc))
        raise
