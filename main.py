import os
import datetime
import feedparser
import html

CHANNEL_NAME = "TrendDuniya"

FEEDS = {
    "Top News": "https://news.google.com/rss?hl=hi-IN&gl=IN&ceid=IN:hi",
    "Technology": "https://news.google.com/rss/search?q=Technology+OR+AI&hl=hi-IN&gl=IN&ceid=IN:hi",
    "Entertainment": "https://news.google.com/rss/search?q=Entertainment&hl=hi-IN&gl=IN&ceid=IN:hi",
    "Sports": "https://news.google.com/rss/search?q=Sports&hl=hi-IN&gl=IN&ceid=IN:hi",
    "Education": "https://news.google.com/rss/search?q=Education&hl=hi-IN&gl=IN&ceid=IN:hi",
    "Interesting Facts": "https://news.google.com/rss/search?q=Science+OR+Interesting+Facts&hl=hi-IN&gl=IN&ceid=IN:hi"
}

def get_trending_topics():
    topics = []
    seen = set()

    for category, url in FEEDS.items():
        feed = feedparser.parse(url)

        for entry in feed.entries[:5]:
            title = html.unescape(entry.get("title", "")).strip()

            if title and title.lower() not in seen:
                seen.add(title.lower())
                topics.append({
                    "category": category,
                    "title": title,
                    "link": entry.get("link", "")
                })

    return topics


def make_short_script(topic):
    return f"""
नमस्कार दोस्तों!

आज की बड़ी खबर है: {topic}

आइए जानते हैं इसके बारे में।
इस खबर से जुड़ी महत्वपूर्ण जानकारी सामने आई है।
इस विषय पर आगे क्या होता है, यह देखना दिलचस्प होगा।

ऐसी ही नई जानकारियों के लिए TrendDuniya को Subscribe करें।
धन्यवाद!
"""


def make_long_script(topic):
    return f"""
नमस्कार दोस्तों, स्वागत है आपका TrendDuniya में।

आज हम विस्तार से बात करेंगे:
{topic}

सबसे पहले समझते हैं कि यह विषय क्या है।

इससे जुड़ी महत्वपूर्ण जानकारी और इसके संभावित प्रभावों को समझना जरूरी है।

अब जानते हैं कि आगे क्या हो सकता है।

दोस्तों, इस विषय से जुड़ी नई जानकारी मिलने पर हम आपको अपडेट देंगे।

वीडियो पसंद आए तो चैनल को Subscribe जरूर करें।

धन्यवाद!
"""


def main():
    print("================================")
    print("       TrendDuniya AI")
    print("================================")

    print("Trending topics खोज रहे हैं...")

    topics = get_trending_topics()

    if not topics:
        print("अभी कोई Topic नहीं मिला।")
        return

    os.makedirs("output", exist_ok=True)

    today = datetime.date.today().isoformat()
    filename = f"output/scripts_{today}.txt"

    with open(filename, "w", encoding="utf-8") as file:
        file.write(f"{CHANNEL_NAME} - {today}\n\n")

        for number, topic in enumerate(topics, start=1):
            file.write("=" * 50 + "\n")
            file.write(f"TOPIC {number}: {topic['category']}\n")
            file.write(topic["title"] + "\n")
            file.write("Source: " + topic["link"] + "\n\n")

            file.write("SHORT VIDEO SCRIPT\n")
            file.write(make_short_script(topic["title"]))

            file.write("\nLONG VIDEO SCRIPT\n")
            file.write(make_long_script(topic["title"]))
            file.write("\n\n")

    print("Topics found:", len(topics))
    print("Hindi scripts saved:", filename)
    print("TrendDuniya system ready!")


if __name__ == "__main__":
    main()