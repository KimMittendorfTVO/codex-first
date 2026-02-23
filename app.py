from fastapi import FastAPI
from pydantic import BaseModel, Field

app = FastAPI()


class ItemCreate(BaseModel):
    name: str = Field(..., min_length=1)


class Item(BaseModel):
    id: int
    name: str


items: list[Item] = []
next_id = 1


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/items")
def list_items() -> list[Item]:
    return items


@app.post("/items")
def create_item(payload: ItemCreate) -> Item:
    global next_id
    item = Item(id=next_id, name=payload.name)
    items.append(item)
    next_id += 1
    return item
