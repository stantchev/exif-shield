import os
import piexif
from PIL import Image
from datetime import datetime

# Supported image extensions
SUPPORTED_EXTS = ('.jpg', '.jpeg', '.png', '.tiff', '.tif', '.webp')
# Counter starts from 1
counter = 1

def make_iphone_exif():
    """Construct EXIF data simulating iPhone 15 Pro"""
    now = datetime.now().strftime("%Y:%m:%d %H:%M:%S")
    exif_dict = {
        "0th": {
            piexif.ImageIFD.Make: "Apple",
            piexif.ImageIFD.Model: "iPhone 15 Pro",
            piexif.ImageIFD.Software: "17.0",
            piexif.ImageIFD.DateTime: now,
        },
        "Exif": {
            piexif.ExifIFD.DateTimeOriginal: now,
            piexif.ExifIFD.DateTimeDigitized: now,
            piexif.ExifIFD.LensMake: "Apple",
            piexif.ExifIFD.LensModel: "iPhone 15 Pro back triple camera 6.765mm f/1.78",
            piexif.ExifIFD.FNumber: (178, 100),          # f/1.78
            piexif.ExifIFD.FocalLength: (6765, 1000),    # 6.765mm
            piexif.ExifIFD.ExposureTime: (1, 120),       # 1/120s
            piexif.ExifIFD.ISOSpeedRatings: 64,
            piexif.ExifIFD.ColorSpace: 1,
        },
        "GPS": {},  # Do not write GPS, avoid location privacy
        "1st": {},
        "thumbnail": None,
    }
    return piexif.dump(exif_dict)

def process_images():
    global counter
    script_dir = os.path.dirname(os.path.abspath(__file__))
    
    for filename in sorted(os.listdir(script_dir)):
        if not filename.lower().endswith(SUPPORTED_EXTS):
            continue

        old_path = os.path.join(script_dir, filename)
        new_name = f"IMG_{counter:03d}.jpg"
        new_path = os.path.join(script_dir, new_name)

        # Skip the newly generated files from the previous run (to prevent repeated processing)
        if filename == new_name:
            counter += 1
            continue

        try:
            # 1. Open the original image and create a new blank image to completely strip metadata
            with Image.open(old_path) as img:
                # Force convert to RGB (to avoid errors when saving RGBA/P mode as JPEG)
                if img.mode in ("RGBA", "P", "LA"):
                    img = img.convert("RGB")
                clean_img = Image.new(img.mode, img.size)
                clean_img.putdata(list(img.getdata()))

                # 2. Write iPhone 15 Pro EXIF and save
                exif_bytes = make_iphone_exif()
                clean_img.save(new_path, "jpeg", exif=exif_bytes, quality=95)

            # 3. Delete original file (if the new filename is different from the original)
            if os.path.abspath(old_path) != os.path.abspath(new_path):
                os.remove(old_path)

            print(f"✓ {filename} -> {new_name}")
            counter += 1

        except Exception as e:
            print(f"✗ Skipping {filename}: {e}")

if __name__ == "__main__":
    process_images()
    print("Done.")