from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def read_root():
    return {"message": "Hello World"}

@app.get("/hello")
def hello():
    return "Hello World"
@app.post("/hello")
def hello():
    return "Hello World"