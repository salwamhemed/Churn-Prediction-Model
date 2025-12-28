FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .

RUN pip install --upgrade pip \
&& pip install -r requirements.txt \
&& apt-get clean && rm -rf /var/lib/apt/lists/*

COPY . . 
COPY src/serving/model/ad374205742f406bbda227c1a658499d/artifacts/model /app/model
COPY src/serving/model/ad374205742f406bbda227c1a658499d/artifacts/feature_columns.txt /app/model/feature_columns.txt
COPY src/serving/model/ad374205742f406bbda227c1a658499d/artifacts/preprocessing.pkl /app/model/preprocessing.pkl

ENV PYTHONUNBUFFERED=1 \ 
    PYTHONPATH=/app/src

EXPOSE 8000

CMD ["python", "-m", "uvicorn", "app.app:app", "--host", "0.0.0.0", "--port", "8000"]
