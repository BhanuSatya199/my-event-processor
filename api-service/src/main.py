from fastapi import FastAPI
from src.routes.orders import router as orders_router

app = FastAPI()

app.include_router(orders_router, prefix="/api")

@app.get("/health")
def health():
    return {"status": "ok"}
