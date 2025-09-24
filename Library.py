import os
import requests
from urllib.parse import urlparse
import uuid

def fetch_image():
    # Prompt the user for a URL
    url = input("Enter the image URL: ").strip()

    try:
        # Try fetching the image
        response = requests.get(url, timeout=10)
        response.raise_for_status()  # Raises HTTPError if not 200 OK
    except requests.exceptions.RequestException as e:
        print(f"❌ Failed to fetch the image. Error: {e}")
        return

    # Create directory if it doesn't exist
    folder_name = "Fetched_Images"
    os.makedirs(folder_name, exist_ok=True)

    # Extract filename from URL or generate one
    parsed_url = urlparse(url)
    filename = os.path.basename(parsed_url.path)

    if not filename:  # If no filename in URL
        filename = f"image_{uuid.uuid4().hex}.jpg"

    # Full save path
    save_path = os.path.join(folder_name, filename)

    try:
        # Save image in binary mode
        with open(save_path, "wb") as f:
            f.write(response.content)
        print(f"✅ Image saved successfully at: {save_path}")
    except Exception as e:
        print(f"❌ Failed to save the image. Error: {e}")

# Run the script
if __name__ == "__main__":
    fetch_image()
