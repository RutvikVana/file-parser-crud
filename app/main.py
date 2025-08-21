from fastapi import FastAPI
from . import db, models
from .routes import router


app = FastAPI()

# create tables
models.Base.metadata.create_all(bind=db.engine)

app.include_router(router)


