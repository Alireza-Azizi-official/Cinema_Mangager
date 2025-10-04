from .database_creation import get_session
from .models import Actor, CinemaHall, Director, Movie, Ticket
from sqlalchemy import func, select


async def create_movie(movie_name: str, movie_year: int, movie_genre: str):
    async with get_session() as session:
        try:
            new_movie = Movie(
                title=movie_name,
                release_year=movie_year,
                genre=movie_genre,
                duration_minutes=120,
            )
            session.add(new_movie)
            await session.commit()
            await session.refresh(new_movie)
            return new_movie
        except Exception as e:
            await session.rollback()
            raise Exception(status_code=500, detail=str(e))


async def update_movie(
    movie_id: int, movie_name: str, movie_year: int, movie_genre: str
):
    async with get_session() as session:
        movie = await session.get(Movie, movie_id)
        if not movie:
            raise Exception(status_code=404, detail="Movie not found")

        movie.title = movie_name
        movie.release_year = movie_year
        movie.genre = movie_genre

        await session.commit()
        await session.refresh(movie)
        return movie


async def delete_movie(movie_id: int, movie_name: str):
    async with get_session() as session:
        result = await session.execute(
            select(Movie).where(Movie.id == movie_id, Movie.title == movie_name)
        )
        movie = result.scalar_one_or_none()
        if not movie:
            raise Exception(status_code=404, detail="Movie not found")

        await session.delete(movie)
        await session.commit()
        return {"deleted": movie_id}


async def list_movies():
    async with get_session() as session:
        result = await session.execute(select(Movie))
        return result.scalars().all()


async def search_movie(movie_name: str):
    async with get_session() as session:
        result = await session.execute(select(Movie).where(Movie.title == movie_name))
        return result.scalars().all()


async def most_sold_ticket():
    async with get_session() as session:
        result = await session.execute(
            select(Movie.title, func.count(Ticket.id).label("tickets_sold"))
            .join(Ticket, Ticket.movie_id == Movie.id)
            .group_by(Movie.id)
            .order_by(func.count(Ticket.id).desc())
        )
        return result.first()


async def create_Director(d_name: str):
    async with get_session() as session:
        try:
            new_director = Director(name=d_name)
            session.add(new_director)
            await session.commit()
            await session.refresh(new_director)
            return new_director
        except Exception as e:
            await session.rollback()
            return e


async def update_director(d_name: str, d_id: int):
    async with get_session() as session:
        try:
            updated_director = await session.get(Director, d_id)
            if updated_director:
                updated_director.name = d_name
                await session.commit()
                await session.refresh(updated_director)
                return updated_director
        except Exception as e:
            await session.rollback()
            return e


async def delete_director(d_name: str, d_id: int):
    async with get_session() as session:
        try:
            result = await session.execute(
                select(Director).where(Director.name == d_name, Director.id == d_id)
            )
            director = result.scalar_one_or_none()
            print("director deleted successfuly")
            if director:
                await session.delete(director)
                await session.commit()
                return {"deleted": d_id}

        except Exception as e:
            await session.rollback()
            return e


async def list_director():
    async with get_session() as session:
        directors = await session.execute(select(Director))
        return directors.scalars().all()


async def create_cinemahall(c_name: str):
    async with get_session() as session:
        try:
            new_cinemahall = CinemaHall(name=c_name)
            await session.add(new_cinemahall)
            await session.commit()
            await session.refresh(new_cinemahall)
            return new_cinemahall
        except Exception as e:
            await session.rollback()
            return e


async def delete_cinemahall(c_name: str, c_id: int):
    async with get_session() as session:
        try:
            result = await session.execute(
                select(CinemaHall).where(
                    CinemaHall.name == c_name, CinemaHall.id == c_id
                )
            )
            selected_cinemahall = result.scalar_one_or_none()
            if selected_cinemahall:
                await session.delete(selected_cinemahall)
                await session.commit()
                return {"deleted": c_id}

        except Exception as e:
            await session.rollback()
            return e


async def update_cinemahall(c_name: str, c_id: int):
    async with get_session() as session:
        try:
            updated_cinemahall = await session.get(CinemaHall, c_id)
            if updated_cinemahall:
                updated_cinemahall.name = c_name

                await session.commit()
                await session.refresh(updated_cinemahall)
                return updated_cinemahall
            return None
        except Exception as e:
            await session.rollback()
            return e


async def list_cinemahall():
    async with get_session() as session:
        result = await session.execute(select(CinemaHall))
        return result.scalars().all()


async def create_actor(a_name: str, a_age: int):
    async with get_session() as session:
        try:
            new_actor = Actor(name=a_name, age=a_age)
            await session.add(new_actor)
            await session.commit()
            await session.refresh(new_actor)
            return new_actor
        except Exception as e:
            await session.rollback()
            return e


async def delete_actor(a_name: str, a_id: int):
    async with get_session() as session:
        try:
            result = await session.execute(
                select(Actor).where(Actor.name == a_name, Actor.id == a_id)
            )
            deleted_actor = result.scalar_one_or_none()
            if deleted_actor:
                await session.delete(deleted_actor)
                await session.commit()
                return {"deleted": a_id}

        except Exception as e:
            return e


async def update_actor(a_name: str, a_age: int, a_id: int):
    async with get_session() as session:
        try:
            updated_actor = await session.get(Actor, a_id)
            if updated_actor:
                updated_actor.name = a_name
                updated_actor.age = a_age
                await session.commit()
                await session.refresh(updated_actor)
                return updated_actor

            return None
        except Exception as e:
            await session.rollback()
            return e


async def list_actor():
    async with get_session() as session:
        result = await session.execute(select(Actor))
        return result.scalars().all()


async def movies_actors():
    async with get_session() as session:
        result = await session.execute(
            select(Actor, Movie).join(Movie.actors).order_by(Actor.id, Movie.id)
        )
        rows = result.all()
        return [
            f"actor name: {actor.name} and movie: {movie.title}"
            for actor, movie in rows
        ]
