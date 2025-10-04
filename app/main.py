from fastapi import FastAPI
from .routers import router as api

app = FastAPI()

app.include_router(api)
