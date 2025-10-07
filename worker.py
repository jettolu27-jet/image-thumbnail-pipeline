import os, json
from PIL import Image
from datetime import datetime

UPLOAD_DIR = "uploads"
THUMB_DIR = "thumbnails"
META_FILE = "metadata.json"

def make_thumbnail(file_path):
    os.makedirs(THUMB_DIR, exist_ok=True)
    filename = os.path.basename(file_path)
    thumb_path = os.path.join(THUMB_DIR, f"thumb_{filename}")
    with Image.open(file_path) as img:
        img.thumbnail((200, 200))
        img.save(thumb_path)
    return thumb_path

def update_metadata(file_path, thumb_path):
    meta = {}
    if os.path.exists(META_FILE):
        with open(META_FILE, "r") as f:
            meta = json.load(f)
    meta[file_path] = {
        "thumbnail": thumb_path,
        "timestamp": datetime.utcnow().isoformat()
    }
    with open(META_FILE, "w") as f:
        json.dump(meta, f, indent=2)

def process_uploads():
    os.makedirs(UPLOAD_DIR, exist_ok=True)
    for fname in os.listdir(UPLOAD_DIR):
        if fname.lower().endswith((".png", ".jpg", ".jpeg")):
            src = os.path.join(UPLOAD_DIR, fname)
            thumb = make_thumbnail(src)
            update_metadata(src, thumb)
            print(f"Processed {fname} → {thumb}")

if __name__ == "__main__":
    process_uploads()
