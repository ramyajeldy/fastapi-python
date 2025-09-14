from typing import Union
from fastapi import FastAPI

app = FastAPI(
    title="My First FastAPI Project 🧝‍♀️",
    description="This API lets you manage users and items. 🚀",
    version="1.0.2"
)


@app.get("/") 
def read_root():
    return {"Hello": "World"}

@app.get("/items/", summary="Retrieve items", tags=["Items"])
async def get_items():
    """
    Returns a list of all items in the inventory.

    - **items**: A list of item objects.
    """
    return [{"name": "Wand"}, {"name": "Flying Broom"}]


@app.get("/ramya", tags=["Customer Profile Endpoints"]) 
def read_root():
    return {"Hello": "Ramya here learning AI and ML in Durham College"}

@app.get("/ishanvi") 
def read_root():
    return {"Hello": "ishanvi here learning AI and ML in Durham College"}

@app.get("/items/{item_id}/{studentid}/{studentname}")
def read_item(item_id: int, studentid:int, studentname: str):
    return {"item_id": item_id,"studentid": studentid, "studentname": studentname }

# @app.get("/items/{item_id}")

