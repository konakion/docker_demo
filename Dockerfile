# 1) FROM: Basis-Image (Boilerplate)
#    -> enthält OS + Python bereits, wir starten nicht bei 0
FROM python:3.11-slim

# 2) WORKDIR: Arbeitsverzeichnis im Container (wie "cd /app")
WORKDIR /app

# 3) COPY: erst Metadaten kopieren (besseres Caching)
COPY pyproject.toml ./

COPY src/ ./src/

# 4) RUN: Dependencies installieren
#    - pip install . installiert das Projekt basierend auf pyproject.toml
RUN pip install --no-cache-dir .

# 5) COPY: jetzt erst den Code + Modellartefakt kopieren
COPY models/ ./models/

# 6) ENV: Python findet das Paket im src-Layout
ENV PYTHONPATH=/app/src

# 7) EXPOSE: Dokumentation – Container hört auf Port 5000
EXPOSE 5000

# 8) CMD: Startkommando, wenn Container startet
CMD ["python", "-m", "iris_api.app"]