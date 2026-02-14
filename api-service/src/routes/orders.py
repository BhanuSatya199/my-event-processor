from fastapi import APIRouter
from pydantic import BaseModel
from uuid import UUID

router = APIRouter()

class OrderRequest(BaseModel):
    order_id: UUID
    item: str
    quantity: int
    customer_id: UUID

@router.post("/orders", status_code=202)
async def create_order(order: OrderRequest):
    print(f"Order {order.order_id} received, event published.")
    return {
        "message": "Order event published successfully",
        "order_id": str(order.order_id)
    }
