# Ubuntu Image Fetcher

"I am because we are." – Ubuntu Philosophy

This project is inspired by the wisdom of Ubuntu, which emphasizes community, sharing, and respect.
It’s a Python script that mindfully fetches images from the internet and organizes them into a dedicated folder for later appreciation.

# Features

🔗 Fetches images from one or multiple URLs.

📂 Saves them neatly into a Fetched_Images folder.

🛡️ Handles errors gracefully (timeouts, invalid links, non-images).

⚖️ Skips duplicate images to avoid unnecessary clutter.

🖼️ Verifies Content-Type to ensure only valid images are saved.

# Requirements

Python 3.x

requests library

Install dependencies:

pip install requests

# How to Run

Clone this repository:

git clone https://github.com/ChristineNanu/Ubuntu_Requests.git
cd Ubuntu_Requests


Run the script:

python3 ubuntu_image_fetcher.py


Enter one or more image URLs (comma-separated). Example:

https://example.com/cat.jpg, https://example.com/dog.png


Check your Fetched_Images/ folder for the downloaded images.

🧠 Example Run
🌍 Welcome to the Ubuntu Image Fetcher
A mindful tool for collecting and sharing images

Enter image URLs (separate with commas): https://picsum.photos/200, https://picsum.photos/300

✓ Successfully fetched: 200
✓ Saved to Fetched_Images/200
✓ Successfully fetched: 300
✓ Saved to Fetched_Images/300

🤝 Connection strengthened. Community enriched.

🌟 Ubuntu Principles in Action

Community: Connects with the web to access shared resources.

Respect: Handles errors gently, without crashing.

Sharing: Collects and organizes resources for reuse.

Practicality: Provides a real, useful tool for image collection.