import time
import random
import hashlib
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from bs4 import BeautifulSoup
from datetime import datetime, timedelta

NITTER_BASE = "https://nitter.net/search?f=tweets&q="

HEADERS = [
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64)",
    "Mozilla/5.0 (X11; Linux x86_64)",
]

def create_driver():
    options = Options()
    options.add_argument("--headless")
    options.add_argument("--disable-blink-features=AutomationControlled")
    options.add_argument("--start-maximized")
    options.add_argument(f"user-agent={random.choice(HEADERS)}")

    service = Service(ChromeDriverManager().install())
    return webdriver.Chrome(service=service, options=options)

def hash_tweet(text, user, ts):
    return hashlib.sha256(f"{text}{user}{ts}".encode()).hexdigest()

def scrape_hashtag(hashtag, limit=500):
    driver = create_driver()
    driver.get(NITTER_BASE + hashtag)

    tweets = []
    last_24h = datetime.utcnow() - timedelta(hours=24)

    for _ in range(8):
        driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
        time.sleep(random.uniform(1.2, 2.5))

    soup = BeautifulSoup(driver.page_source, "html.parser")
    items = soup.select(".timeline-item")

    for item in items:
        try:
            content = item.select_one(".tweet-content").text.strip()
            user = item.select_one(".username").text.strip()
            ts_raw = item.select_one("span.tweet-date a")["title"]
            ts = datetime.strptime(ts_raw, "%b %d, %Y · %I:%M %p UTC")

            if ts < last_24h:
                continue

            tweets.append({
                "id": hash_tweet(content, user, ts),
                "user": user,
                "timestamp": ts,
                "content": content,
                "hashtags": hashtag
            })

            if len(tweets) >= limit:
                break

        except Exception:
            continue

    driver.quit()
    return tweets
