import uvicorn
from fastapi import FastAPI, HTTPException, Path
from .config import settings
from .services.product_service import get_product_response, validate_sku
from .models import ProductResponse
from .vendors import vendor_a, vendor_b


app = FastAPI(title="Product Normalization Service")


@app.get("/health")
async def health():
    return {"status": "ok"}


@app.get("/mock/vendor-a/{sku}")
async def mock_vendor_a(sku: str):
    v = await vendor_a.fetch_vendor_a(sku)
    if not v:
        raise HTTPException(status_code=404, detail="Not found")
    return v.dict()


@app.get("/mock/vendor-b/{sku}")
async def mock_vendor_b(sku: str):
    v = await vendor_b.fetch_vendor_b(sku)
    if not v:
        raise HTTPException(status_code=404, detail="Not found")
    return v.dict()


@app.get("/products/{sku}", response_model=ProductResponse)
async def get_product(sku: str = Path(..., min_length=3, max_length=20)):
    if not validate_sku(sku):
        raise HTTPException(status_code=400, detail="Invalid SKU format")

    try:
        return await get_product_response(sku)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


if __name__ == "__main__":
    uvicorn.run("app.main:app", host=settings.HOST, port=settings.PORT, reload=True)
