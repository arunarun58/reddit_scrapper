# Reddit Funny Videos & Images Downloader

 

A Python-based tool to download funny videos, GIFs, and images from Reddit using `yt-dlp` and `gallery-dl`. The downloads are saved in a `downloads/` folder with sequential numbering.

 

---

 

## Features

 

- Fetches video links from `links.txt` and downloads them using **yt-dlp**.

- Fetches image/GIF links from `links.txt` and downloads them using **gallery-dl**.

- Files are saved with **serial numbers** like `001.mp4`, `002.jpg`, etc.

- Supports re-running without downloading duplicates (for images using `gallery-dl`).

 

---

 

## Requirements

 

- Python 3.x

- [yt-dlp](https://github.com/yt-dlp/yt-dlp)

- [gallery-dl](https://github.com/mikf/gallery-dl)

-Reddit Developer Client ID & Client Secret

 

Install dependencies:

 

```bash

pip install yt-dlp gallery-dl
