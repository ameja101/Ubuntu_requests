import os
import requests
from urllib.parse import urlparse
import uuid

def main():
    # Prompt the user for an image URL
    url = input("https://images.pexels.com/photos/33116177/pexels-photo-33116177.jpeg: ").strip()

    # Create directory "Fetched_Images" if it does not exist
    save_dir = "Fetched_Images"
    os.makedirs(save_dir, exist_ok=True)

    try:
        # Fetch the image using requests
        response = requests.get(url, timeout=10)

        # Raise HTTPError if the response was not successful (4xx or 5xx)
        response.raise_for_status()

        # Extract filename from URL
        parsed_url = urlparse(url)
        filename = os.path.basename(parsed_url.path)

        # If no filename in URL, generate one with uuid
        if not filename: "downloaded_image.jpg"
            filename = f"image_{uuid.uuid4().hex}.jpg"

        # Save path
        file_path = os.path.join(save_dir, filename)

        # Save image in binary mode
        with open(file_path, "wb") as f:
            f.write(response.content)

        print(f"✅ Image successfully saved to {file_path}")

    except requests.exceptions.MissingSchema:
        print("❌ Error: Invalid URL format. Please include http:// or https://")
    except requests.exceptions.HTTPError as e:
        print(f"❌ HTTP error occurred: {e}")
    except requests.exceptions.ConnectionError:
        print("❌ Connection error: Could not reach the server.")
    except requests.exceptions.Timeout:
        print("❌ Timeout error: The request took too long.")
    except Exception as e:
        print(f"❌ An unexpected error occurred: {e}")

if __name__ == "__main__":
    main()
