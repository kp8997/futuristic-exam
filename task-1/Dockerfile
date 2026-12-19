FROM python:3.12-slim

ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1 \
    PYTHONPATH=/app/src

# Fixed uid so the host directory mounted at /out can be chown'ed to match.
RUN useradd --create-home --uid 1000 optibot
WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY src ./src
COPY main.py ask.py ./
# The job writes articles/ next to the code, so the app folder must be writable.
RUN chown -R optibot:optibot /app

USER optibot
CMD ["python", "main.py"]
