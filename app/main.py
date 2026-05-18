from fastapi import FastAPI

from app.database import engine, Base
from app.routers import genre, movie

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Movie Management System"
)

app.include_router(genre.router)
app.include_router(movie.router)


@app.get("/")
def home():
    return {
        "message": "Movie Management API Running"
    }