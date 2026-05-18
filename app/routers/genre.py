from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import SessionLocal
from app import crud, schemas

router = APIRouter(prefix="/api/categories", tags=["Genres"])


def get_db():
    db = SessionLocal()

    try:
        yield db
    finally:
        db.close()


@router.post("/")
def create_genre(
    genre: schemas.GenreCreate,
    db: Session = Depends(get_db)
):
    return crud.create_genre(db, genre)


@router.get("/")
def get_genres(
    page: int = 1,
    db: Session = Depends(get_db)
):
    limit = 5
    skip = (page - 1) * limit

    return crud.get_genres(db, skip, limit)


@router.get("/{genre_id}")
def get_genre(
    genre_id: int,
    db: Session = Depends(get_db)
):
    genre = crud.get_genre_by_id(db, genre_id)

    if not genre:
        raise HTTPException(status_code=404, detail="Genre not found")

    return genre


@router.put("/{genre_id}")
def update_genre(
    genre_id: int,
    genre: schemas.GenreCreate,
    db: Session = Depends(get_db)
):
    return crud.update_genre(db, genre_id, genre)


@router.delete("/{genre_id}")
def delete_genre(
    genre_id: int,
    db: Session = Depends(get_db)
):
    return crud.delete_genre(db, genre_id)