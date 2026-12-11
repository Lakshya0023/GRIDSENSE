# GridSense FastAPI backend — deployable to Render, Railway, Fly.io or Hugging Face Spaces.
FROM python:3.11-slim

ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1 PIP_NO_CACHE_DIR=1
WORKDIR /app

# CPU-only PyTorch first: the default wheel pulls in ~2 GB of CUDA libraries.
RUN pip install --index-url https://download.pytorch.org/whl/cpu "torch>=2.4.0"
COPY requirements.txt .
RUN pip install -r requirements.txt

COPY backend ./backend
COPY src_india_assets.py schema.json ./

# Hosts inject $PORT (Render: 10000, HF Spaces: 7860); default to 8000.
EXPOSE 8000
CMD ["sh", "-c", "uvicorn backend.main:app --host 0.0.0.0 --port ${PORT:-8000}"]
