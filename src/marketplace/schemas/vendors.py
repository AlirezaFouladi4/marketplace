

from pydantic import BaseModel, Field


class VendorCreate(BaseModel):
    name: str = Field(min_length=2, max_length=150)
    description: str | None = None
    address: str | None = None
    city: str | None = Field(default=None, min_length=1, max_length=100)


class VendorUpdate(BaseModel):
    name: str | None = Field(default=None, min_length=2, max_length=150)
    description: str | None = None
    address: str | None = None
    city: str | None = Field(default=None, min_length=1, max_length=100)


class VendorResponse(BaseModel):
    id: int
    name: str
    description: str | None
    address: str | None
    owner_id: int
    city: str | None

