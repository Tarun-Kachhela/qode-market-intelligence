from sklearn.feature_extraction.text import TfidfVectorizer
import matplotlib.pyplot as plt

def generate_signal(df):
    vectorizer = TfidfVectorizer(max_features=500)
    tfidf = vectorizer.fit_transform(df["content"])
    df["signal"] = tfidf.mean(axis=1)
    return df

def plot_signal(df):
    if len(df) == 0:
        return
    sample = df.sample(min(200, len(df)))
    plt.plot(sample["timestamp"], sample["signal"])
    plt.xlabel("Time")
    plt.ylabel("Signal Strength")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()
