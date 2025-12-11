# Production test - Dec 11, 2025
from fastapi import FastAPI
from pydantic import BaseModel
from typing import List, Optional

app = FastAPI(title="FastAPI Test", version="1.0.0")

class Item(BaseModel):
    id: int
    name: str
    description: Optional[str] = None

items_db: List[Item] = []

@app.get("/")
def root():
    return {"message": "Welcome to FastAPI Test"}

@app.get("/health")
def health():
    return {"healthy": True}

@app.get("/items", response_model=List[Item])
def get_items():
    return items_db

@app.post("/items", response_model=Item)
def create_item(item: Item):
    items_db.append(item)
    return item

@app.get("/items/{item_id}", response_model=Item)
def get_item(item_id: int):
    for item in items_db:
        if item.id == item_id:
            return item
    return {"error": "Item not found"}
# Health check fix test - Thu Dec 11 14:51:39 PST 2025
# ECS health check in task def - Thu Dec 11 15:24:08 PST 2025
