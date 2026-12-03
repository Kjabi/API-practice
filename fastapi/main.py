from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Optional

app = FastAPI()
items = []


class Item(BaseModel):
    text: Optional[str] = None
    is_done: bool = True

    

# ✅ POST route
@app.post("/items")
def create_item(item: Item):
    items.append(item)
    return {"message": "Item added successfully", "all_items": items}

# ✅ GET route
@app.get("/items/{item_id}")
def get_item(item_id: int):
    try:
        return items[item_id]
    except IndexError:
        raise HTTPException(status_code=404, detail=f"Item {item_id} not found")
    

