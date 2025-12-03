import asyncio
import re
from datetime import datetime
from typing import List
from ..models import (
    VendorAResponse,
    VendorBResponse,
    NormalizedOffer,
    ProductResponse,
)
from ..vendors import vendor_a, vendor_b
from ..services.cache import cache
from ..config import settings
import logging

logger = logging.getLogger(__name__)

SKU_REGEX = re.compile(r"^[a-zA-Z0-9]{3,20}$")


def validate_sku(sku: str) -> bool:
    return bool(SKU_REGEX.match(sku))


def normalize_vendor_a(v: VendorAResponse) -> NormalizedOffer | None:
    try:
        price = float(v.price) if v.price is not None else None
    except (TypeError, ValueError):
        return None

    if price is None or price <= 0:
        return None

    if v.inventory is None and v.status == "IN_STOCK":
        stock = 5
    else:
        stock = int(v.inventory or 0)

    try:
        ts = datetime.fromisoformat(v.ts.replace("Z", "+00:00")) if v.ts else datetime.utcnow()
    except Exception:
        ts = datetime.utcnow()

    return NormalizedOffer(
        vendor_name="VendorA",
        sku=v.sku,
        stock=stock,
        price=price,
        timestamp=ts,
    )


def normalize_vendor_b(v: VendorBResponse) -> NormalizedOffer | None:
    try:
        price = float(v.cost) if v.cost is not None else None
    except (ValueError, TypeError):
        return None

    if price is None or price <= 0:
        return None

    stock = 1 if v.available else 0

    try:
        ts = datetime.utcfromtimestamp(int(v.last_updated)) if v.last_updated else datetime.utcnow()
    except Exception:
        ts = datetime.utcnow()

    return NormalizedOffer(
        vendor_name="VendorB",
        sku=v.productCode,
        stock=stock,
        price=price,
        timestamp=ts,
    )


async def fetch_and_normalize_all(sku: str) -> List[NormalizedOffer]:
    coros = [
        vendor_a.fetch_vendor_a(sku),
        vendor_b.fetch_vendor_b(sku),
    ]

    results = await asyncio.gather(*coros, return_exceptions=True)
    offers = []

    # Vendor A
    r0 = results[0]
    if isinstance(r0, Exception):
        logger.warning("Vendor A failed: %s", r0)
    elif r0:
        norm = normalize_vendor_a(r0)
        if norm:
            offers.append(norm)

    # Vendor B
    r1 = results[1]
    if isinstance(r1, Exception):
        logger.warning("Vendor B failed: %s", r1)
    elif r1:
        norm = normalize_vendor_b(r1)
        if norm:
            offers.append(norm)

    return offers


async def get_product_response(sku: str) -> ProductResponse:
    if not validate_sku(sku):
        raise ValueError("Invalid SKU")

    cached = cache.get(sku)
    if cached:
        return cached

    offers = await fetch_and_normalize_all(sku)
    considered = offers.copy()

    in_stock = [o for o in offers if o.stock > 0]

    if not in_stock:
        resp = ProductResponse(
            sku=sku,
            status="OUT_OF_STOCK",
            best_vendor=None,
            considered_vendors=considered,
        )
        cache.set(sku, resp, settings.CACHE_TTL_SECONDS)
        return resp

    best = min(in_stock, key=lambda o: o.price)

    resp = ProductResponse(
        sku=sku,
        status="AVAILABLE",
        best_vendor=best,
        considered_vendors=considered,
    )

    cache.set(sku, resp, settings.CACHE_TTL_SECONDS)
    return resp
