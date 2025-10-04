import datetime

from fastapi_admin.resources import Model
from sqlalchemy import (
    Column,
    ForeignKey,
    Index,
    Integer,
    String,
    Table,
    UniqueConstraint,
)
from sqlalchemy.ext.hybrid import hybrid_method
from sqlalchemy.orm import DeclarativeBase, deferred, relationship


class Base(DeclarativeBase):
    pass


class Movie(Base):
    __tablename__ = "movies"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    title = Column(String, nullable=False)
    release_year = Column(Integer, nullable=False)
    genre = Column(String, nullable=False)
    duration_minutes = Column(Integer, nullable=False)

    director_id = Column(Integer, ForeignKey("directors.id"))
    director = relationship("Director", back_populates="movies")
    actors = relationship("Actor", secondary="movie_actor", back_populates="movies")
    tickets = relationship("Ticket", back_populates="movie")

    description = deferred(Column(String))

    __table_args__ = (Index("index_release_year", "release_year"),)

    @hybrid_method
    def age(self):
        return datetime.datetime.today().year - self.release_year


class MovieResource(Model):
    label = "Movies"
    model = Movie


class Director(Base):
    __tablename__ = "directors"
    id = Column(Integer, primary_key=True, autoincrement=True, index=True)
    name = Column(String, nullable=False)

    movies = relationship("Movie", back_populates="director", cascade="all, delete")


class Actor(Base):
    __tablename__ = "actors"

    id = Column(Integer, primary_key=True, autoincrement=True, index=True)
    name = Column(String, nullable=False)
    age = Column(Integer, nullable=False)

    movies = relationship("Movie", secondary="movie_actor", back_populates="actors")


class CinemaHall(Base):
    __tablename__ = "cinema_halls"

    id = Column(Integer, primary_key=True, autoincrement=True, index=True)
    name = Column(String, nullable=False, unique=True)
    capacity = Column(Integer)

    tickets = relationship("Ticket", back_populates="cinemahall")

    __table_args__ = (UniqueConstraint("name", name="uq_cinema_hall_name"),)


class Ticket(Base):
    __tablename__ = "tickets"

    id = Column(Integer, primary_key=True, autoincrement=True, index=True)
    ticket_number = Column(Integer, nullable=False, unique=True)
    price = Column(Integer, nullable=False)

    movie_id = Column(Integer, ForeignKey("movies.id"))
    cinema_hall_id = Column(Integer, ForeignKey("cinema_halls.id"))

    movie = relationship("Movie", back_populates="tickets")
    cinemahall = relationship("CinemaHall", back_populates="tickets")


movie_actor = Table(
    "movie_actor",
    Base.metadata,
    Column("movie_id", ForeignKey("movies.id"), primary_key=True),
    Column("actor_id", ForeignKey("actors.id"), primary_key=True),
)
