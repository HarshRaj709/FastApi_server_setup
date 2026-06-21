from fastapi import FastAPI
from src.utils.db import Base, engine

Base.metadata.create_all(engine)   #project start hote hi sabse phle ye start hoga

app = FastAPI(
    debug=True
)