from fastapi import FastAPI
import redis

app = FastAPI()

@app.get("/")
def read_root():
    return {"status": "API running"}

@app.post("/task")
def create_task():
    return {"message": "Task submitted"}

@app.get("/stats")
def stats():
    return {"status": "ok"}
