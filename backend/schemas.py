from __future__ import annotations

from typing import Any

from pydantic import BaseModel, ConfigDict, Field, field_validator


TEXT_FIELDS = {
    "set_id",
    "name",
    "theme",
    "subtheme",
    "theme_group",
    "category",
    "age_group_label",
    "image_url",
    "difficulty",
    "description",
}


class ProductFields(BaseModel):
    model_config = ConfigDict(extra="forbid")

    name: str | None = Field(default=None, min_length=1, max_length=255)
    year: int | None = Field(default=None, ge=1949, le=2100)
    theme: str | None = Field(default=None, max_length=120)
    subtheme: str | None = Field(default=None, max_length=180)
    theme_group: str | None = Field(default=None, max_length=120)
    category: str | None = Field(default=None, max_length=120)
    pieces: int | None = Field(default=None, ge=0)
    has_valid_pieces: bool | None = None
    minifigs: int | None = Field(default=None, ge=0)
    agerange_min: float | None = Field(default=None, ge=0)
    age_group_label: str | None = Field(default=None, max_length=80)
    us_retail_price: float | None = Field(default=None, ge=0)
    has_valid_price: bool | None = None
    image_url: str | None = Field(default=None, max_length=500)
    difficulty: str | None = Field(default=None, max_length=80)
    stock: int | None = Field(default=None, ge=0)
    available: bool | None = None
    description: str | None = None
    is_active: bool | None = None

    @field_validator("name", "theme", "subtheme", "theme_group", "category", "age_group_label", "image_url", "difficulty", "description", mode="before")
    @classmethod
    def clean_optional_text(cls, value: Any) -> Any:
        if value is None:
            return None
        if isinstance(value, str):
            stripped = value.strip()
            return stripped or None
        return value


class ProductCreate(ProductFields):
    set_id: str = Field(..., min_length=1, max_length=80)
    name: str = Field(..., min_length=1, max_length=255)

    @field_validator("set_id", "name", mode="before")
    @classmethod
    def clean_required_text(cls, value: Any) -> Any:
        if value is None:
            return value
        if isinstance(value, str):
            return value.strip()
        return value


class ProductUpdate(ProductFields):
    set_id: str | None = Field(default=None, min_length=1, max_length=80)

    @field_validator("set_id", mode="before")
    @classmethod
    def clean_optional_set_id(cls, value: Any) -> Any:
        if value is None:
            return None
        if isinstance(value, str):
            stripped = value.strip()
            return stripped or None
        return value


class ProductStatusUpdate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    is_active: bool


class ProductResponse(ProductFields):
    set_id: str
    name: str | None = None
    created_at: str | None = None
    updated_at: str | None = None


class ProductListResponse(BaseModel):
    items: list[ProductResponse]
    total: int
    limit: int
    offset: int


class ProductOptionsResponse(BaseModel):
    themes: list[str]
    categories: list[str]


class ProductMutationResponse(BaseModel):
    product: ProductResponse
    reindex: dict[str, Any] | None = None


class AdminLoginRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")

    email: str = Field(..., min_length=3, max_length=255)
    password: str = Field(..., min_length=1, max_length=255)

    @field_validator("email", mode="before")
    @classmethod
    def clean_email(cls, value: Any) -> Any:
        if isinstance(value, str):
            return value.strip().lower()
        return value


class AdminSessionResponse(BaseModel):
    authenticated: bool
    email: str
