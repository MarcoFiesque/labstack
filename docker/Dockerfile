FROM python:3.9-slim AS builder

WORKDIR /app

COPY backend/requirements.txt .

RUN pip install --user --no-cache-dir -r requirements.txt

FROM python:3.9-slim

WORKDIR /app

COPY --from=builder /root/.local .root.local
COPY backend/app ./app

ENV PATH=/root/.local/bin:$PATH
EXPOSE 8000

CMD ["fastapi", "run", "app.main:app", "--port", "8000"]

