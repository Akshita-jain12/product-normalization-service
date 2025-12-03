import asyncio
from typing import Optional
from datetime import datetime
from ..models import VendorBResponse
import random

VENDOR_B_DATA = {
    "ABC123": {"productCode": "ABC123", "available": True, "cost": 131.5, "last_updated": 1730000000},
    "BOTH1": {"productCode": "BOTH1", "available": True, "cost": 119.0, "last_updated": 1730001000},
    "OUT9": {"productCode": "OUT9", "available": False, "cost": 200.0, "last_updated": 1720000000},
}


async def fetch_vendor_b(sku: str, delay: float = 0.08, fail_rate: float = 0.0) -> Optional[VendorBResponse]:
    """
    Simulates Vendor B API call with an optional failure rate.
    """
    await asyncio.sleep(delay)

    if fail_rate > 0 and random.random() < fail_rate:
        raise RuntimeError("Vendor B transient failure")

    entry = VENDOR_B_DATA.get(sku)
    if not entry:
        return None

    return VendorBResponse(**entry)
