FROM python:3.12-slim

ENV PYTHONUNBUFFERED=1 PIP_NO_CACHE_DIR=1

# Heavy, rarely-changing layer first, so it stays cached
RUN pip install torch==2.15.0 --index-url https://download.pytorch.org/whl/cu134

WORKDIR /workspace
CMD ["python"]