from contextlib import asynccontextmanager

from fastapi import FastAPI
from slowapi.errors import RateLimitExceeded
from slowapi import _rate_limit_exceeded_handler

from marketplace.connections.database import open_pool, close_pool
from marketplace.utils.rate_limit import limiter
from marketplace.api.endpoints.v1.users import router as users_router
from marketplace.api.endpoints.v1.users import auth_router
from marketplace.api.endpoints.v1.vendors import router as vendors_router
from marketplace.api.endpoints.v1.products import router as products_router
from marketplace.api.endpoints.v1.orders import router as orders_router
from marketplace.api.endpoints.v1.cart import router as cart_router
from marketplace.api.endpoints.v1.wallet import router as wallet_router


@asynccontextmanager
async def lifespan(app: FastAPI):
    open_pool()
    yield
    close_pool()


app = FastAPI(
    title="Marketplace API",
    description="Backend API for an online marketplace",
    version="1.0.0",
    lifespan=lifespan
)

app.state.limiter = limiter
app.add_exception_handler(
    RateLimitExceeded,
    _rate_limit_exceeded_handler
)

app.include_router(users_router, prefix="/v1")
app.include_router(auth_router, prefix="/v1")
app.include_router(vendors_router, prefix="/v1")
app.include_router(products_router, prefix="/v1")
app.include_router(orders_router, prefix="/v1")
app.include_router(cart_router, prefix="/v1")
app.include_router(wallet_router, prefix="/v1")


@app.get("/")
def home():
    return {"message": "Marketplace API is running"}


@app.get("/health")
def health():
    return {"status": "ok"}
