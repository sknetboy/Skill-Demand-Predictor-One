from pydantic import BaseModel


class PaginatedResponse(BaseModel):
    """Common pagination metadata."""

    limit: int
    offset: int
    total: int
