

from datetime import datetime
from decimal import Decimal

from pydantic import BaseModel


class OrderItemResponse(BaseModel):
    id: int
    product_id: int | None
    product_name: str
    quantity: int
    unit_price: Decimal


class OrderResponse(BaseModel):
    id: int
    user_id: int
    total_amount: Decimal
    status: str
    payment_method: str | None
    payment_status: str
    wallet_amount: Decimal
    gateway_amount: Decimal
    created_at: datetime
    items: list[OrderItemResponse]

