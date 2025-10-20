FROM python:3.13-slim AS build

WORKDIR /app 

COPY requirements.txt .

RUN python -m pip install --upgrade pip wheel && \
    pip wheel --no-cache-dir --wheel-dir /wheels -r requirements.txt 

FROM python:3.13-slim

WORKDIR /app

COPY --from=build /wheels /wheels

COPY requirements.txt .

RUN apt update && \
    apt install -y --no-install-recommends curl && \
    rm -rf /var/lib/apt/lists/*

RUN pip install --no-cache-dir --no-index --find-links /wheels -r requirements.txt

COPY app.py .

EXPOSE 5001

CMD ["python", "app.py"]
    