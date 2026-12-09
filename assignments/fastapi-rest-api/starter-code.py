from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()


class Item(BaseModel):
    # TODO: Add name, description, and price fields.
    pass


items = {}


@app.get("/")
def read_root():
    # TODO: Return a welcome message.
    pass

