from fastapi import FastAPI
from vectorial_database_api.api.routes.vector_controller import router as vector_router

app = FastAPI()
app.include_router(vector_router)
