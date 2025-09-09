import requests
import os
from urllib.parse import urlparse
import time

def main():
    url = input("Enter the URL of the image to fetch: ").strip()
    if not url:
        print("No URL provided.")
        return

    # Create directory
    os.makedirs('Fetched_Images', exist_ok=True)

    try:
        response = requests.get(url)
        response.raise_for_status()  # Raise for bad status

        # Get filename
        parsed = urlparse(url)
        filename = os.path.basename(parsed.path)
        if not filename or '.' not in filename:
            # Generate filename based on content-type
            ext = '.jpg'  # default
            content_type = response.headers.get('content-type', '')
            if 'png' in content_type:
                ext = '.png'
            elif 'gif' in content_type:
                ext = '.gif'
            elif 'webp' in content_type:
                ext = '.webp'
            filename = f"image_{int(time.time())}{ext}"

        # Save
        filepath = os.path.join('Fetched_Images', filename)
        with open(filepath, 'wb') as f:
            f.write(response.content)

        print(f"Image saved to {filepath}")

    except requests.exceptions.RequestException as e:
        print(f"Error fetching image: {e}")
    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    main()
