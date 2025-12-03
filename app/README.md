# Product Normalization Service

This project implements a sample service that fetches product availability and pricing from two different vendors, normalizes the data, and selects the best vendor.

### Features
- `/products/{sku}` endpoint
- Two vendor mock integrations
- Normalization rules
- Concurrency using asyncio
- In-memory caching (TTL = 60 seconds)
- Error-tolerant vendor calls
- SKU validation

### Run the Project

```bash
python -m venv venv
source venv/bin/activate   # Windows: venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8000
