from PIL import Image
import requests
from io import BytesIO
import os

# Hardcoded test data
product_links = [
    "https://kinclimg9.bluestone.com/f_webp,c_scale,w_1024,b_rgb:f0f0f0/giproduct/BISK0368P05_YAA14DIG6XXXXXXXX_ABCD00-PICS-00003-1024-21017.png",
    "https://kinclimg7.bluestone.com/f_webp,c_scale,w_1024,b_rgb:f0f0f0/giproduct/BISB1006P144_YAA18DIG6XXXXXXXX_ABCD00-PICS-00001-1024-100850.png"
]

# Local base image path (your background)
base_path = "/Users/eloelo/Downloads/hari/test_script/Background.png"

output_dir = "test_outputs"
os.makedirs(output_dir, exist_ok=True)

def clean_url(url: str) -> str:
    """Remove unwanted transformations from product link."""
    return url.replace("f_webp,c_scale,w_1024,b_rgb:f0f0f0/", "")

def get_sku_from_url(url: str) -> str:
    """Extract SKU from product link filename."""
    url = clean_url(url)
    filename = os.path.basename(url)
    sku = filename.split("_")[0]
    return sku

def load_image(url: str) -> Image.Image:
    """Download image from URL and return as RGBA."""
    resp = requests.get(url)
    return Image.open(BytesIO(resp.content)).convert("RGBA")

# Load base image
base_img = Image.open(base_path).convert("RGBA").resize((1024, 1024), Image.LANCZOS)

for link in product_links:
    clean_link = clean_url(link)
    sku = get_sku_from_url(clean_link)

    # Load product image
    product_img = load_image(clean_link)
    original_size = product_img.size
    print(f"📏 Original image size for {sku}: {original_size[0]}x{original_size[1]}")

    # Resize if product is larger than 1024
    if product_img.size[0] > 1024 or product_img.size[1] > 1024:
        product_img = product_img.resize((1024, 1024), Image.LANCZOS)
        print(f"🔧 Resized {sku} from {original_size[0]}x{original_size[1]} to 1024x1024")
    else:
        print(f"✅ {sku} size {original_size[0]}x{original_size[1]} is already ≤ 1024, no resize needed")

    # Overlay product on base
    final_img = base_img.copy()
    final_img.alpha_composite(product_img, (0, 0))

    # Save output
    output_path = os.path.join(output_dir, f"{sku}.png")
    final_img.save(output_path, "PNG")
    print(f"✅ Saved: {output_path}")
