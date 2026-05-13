from fastapi import FastAPI
from typing import Optional
from pydantic import BaseModel
import uvicorn

app=FastAPI()

@app.get('/')
def index():
    return {'data': {'name': 'FastAPI'}}

@app.get('/about')
def about():
    return {'data': {'name': 'FastAPI', 'version': '0.1.0'}}

@app.get('/items/{item_id}')
def read_item(item_id):
    return {'data': {'item_id': item_id}}

@app.get('/blog')
def index(limit=10, published: bool=True, sort: Optional[str]=None):
    if published:
        return {'data': f'{limit} published blogs from the database'}
    else:
        return {'data': f'{limit} blogs from the database'}


class Blog(BaseModel):
    title: str
    body: str
    published: Optional[bool]


@app.post('/blog')
def create_blog(request: Blog):
    return {'data': f'Blog is created with title as {request.title}'}
