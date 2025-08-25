import os
import requests
import datetime
import re
from urllib.parse import urlparse

HEADERS = {"User-Agent": "Mozilla/5.0"}
SUBREDDITS = ["Unexpected", "instant_regret", "AnimalsBeingDerps"]
DOWNLOAD_LIMIT = 5

def sanitize_filename(text):
    return re.sub(r'[\\/*?:"<>|]', "", text).strip()[:80]

def fetch_top_posts(subreddit, limit=20):
    url = f"https://www.reddit.com/r/{subreddit}/top/.json?t=day&limit={limit}"
    try:
        response = requests.get(url, headers=HEADERS)
        if response.status_code != 200:
            print(f"[!] {subreddit}取得失敗: {response.status_code}")
            return []
        data = response.json()
        return data["data"]["children"]
    except Exception as e:
        print(f"[!] APIエラー（{subreddit}）: {e}")
        return []

def download_video(url, title, subreddit, save_dir, count):
    try:
        ext = os.path.splitext(urlparse(url).path)[1]
        filename = f"{subreddit}_{count:02d}_{sanitize_filename(title)}{ext}"
        filepath = os.path.join(save_dir, filename)

        with requests.get(url, headers=HEADERS, stream=True) as r:
            r.raise_for_status()
            with open(filepath, "wb") as f:
                for chunk in r.iter_content(chunk_size=8192):
                    f.write(chunk)

        print(f"[+] 保存: {filename}")
    except Exception as e:
        print(f"[!] DL失敗: {title} - {e}")

def scrape_reddit():
    print("[*] Redditバズ動画収集開始")
    today = datetime.date.today().isoformat()
    save_dir = os.path.join("downloads", "reddit", today)
    os.makedirs(save_dir, exist_ok=True)

    for subreddit in SUBREDDITS:
        print(f"\n--- {subreddit} 処理中 ---")
        posts = fetch_top_posts(subreddit)
        count = 1

        for post in posts:
            data = post["data"]
            title = data.get("title", "no_title")
            is_video = data.get("is_video", False)
            media = data.get("media")
            url = ""

            if is_video and media and "reddit_video" in media:
                url = media["reddit_video"]["fallback_url"]
            elif "url_overridden_by_dest" in data:
                possible_url = data["url_overridden_by_dest"]
                if possible_url.endswith((".mp4", ".gifv")):
                    url = possible_url.replace(".gifv", ".mp4")

            if url:
                download_video(url, title, subreddit, save_dir, count)
                count += 1
            if count > DOWNLOAD_LIMIT:
                break

    print("\n[*] Reddit収集完了")

if __name__ == "__main__":
    scrape_reddit()
