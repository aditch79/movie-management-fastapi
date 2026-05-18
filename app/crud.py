from sqlalchemy.orm import Session
from app import models, schemas


# ---------------- GENRE CRUD ---------------- #

def create_genre(db: Session, genre: schemas.GenreCreate):
    db_genre = models.Genre(**genre.dict())

    db.add(db_genre)
    db.commit()
    db.refresh(db_genre)

    return db_genre


def get_genres(db: Session, skip: int = 0, limit: int = 5):
    return db.query(models.Genre).offset(skip).limit(limit).all()


def get_genre_by_id(db: Session, genre_id: int):
    return db.query(models.Genre).filter(
        models.Genre.id == genre_id
    ).first()


def update_genre(db: Session, genre_id: int, genre):
    db_genre = get_genre_by_id(db, genre_id)

    if db_genre:
        db_genre.name = genre.name
        db_genre.description = genre.description

        db.commit()
        db.refresh(db_genre)

    return db_genre


def delete_genre(db: Session, genre_id: int):
    genre = get_genre_by_id(db, genre_id)

    if genre:
        db.delete(genre)
        db.commit()

    return genre


# ---------------- MOVIE CRUD ---------------- #

def create_movie(db: Session, movie):
    db_movie = models.Movie(**movie.dict())

    db.add(db_movie)
    db.commit()
    db.refresh(db_movie)

    return db_movie


def get_movies(db: Session, skip=0, limit=5):
    return db.query(models.Movie).offset(skip).limit(limit).all()


def get_movie_by_id(db: Session, movie_id: int):
    return db.query(models.Movie).filter(
        models.Movie.id == movie_id
    ).first()


def update_movie(db: Session, movie_id: int, movie):
    db_movie = get_movie_by_id(db, movie_id)

    if db_movie:
        db_movie.title = movie.title
        db_movie.description = movie.description
        db_movie.price = movie.price
        db_movie.genre_id = movie.genre_id

        db.commit()
        db.refresh(db_movie)

    return db_movie


def delete_movie(db: Session, movie_id: int):
    movie = get_movie_by_id(db, movie_id)

    if movie:
        db.delete(movie)
        db.commit()

    return movie