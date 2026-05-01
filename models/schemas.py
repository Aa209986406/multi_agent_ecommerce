from pydantic import BaseModel

class OrderRequest(BaseModel):
    order_id: str
    product_name: str
    category: str
    destination_country: str
    customer_message: str
