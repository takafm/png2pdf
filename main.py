from PIL import Image
from pathlib import Path

# Set image folder name
input_dir = Path("images")  # e.g. ./images

# Get sorted png images
png_files = sorted(input_dir.glob("*.PNG"))

def load_png_as_rgb(path):
    img = Image.open(path)
    if img.mode == "RGBA":
        # Convert transparent png to white bg
        bg = Image.new("RGB", img.size, (255, 255, 255))
        bg.paste(img, mask=img.split()[3])
        return bg
    else:
        return img.convert("RGB")

# load images
images = [load_png_as_rgb(p) for p in png_files]

# Save as PDF
if images:
    images[0].save("output.pdf", save_all=True, append_images=images[1:])
