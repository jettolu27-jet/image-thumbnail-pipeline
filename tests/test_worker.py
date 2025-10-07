import os, json
from worker import make_thumbnail, update_metadata

def test_thumbnail_creation(tmp_path):
    from PIL import Image
    img_path = tmp_path / "sample.jpg"
    Image.new("RGB", (300, 300), color="blue").save(img_path)
    thumb = make_thumbnail(str(img_path))
    assert os.path.exists(thumb)

def test_metadata_update(tmp_path):
    img = tmp_path / "sample.jpg"
    thumb = tmp_path / "thumb_sample.jpg"
    img.write_text("fake")
    thumb.write_text("fake")
    meta_file = tmp_path / "metadata.json"
    os.chdir(tmp_path)
    update_metadata(str(img), str(thumb))
    data = json.load(open("metadata.json"))
    assert str(img) in data
