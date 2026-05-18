from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import SessionLocal
from app import crud, schemas

router = APIRouter(prefix="/api/products", tags=["Movies"])


def get_db():
    db = SessionLocal()

    try:
        yield db
    finally:
        db.close()


@router.post("/")
def create_movie(
    movie: schemas.MovieCreate,
    db: Session = Depends(get_db)
):
    return crud.create_movie(db, movie)


@router.get("/")
def get_movies(
    page: int = 1,
    db: Session = Depends(get_db)
):
    limit = 5
    skip = (page - 1) * limit

    return crud.get_movies(db, skip, limit)


@router.get("/{movie_id}", response_model=schemas.MovieResponse)
def get_movie(
    movie_id: int,
    db: Session = Depends(get_db)
):
    movie = crud.get_movie_by_id(db, movie_id)

    if not movie:
        raise HTTPException(status_code=404, detail="Movie not found")

    return movie


@router.put("/{movie_id}")
def update_movie(
    movie_id: int,
    movie: schemas.MovieCreate,
    db: Session = Depends(get_db)
):
    return crud.update_movie(db, movie_id, movie)


@router.delete("/{movie_id}")
def delete_movie(
    movie_id: int,
    db: Session = Depends(get_db)
):
    return crud.delete_movie(db, movie_id)