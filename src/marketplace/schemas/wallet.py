
from datetime import datetime
from decimal import Decimal

from pydantic import BaseModel, Field


class WalletDeposit(BaseModel):
    amount: Decimal = Field(
        gt=0,
        max_digits=12,
        decimal_places=2
    )


class WalletResponse(BaseModel):
    balance: Decimal


class WalletTransactionResponse(BaseModel):
    id: int
    order_id: int | None
    transaction_type: str
    amount: Decimal
    balance_after: Decimal
    description: str | None
    created_at: datetime
