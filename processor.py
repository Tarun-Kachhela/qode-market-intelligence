import pandas as pd
import re

def clean_text(text):
    if not isinstance(text, str):
        return ""
    text = re.sub(r"http\S+", "", text)
    text = re.sub(r"[^a-zA-Z0-9\u0900-\u097F\s]", "", text)
    return text.lower().strip()

def process_tweets(tweets):
    if not tweets:
        print("⚠️ No tweets collected.")
        return pd.DataFrame(columns=["id", "user", "timestamp", "content", "hashtags"])

    df = pd.DataFrame(tweets)

    if "content" not in df.columns:
        p
