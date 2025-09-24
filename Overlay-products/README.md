# Product Image Overlay Script

A Python script that overlays product images onto background templates and saves them as optimized WebP files.

## What it does

This script:
1. Reads product URLs from a CSV file
2. Downloads product images from those URLs
3. Overlays them onto a background template (Yellow Gold background)
4. Saves the final images as WebP files with optimized quality

## Requirements

- Python 3.x
- pandas
- Pillow (PIL)
- requests

## Installation

```bash
pip install pandas pillow requests
```

## Usage

1. Update the CSV file path in `final.py` (line 9)
2. Update the background image path (line 10)
3. Run the script:

```bash
python final.py
```

## Output

- Creates a `yellowgold_outputs` directory
- Saves WebP files with naming format: `{SKU}-{suffix}.webp`
- Displays file size information for each processed image

## File Structure

- Input: CSV file with product URLs
- Background: Yellow Gold background template (1024x1024)
- Output: WebP images in `yellowgold_outputs/` directory

## Features

- Automatic image resizing to 1024x1024
- URL cleaning (removes transformation parameters)
- SKU extraction from filenames
- Error handling for failed downloads
- WebP optimization with quality=100
