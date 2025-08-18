from fastapi import FastAPI

api = FastAPI()

@api.get("/")
def index():
    return {"message": "Hello World!"}

@api.get("/calculation")
def calculation():
    pass
    return ""

@api.get("/getdata")
async def get_data_from_from_db():
    pass
    return ""