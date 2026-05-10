from fastapi import FastAPI
from .app.routes import router

app = FastAPI(title="Energy Management System API")
app.include_router(router)
