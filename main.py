from fastapi import FastAPI
from routers.animlaRouter import router as animalRouter 
from fastapi.middleware.cors import CORSMiddleware
import sys

print("version..............",sys.executable)
app = FastAPI(title="Animal Cart")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],   # frontend allowed
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(animalRouter)  

@app.get("/")
def root():
    return {"message": "Animal Cart API is running"}
