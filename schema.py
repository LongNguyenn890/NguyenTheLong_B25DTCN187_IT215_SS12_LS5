from pydantic import BaseModel


class DiscountResponse(BaseModel):
    id: int
    code: str
    description: str
    discount_percent: float
