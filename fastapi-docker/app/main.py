from fastapi import FastAPI

app = FastAPI(
    title="Dockerized FastAPI",
    description="Learning Docker with FastAPI",
    version="1.0.0"
)

@app.get("/")
def root():
    return {
        "message": "Hello from Dockerized FastAPI"
    }
    
@app.get("/user/{user_id}")
def get_user(user_id:int):
    return {
        "user_id":user_id,
        "name":"Akshat",
        "status":"active"
    }