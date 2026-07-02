from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel, Field

app = FastAPI()

products_db = [
    {"id": 101, "name": "Bàn phím cơ", "stock": 5, "price": 1200000.0},
    {"id": 102, "name": "Chuột Gaming", "stock": 2, "price": 600000.0}
]

orders_db = []

class OrderCreate(BaseModel):
    product_id: int
    quantity: int = Field(..., gt=0, description="Số lượng mua phải lớn hơn 0")

@app.post("/orders", status_code=status.HTTP_201_CREATED)
def create_order(order_data: OrderCreate):
    if order_data.quantity <= 0:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Số lượng mua phải lớn hơn 0"
        )
        
    product = next((p for p in products_db if p["id"] == order_data.product_id), None)
    
    if not product:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Sản phẩm không tồn tại"
        )
        
    if order_data.quantity > product["stock"]:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Sản phẩm không đủ số lượng trong kho"
        )
        
    product["stock"] -= order_data.quantity
    
    new_order_id = len(orders_db) + 1
    total_price = order_data.quantity * product["price"]
    
    new_order = {
        "id": new_order_id,
        "product_id": order_data.product_id,
        "quantity": order_data.quantity,
        "total_price": total_price,
        "status": "SUCCESS"
    }
    
    orders_db.append(new_order)
    return new_order