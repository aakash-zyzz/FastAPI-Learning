from typing import Optional

from fastapi import Body, FastAPI
from pydantic import BaseModel

app = FastAPI()

class Post(BaseModel):
    title: str
    content: str
    published: bool = True
    rating: Optional[int] = None


@app.get("/")
def root():
    return {"message" : "Hello World!!"}

@app.get("/posts")
def get_post():
    return {"data": "This is your posts"}

@app.post("/createposts")
def create_post(new_post : Post):
    print(new_post)
    return{"data" : "new post"}

#title str, content str