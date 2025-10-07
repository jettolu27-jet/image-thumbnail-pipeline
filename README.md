# 🖼️ Event-Driven Thumbnail Pipeline (Local Demo)

![CI](https://github.com/jettolu27-jet/image-thumbnail-pipeline/actions/workflows/ci.yml/badge.svg)

This project simulates an **AWS Lambda-style event-driven image pipeline** using pure Python.  
When a new image is placed into the `uploads/` folder, the system automatically:
1. Creates a thumbnail (200x200 px).
2. Stores it in `thumbnails/`.
3. Updates a `metadata.json` file with timestamp and file details.

---

## 🚀 Features
- Local simulation of S3 → Lambda → DynamoDB workflow.
- Idempotent — processes each image once.
- Built-in unit tests (`pytest`).
- CI/CD integration with GitHub Actions.

---

## 🧩 Project Structure
```
image-thumbnail-pipeline/
│
├── worker.py                 # Main image processing logic
├── requirements.txt          # Dependencies (Pillow + pytest)
├── tests/
│   └── test_worker.py        # Unit tests
├── .github/workflows/
│   └── ci.yml                # GitHub Actions CI pipeline
├── uploads/                  # Drop original images here
├── thumbnails/               # Generated thumbnails appear here
└── metadata.json             # Stores processing history
```

---

## 🧪 Run Locally

```bash
pip install -r requirements.txt
pytest -q
python worker.py
```

Place an image (e.g., `photo.jpg`) in the `uploads/` folder.  
Run the script — it will create `thumbnails/thumb_photo.jpg` and update `metadata.json`.

---

## 💡 Portfolio Summary
> *Built a local simulation of an AWS Lambda image processing pipeline.  
> Automatically generates thumbnails and tracks metadata using JSON.  
> Includes CI/CD testing workflow with GitHub Actions.*
