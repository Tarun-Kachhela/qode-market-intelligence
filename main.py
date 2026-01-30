from concurrent.futures import ThreadPoolExecutor
from scraper import scrape_hashtag
from processor import process_tweets
from analysis import generate_signal, plot_signal
from storage import save_parquet

HASHTAGS = ["#nifty50", "#sensex", "#banknifty", "#intraday"]

def main():
    all_tweets = []

    with ThreadPoolExecutor(max_workers=1) as executor:
        results = executor.map(scrape_hashtag, HASHTAGS)

    for tweets in results:
        all_tweets.extend(tweets)

    df = process_tweets(all_tweets)

    if df.empty:
        print("❌ No data to process. Exiting safely.")
        return

    df = generate_signal(df)
    save_parquet(df)
    plot_signal(df)

    print(f"✅ Collected {len(df)} tweets")

if __name__ == "__main__":
    main()
