import asyncio
from typing import Optional
from datetime import datetime
from ..models import VendorAResponse


VENDOR_A_DATA = {
    "ABC123": {"sku": "ABC123", "inventory": None, "status": "IN_STOCK", "price": "129.99", "ts": "2025-12-01T10:00:00Z"},
    "XYZ000": {"sku": "XYZ000", "inventory": 0, "status": "OUT_OF_STOCK", "price": "0", "ts": "2025-11-28T09:00:00Z"},
    "BOTH1": {"sku": "BOTH1", "inventory": 2, "status": "IN_STOCK", "price": "120.00", "ts": "2025-12-01T09:50:00Z"},
}


async def fetch_vendor_a(sku: str, delay: float = 0.05) -> Optional[VendorAResponse]:
    """
    Simulates Vendor A API call.
    """
    await asyncio.sleep(delay)  
    entry = VENDOR_A_DATA.get(sku)
    if not entry:
        return None
    return VendorAResponse(**entry)
