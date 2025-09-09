# Ubuntu Image Fetcher

A Python script inspired by Ubuntu principles that fetches images from the web and organizes them locally.

## Features

- Prompts user for an image URL
- Creates a "Fetched_Images" directory if it doesn't exist
- Downloads the image using the requests library
- Handles HTTP errors and network exceptions gracefully
- Extracts filename from URL or generates one if not available
- Saves images in binary mode

## Ubuntu Principles Implemented

- **Community**: Connects to the wider web community
- **Respect**: Handles errors gracefully without crashing
- **Sharing**: Organizes fetched images for later sharing
- **Practicality**: Serves a real need as a tool for downloading images

## Requirements

- Python 3.x
- requests library (`pip install requests`)

## Usage

Run the script:

```bash
python image_fetcher.py
```

Enter the URL of the image when prompted. The image will be saved to the "Fetched_Images" directory.

## Error Handling

- Checks for HTTP errors (e.g., 404, 500)
- Handles network exceptions (e.g., connection timeouts)
- Generates appropriate filenames if none provided in URL
- Determines file extension based on content-type header

## Example

```
Enter the URL of the image to fetch: https://example.com/image.jpg
Image saved to Fetched_Images/image.jpg
