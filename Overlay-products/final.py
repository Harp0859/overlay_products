import pandas as pd
from PIL import Image
import requests
from io import BytesIO
import os
import re

# CSV file with one column: "link"
csv_path = "/Users/eloelo/Downloads/hari/test_script/Pendant Urls - yellowgoldfinal.csv"  # your CSV file
base_path = "/Users/eloelo/Downloads/hari/test_script/Bgs/Yellow Gold-Background.png"
output_dir = "yellowgold_outputs"
os.makedirs(output_dir, exist_ok=True)

def clean_url(url: str) -> str:
    # Remove both webp and jpg transformation parameters
    url = url.replace("f_webp,c_scale,w_1024,b_rgb:f0f0f0/", "")
    url = url.replace("f_jpg,c_scale,w_1024,b_rgb:f0f0f0/", "")
    return url

def get_sku_and_suffix(url: str) -> tuple:
    url = clean_url(url)
    filename = os.path.basename(url)
    sku = filename.split("_")[0]
    match = re.search(r'-PICS-(\d+)-', filename)
    suffix = match.group(1)[-3:] if match else "000"
    return sku, suffix

def load_image(url: str) -> Image.Image:
    resp = requests.get(url)
    resp.raise_for_status()
    return Image.open(BytesIO(resp.content)).convert("RGBA")

# Load base image
base_img = Image.open(base_path).convert("RGBA").resize((1024, 1024), Image.LANCZOS)

# Read CSV (no header, just URLs)
df = pd.read_csv(csv_path, header=None, names=['link'])

for idx, row in df.iterrows():
    link = row['link']
    try:
        sku, suffix = get_sku_and_suffix(link)
        product_img = load_image(clean_url(link))

        # Resize if needed
        if product_img.size[0] > 1024 or product_img.size[1] > 1024:
            product_img = product_img.resize((1024, 1024), Image.LANCZOS)

        # Overlay
        final_img = base_img.copy()
        final_img.alpha_composite(product_img, (0, 0))

        # Save WebP
        webp_path = os.path.join(output_dir, f"{sku}-{suffix}.webp")
        final_img.save(webp_path, "WEBP", quality=100, lossless=False)

        file_size_kb = os.path.getsize(webp_path) / 1024
        print(f"✅ Saved WebP: {webp_path} | Size: {file_size_kb:.2f} KB")
    except Exception as e:
        print(f"❌ Failed for {link}: {e}")
