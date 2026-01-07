# Image Analysis API

FastAPI backend for mobile app image upload and analysis.

## Setup

1. **Install Python 3.8+**

2. **Create virtual environment:**
   ```bash
   python -m venv venv
   source venv/bin/activate  # Windows: venv\Scripts\activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

## Run the Server

```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

Server runs at: http://localhost:8000

API docs at: http://localhost:8000/docs

## Test the API

### Using the docs (easiest):
1. Go to http://localhost:8000/docs
2. Try the `/api/upload` endpoint - upload an image
3. Copy the `image_id` from response
4. Try the `/api/analyze` endpoint - paste the `image_id`

### Using cURL:

**Upload:**
```bash
curl -X POST "http://localhost:8000/api/upload" \
  -F "file=@image.jpg"
```

**Analyze:**
```bash
curl -X POST "http://localhost:8000/api/analyze" \
  -H "Content-Type: application/json" \
  -d '{"image_id":"YOUR_IMAGE_ID"}'
```

## Project Structure

```
app/
├── main.py
├── routes/
│   ├── upload.py
│   └── analyze.py
├── services/
│   ├── image_service.py
│   └── analysis_service.py
└── utils/
    └── validators.py
requirements.txt
README.md
```

## API Endpoints

**POST /api/upload**
- Upload image (JPEG/PNG, max 5MB)
- Returns: `image_id`, `filename`, `size`

**POST /api/analyze**
- Body: `{"image_id": "uuid"}`
- Returns: `skin_type`, `issues`, `confidence`

## Troubleshooting

**Port already in use:**
```bash
uvicorn app.main:app --reload --port 8001
```

**Module not found:**
```bash
pip install -r requirements.txt
```