# End-to-End Demand Forecasting ML System

This project demonstrates a production-style ML pipeline:
- Data ingestion & feature engineering
- Model training & evaluation
- REST API inference
- Containerized deployment
- Basic monitoring

## Run locally
```bash
python src/data_ingestion.py
python src/train.py
uvicorn api.main:app --reload
```

## Docker
```bash
docker build -t demand-forecast .
docker run -p 8000:8000 demand-forecast
```

## API Example
POST /predict
```json
{
  "store": 1,
  "item": 1,
  "day": 10,
  "month": 6,
  "year": 2024
}
```