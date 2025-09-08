import requests
import os
from urllib.parse import urlparse
import hashlib

def fetch_image(url):
    """
    Fetch an image from the given URL and save it into Fetched_Images folder.
    Includes duplicate prevention and error handling.
    """
    try:
        # Ensure Fetched_Images directory exists
        os.makedirs("Fetched_Images", exist_ok=True)

        # Fetch the image with timeout
        response = requests.get(url, timeout=10)
        response.raise_for_status()  # Raise exception for HTTP errors

        # Validate content type (basic precaution)
        content_type = response.headers.get("Content-Type", "")
        if not content_type.startswith("image/"):
            print(f"✗ Skipping {url} — Not an image (Content-Type: {content_type})")
            return

        # Extract filename from URL
        parsed_url = urlparse(url)
        filename = os.path.basename(parsed_url.path)

        if not filename:  # If URL doesn't contain a file name
            # Create a unique hash for filename
            filename = hashlib.md5(url.encode()).hexdigest()[:8] + ".jpg"

        filepath = os.path.join("Fetched_Images", filename)

        # Prevent duplicate downloads (by checking if file exists)
        if os.path.exists(filepath):
            print(f"⚠ Duplicate skipped: {filename}")
            return

        # Save file in binary mode
        with open(filepath, "wb") as f:
            f.write(response.content)

        print(f"✓ Successfully fetched: {filename}")
        print(f"✓ Saved to {filepath}")

    except requests.exceptions.RequestException as e:
        print(f"✗ Connection error fetching {url}: {e}")
    except Exception as e:
        print(f"✗ Unexpected error: {e}")

def main():
    print("🌍 Welcome to the Ubuntu Image Fetcher")
    print("A mindful tool for collecting and sharing images\n")

    # Accept multiple URLs (comma-separated)
    urls = input("Enter image URLs (separate with commas): ").split(",")

    for url in [u.strip() for u in urls if u.strip()]:
        fetch_image(url)

    print("\n🤝 Connection strengthened. Community enriched.")

if __name__ == "__main__":
    main()
