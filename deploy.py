# Simple deployment REST API using FastAPI
from fastapi import FastAPI
app = FastAPI()

@app.get('/')
def read_root():
    return {'message': 'VisionaryForge model API'}