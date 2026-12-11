
from fastapi import FastAPI

from marketplace.api.endpoints.v1.users import router as users_router
from marketplace.api.endpoints.v1.users import auth_router
from marketplace.api.endpoints.v1.vendors import router as vendors_router
from marketplace.api.endpoints.v1.products import router as products_router
app = FastAPI(
    title="Marketplace API",
    description="Backend API for an online marketplace",
    version="1.0.0"
)

app.include_router(users_router, prefix="/v1")
app.include_router(auth_router, prefix="/v1")
app.include_router(vendors_router, prefix="/v1")
app.include_router(products_router, prefix="/v1")
@app.get("/")
def home():
    return {"message": "Marketplace API is running"}


@app.get("/health")
def health():
    return {"status": "ok"}
