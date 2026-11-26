"""Global API response models using Pydantic v2 generics."""

from pydantic import BaseModel, Field


class ApiResponse[T](BaseModel):
    """Standardized API response envelope."""

    success: bool = True
    data: T | None = None
    message: str | None = None
    status_code: int = 200


class PaginatedResponse[T](BaseModel):
    """Standardized paginated API response."""

    items: list[T] = Field(default_factory=list)
    total: int = 0
    page: int = 1
    page_size: int = 20
