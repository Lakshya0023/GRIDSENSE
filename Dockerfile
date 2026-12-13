# GridSense FastAPI backend — deployable to Render, Railway, Fly.io or Hugging Face Spaces.
FROM python:3.11-slim

ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1 PIP_NO_CACHE_DIR=1
WORKDIR /app

# No PyTorch: the API runs the GNN in NumPy, which keeps it under 512 MB of RAM.
COPY requirements-api.txt .
RUN pip install -r requirements-api.txt

COPY backend ./backend
COPY src_india_assets.py schema.json ./

# glibc gives each thread its own malloc arena; with FastAPI's request thread
# pool that inflates RSS on Linux. Two arenas keep memory compact.
ENV MALLOC_ARENA_MAX=2

# Hosts inject $PORT (Render: 10000, HF Spaces: 7860); default to 8000.
EXPOSE 8000
CMD ["sh", "-c", "uvicorn backend.main:app --host 0.0.0.0 --port ${PORT:-8000}"]
