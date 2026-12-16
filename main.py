from fastapi import FastAPI, HTTPException

from services import get_item, order_total

app = FastAPI(title="Sample Shop API")


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/items/{item_id}")
def read_item(item_id: int):
    item = get_item(item_id)
    if item is None:
        raise HTTPException(status_code=404, detail="Item not found")
    return item


@app.get("/items/{item_id}/total")
def read_total(item_id: int, quantity: int = 1):
    item = read_item(item_id)
    try:
        return {"total": order_total(item["price"], quantity)}
    except ValueError as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from None
