# SFIII MAME agent image. Capcom ROM is NOT baked in — mount at runtime.
FROM python:3.12-slim-bookworm

RUN apt-get update && apt-get install -y --no-install-recommends \
    libgl1 \
    libglib2.0-0 \
    libx11-6 \
    libxext6 \
    libxi6 \
    libxinerama1 \
    libxrandr2 \
    libxcursor1 \
    libxrender1 \
    libxxf86vm1 \
    libasound2 \
    libfontconfig1 \
    libfreetype6 \
    xvfb \
    x11-xserver-utils \
    ffmpeg \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app
COPY pyproject.toml README.md ./
COPY src ./src
COPY scripts ./scripts
COPY configs ./configs

RUN pip install --no-cache-dir -U pip \
    && pip install --no-cache-dir ".[mame]" \
    && chmod +x scripts/check_rom.sh scripts/with_xvfb_record.sh

ENV SFIII_ROMS=/roms
ENV PYTHONUNBUFFERED=1
ENV PYTHONPATH=/app/src
ENV OLLAMA_HOST=http://ollama:11434

ENTRYPOINT ["scripts/check_rom.sh"]
CMD ["python", "scripts/sfiii_eval_trials.py", "--help"]
