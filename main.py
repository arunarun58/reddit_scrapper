import praw
import os

OUTPUT_FILE = "links.txt"

# Big pool of subs to cover funny, memes, fails, comedy, WTF, etc.
SUBREDDITS = [
    "funny", "memes", "dankmemes", "comedy", "wholesomememes",
    "ProgrammerHumor", "HistoryMemes", "okbuddyretard",
    "MadeMeSmile", "therewasanattempt", "facepalm",
    "Unexpected", "PublicFreakout", "ContagiousLaughter",
    "AnimalsBeingDerps", "blursedimages", "meme",
    "TikTokCringe", "HoldMyBeer", "nextfuckinglevel",
    "instant_regret", "kidsarefuckingstupid", "WTF",
    "gifs", "videos", "humor"
]

def load_existing_links():
    if not os.path.exists(OUTPUT_FILE):
        return set()
    with open(OUTPUT_FILE, "r") as f:
        return set(line.strip() for line in f if line.strip())

def save_links(new_links, existing_links):
    with open(OUTPUT_FILE, "a") as f:
        for link in new_links:
            if link not in existing_links:
                f.write(link + "\n")
                existing_links.add(link)

def fetch_reddit_videos(limit=30, sort="hot"):
    reddit = praw.Reddit(
        client_id="CLIENT_ID",
        client_secret="CLIENT_SECRET",
        user_agent="videoScraper by u/YOUR_REDDIT_USERNAME",
    )

    existing_links = load_existing_links()
    new_links = []

    for sub in SUBREDDITS:
        print(f"📥 Fetching from r/{sub} ({sort}) ...")
        subreddit = reddit.subreddit(sub)
        if sort == "new":
            submissions = subreddit.new(limit=limit)
        elif sort == "top":
            submissions = subreddit.top(limit=limit)
        else:
            submissions = subreddit.hot(limit=limit)

        for submission in submissions:
            if submission.url.endswith((".mp4", ".gif")) or \
               "youtube.com" in submission.url or \
               "youtu.be" in submission.url or \
               "v.redd.it" in submission.url or \
               "tiktok.com" in submission.url:

                if submission.url not in existing_links:
                    new_links.append(submission.url)

    save_links(new_links, existing_links)
    print(f"✅ Added {len(new_links)} new links. Total stored: {len(existing_links)}")

if __name__ == "__main__":
    # You can change sort to "new", "hot", or "top"
    fetch_reddit_videos(limit=20, sort="hot")

