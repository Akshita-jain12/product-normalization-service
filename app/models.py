from typing import Optional, List, Literal
from pydantic import BaseModel
from datetime import datetime


class VendorAResponse(BaseModel):
    sku: str
    inventory: Optional[int]
    status: str
    price: Optional[str]
    ts: Optional[str]


class VendorBResponse(BaseModel):
    productCode: str
    available: bool
    cost: Optional[float]
    last_updated: Optional[int]


class NormalizedOffer(BaseModel):
    vendor_name: str
    sku: str
    stock: int
    price: float
    timestamp: datetime


class ProductResponse(BaseModel):
    sku: str
    status: Literal["AVAILABLE", "OUT_OF_STOCK"]
    best_vendor: Optional[NormalizedOffer]
    considered_vendors: List[NormalizedOffer]
