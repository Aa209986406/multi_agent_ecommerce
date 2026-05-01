from fastapi import FastAPI
from models.schemas import OrderRequest
from orchestrator import handle_order

app = FastAPI()

@app.post("/process_order")
async def process_order(req: OrderRequest):
    result = await handle_order(req)
    return result
