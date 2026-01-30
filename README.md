# Qode Market Intelligence Assignment

This project scrapes Indian stock market related tweets from Twitter/X using
public Nitter instances (no paid APIs), processes and cleans the data,
stores it efficiently in Parquet format, and generates quantitative
signals using TF-IDF.

## Features
- No paid Twitter APIs
- Selenium + Nitter scraping
- Concurrent data collection
- Deduplication using hashing
- Unicode-safe text cleaning
- Parquet storage
- TF-IDF based signal generation
- Memory-efficient visualization

## Setup
```bash
pip install -r requirements.txt
