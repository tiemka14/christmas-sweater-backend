# Christmas Sweater Backend – TryOnDiffusion‑ready

This is a FastAPI backend for a virtual Christmas sweater try‑on
experience. It is structured to support a real TryOnDiffusion‑style
virtual try‑on model, but ships with a lightweight placeholder that
simply overlays the sweater image onto the person image.

## Features

- FastAPI backend with CORS support for your Vite frontend
- `/health/` endpoint for health checks
- `/sweater/tryon` endpoint for virtual try‑on
- Ready to plug in a TryOnDiffusion pipeline
- Dockerfile for deployment (e.g. RunPod)

## Install & Run (local)

```bash
python -m venv .venv
source .venv/bin/activate  # on Windows: .venv\Scripts\activate
pip install -r requirements.txt

uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

Open http://127.0.0.1:8000/docs for the Swagger UI.

## API Overview

### `GET /health/`

Simple health check, returns:

```json
{ "status": "ok" }
```

### `POST /sweater/tryon`

Multipart form‑data:

- `person` (file, required): photo of the person
- `sweater` (file, optional): sweater / garment image
- `sweater_id` (string, optional): ID of a sweater in `app/assets/sweaters`

You must supply either `sweater` or `sweater_id`.

Returns: `image/png` of the result.

## Environment Variables

- `CORS_ALLOW_ORIGINS` – comma‑separated list of allowed origins  
  Example: `CORS_ALLOW_ORIGINS=http://localhost:5173,https://your-frontend.app`
- `TRYON_MODEL_ID` – ID / name of your TryOnDiffusion model  
- `TRYON_MODEL_DIR` – directory for downloaded model weights

## Plugging in a real TryOnDiffusion model

The placeholder overlay logic lives in:

- `app/services/model_loader.py` – implements `get_tryon_pipeline()`
- `app/services/tryon_service.py` – calls the pipeline

Steps:

1. Choose a TryOnDiffusion implementation / HF repo.
2. Install any extra dependencies it needs.
3. Implement `get_tryon_pipeline()` so it loads and returns the model.
4. Replace the placeholder block in `generate_tryon_image()` with the
   correct call to your pipeline, and convert the output to a PIL
   image, then to PNG bytes via `pil_to_png_bytes()`.

The API contract to the frontend does not have to change.

## Docker

Build:

```bash
docker build -t christmas-sweater-backend .
```

Run:

```bash
docker run -p 8000:8000 christmas-sweater-backend
```

## Frontend integration

Example JS fetch from a Vite React frontend:

```ts
const formData = new FormData();
formData.append("person", personFile);
formData.append("sweater", sweaterFile); // or use sweater_id instead

const res = await fetch("http://localhost:8000/sweater/tryon", {
  method: "POST",
  body: formData,
});

const blob = await res.blob();
const url = URL.createObjectURL(blob);
// use url as <img src={url} />
```

## Notes

- The project is intentionally minimal so you can iterate quickly.
- Once you are happy with the pipeline, you can add authentication,
  request limits, logging to files, etc.
