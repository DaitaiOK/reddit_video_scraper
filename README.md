# Reddit Video Scraper (WIP)

A small Python tool to fetch top posts from specified subreddits and download the video files (gifv → mp4 where possible).

## Features

* Fetches top posts of the day from configurable subreddits
* Resolves direct video links and converts `.gifv` URLs to `.mp4`
* Simple file naming with sanitized titles
* No API keys required (public JSON endpoints + User-Agent)

## Project Structure

```
buzz_scraper/
├─ main.py             # entry point
├─ reddit_scraper.py   # scraping & download logic
├─ requirements.txt    # dependencies
└─ utils.py            # (currently minimal)
```

## Setup

```bash
pip install -r requirements.txt
```

## Run

```bash
python main.py
```

## Config

Edit these in `reddit_scraper.py`:

* `SUBREDDITS = ["Unexpected", "instant_regret", "AnimalsBeingDerps"]`
* `DOWNLOAD_LIMIT = 5`
  Downloads are saved under `downloads/<subreddit>/`.

## Notes

* Be respectful of Reddit’s ToS and rate limits. Add delays if you increase volume.
* This repo is for educational/portfolio purposes.
