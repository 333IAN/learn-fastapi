from fastapi import FastAPI

app=FastAPI()

@app.get('/')
def index():
    return {'data': {'name': 'FastAPI'}}

@app.get('/about')
def about():
    return {'data': {'name': 'FastAPI', 'version': '0.1.0'}}