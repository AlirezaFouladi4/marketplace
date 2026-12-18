
from fastapi import APIRouter, Depends, status

from marketplace.api.dependencies import get_current_user

from marketplace.schemas.wallet import (
    WalletDeposit,
    WalletResponse,
    WalletTransactionResponse
)

from marketplace.services.wallet import (
    get_wallet_service,
    deposit_wallet_service,
    get_wallet_transactions_service
)


router = APIRouter(prefix="/wallet", tags=["Wallet"])


@router.get("", response_model=WalletResponse)
def get_wallet_endpoint(
    user_id: int = Depends(get_current_user)
):
    return get_wallet_service(user_id)


@router.post(
    "/deposit",
    response_model=WalletResponse,
    status_code=status.HTTP_201_CREATED
)
def deposit_wallet_endpoint(
    data: WalletDeposit,
    user_id: int = Depends(get_current_user)
):
    balance = deposit_wallet_service(user_id, data.amount)

    return {"balance": balance}


@router.get(
    "/transactions",
    response_model=list[WalletTransactionResponse]
)
def get_wallet_transactions_endpoint(
    user_id: int = Depends(get_current_user)
):
    return get_wallet_transactions_service(user_id)
