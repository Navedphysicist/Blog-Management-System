from fastapi import FastAPI
from db.database import engine
from db import models
from routers import blog


app = FastAPI()

# This line creates all tables defined in models.py
models.Base.metadata.create_all(bind=engine)


# Include blog router
app.include_router(blog.router)


@app.get("/")
def home():
    return {"message": "Database connected successfully!"}
