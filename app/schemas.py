from pydantic import BaseModel
from typing import Optional


class GenreBase(BaseModel):
    name: str
    description: Optional[str] = None


class GenreCreate(GenreBase):
    pass


class GenreResponse(GenreBase):
    id: int

    class Config:
        orm_mode = True


class MovieBase(BaseModel):
    title: str
    description: str
    price: int
    genre_id: int


class MovieCreate(MovieBase):
    pass


class GenreInsideMovie(BaseModel):
    id: int
    name: str

    class Config:
        orm_mode = True


class MovieResponse(BaseModel):
    id: int
    title: str
    description: str
    price: int
    genre: GenreInsideMovie

    class Config:
        orm_mode = True