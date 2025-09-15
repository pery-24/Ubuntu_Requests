# Ubuntu Image Fetcher
import requests
import os
from urllib.parse import urlparse

SAVE_FOLDER = "Fetched_Images"
downloaded_files = set()

def fetch_image(url):
    try:
        os.makedirs(SAVE_FOLDER, exist_ok=True)
        filename = os.path.basename(urlparse(url).path) or "downloaded_image.jpg"
        if filename in downloaded_files or os.path.exists(os.path.join(SAVE_FOLDER, filename)):
            print(f"⚠ Skipping duplicate image: {filename}")
            return
        headers = {"User-Agent": "Ubuntu Image Fetcher/1.0"}
        response = requests.get(url, timeout=10, headers=headers)
        response.raise_for_status()
        filepath = os.path.join(SAVE_FOLDER, filename)
        with open(filepath, 'wb') as f:
            f.write(response.content)
        downloaded_files.add(filename)
        print(f"✓ Successfully fetched: {filename}")
        print(f"✓ Image saved to {filepath}")
    except requests.exceptions.RequestException as e:
        print(f"✗ Connection error for {url}: {e}")
    except Exception as e:
        print(f"✗ An unexpected error occurred for {url}: {e}")

def main():
    print("Welcome to the Ubuntu Image Fetcher")
    print("A tool for mindfully collecting images from the web\n")
    urls = input("Enter image URLs separated by commas: ").split(",")
    for url in urls:
        url = url.strip()
        if url:
            fetch_image(url)
    print("\nConnection strengthened. Community enriched.")

if __name__ == "__main__":
    main()
