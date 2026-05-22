from fastapi import FastAPI
from src.helpers.config import Settings
from src.routes.calc_new import router
    
app = FastAPI()

app.include_router(router)