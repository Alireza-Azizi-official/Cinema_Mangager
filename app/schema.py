from typing import List, Optional

from pydantic import BaseModel


class ActorBase(BaseModel):
    name: str
    age: int


class ActorCreate(ActorBase):
    pass


class ActorRead(ActorBase):
    id: int
    movies: Optional[List["MovieRead"]] = []

    class Config:
        orm_mode = True


class DirectorBase(BaseModel):
    name: str


class DirectorCreate(DirectorBase):
    pass


class DirectorRead(DirectorBase):
    id: int
    movies: Optional[List["MovieRead"]] = []

    class Config:
        orm_mode = True


class MovieBase(BaseModel):
    title: str
    release_year: int
    genre: str
    duration_minutes: int
    test3333: int
    director_id: Optional[int] = None
    description: Optional[str] = None


class MovieCreate(MovieBase):
    actor_ids: Optional[List[int]] = []


class MovieRead(MovieBase):
    id: int
    director: Optional[DirectorRead] = None
    actors: Optional[List[ActorRead]] = []
    tickets: Optional[List["TicketRead"]] = []

    class Config:
        orm_mode = True


class CinemaHallBase(BaseModel):
    name: str
    capacity: Optional[int] = None


class CinemaHallCreate(CinemaHallBase):
    pass


class CinemaHallRead(CinemaHallBase):
    id: int
    tickets: Optional[List["TicketRead"]] = []

    class Config:
        orm_mode = True


class TicketBase(BaseModel):
    ticket_number: int
    price: int
    movie_id: Optional[int] = None
    cinema_hall_id: Optional[int] = None


class TicketCreate(TicketBase):
    pass


class TicketRead(TicketBase):
    id: int
    movie: Optional[MovieRead] = None
    cinemahall: Optional[CinemaHallRead] = None

    class Config:
        orm_mode = True


MovieRead.model_rebuild()
ActorRead.model_rebuild()
DirectorRead.model_rebuild()
TicketRead.model_rebuild()
CinemaHallRead.model_rebuild()
