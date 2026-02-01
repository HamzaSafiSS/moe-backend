from fastapi import FastAPI
from app.database.session import engine
from app.database.base import Base
import app.models  # noqa

app = FastAPI()

Base.metadata.create_all(bind=engine)

@app.get("/")
def root():
    return {"status": "MOE Backend Running"}
