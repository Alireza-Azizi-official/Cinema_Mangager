from fastapi import APIRouter, HTTPException
from .schema import (
    ActorBase,
    ActorCreate,
    ActorRead,
    CinemaHallBase,
    CinemaHallCreate,
    CinemaHallRead,
    DirectorBase,
    DirectorCreate,
    DirectorRead,
    MovieBase,
    MovieCreate,
    MovieRead,
    TicketBase,
    TicketCreate,
    TicketRead,
)

from .crud import (
    create_actor,
    create_cinemahall,
    create_Director,
    create_movie,
    delete_actor,
    delete_cinemahall,
    delete_director,
    delete_movie,
    list_actor,
    list_cinemahall,
    list_director,
    list_movies,
    most_sold_ticket,
    movies_actors,
    search_movie,
    update_actor,
    update_cinemahall,
    update_director,
    update_movie,
)

router = APIRouter()



@router.post("/api/actor/", response_model=ActorRead, tags=["Actors"])
async def create_actor_route(actor: ActorCreate):
    try:
        return await create_actor(actor.name, actor.age)
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.put("/api/actor/{actor_id}", response_model=ActorRead, tags=["Actors"])
async def update_actor_route(actor_id: int, actor: ActorCreate):
    try:
        return await update_actor(actor_id, actor.name, actor.age)
    except Exception as e:
        raise HTTPException(status_code=404, detail=str(e))


@router.delete("/api/actor/{actor_id}", response_model=ActorBase, tags=["Actors"])
async def delete_actor_route(actor_id: int):
    try:
        return await delete_actor(actor_id)
    except Exception as e:
        raise HTTPException(status_code=404, detail=str(e))


@router.get("/api/actor/", response_model=list[ActorRead], tags=["Actors"])
async def list_actor_route():
    try:
        return await list_actor()
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))




@router.post("/api/cinemahall/", response_model=CinemaHallRead, tags=["Cinema Hall"])
async def create_cinemahall_route(cinemahall: CinemaHallCreate):
    try:
        return await create_cinemahall(cinemahall.name)
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.put(
    "/api/cinemahall/{cinemahall_id}",
    response_model=CinemaHallRead,
    tags=["Cinema Hall"],
)
async def update_cinemahall_route(cinemahall_id: int, cinemahall: CinemaHallCreate):
    try:
        return await update_cinemahall(cinemahall.name, cinemahall_id)
    except Exception as e:
        raise HTTPException(status_code=404, detail=str(e))


@router.delete(
    "/api/cinemahall/{cinemahall_id}",
    response_model=CinemaHallBase,
    tags=["Cinema Hall"],
)
async def delete_cinemahall_route(cinemahall_id: int):
    try:
        return await delete_cinemahall(None, cinemahall_id)
    except Exception as e:
        raise HTTPException(status_code=404, detail=str(e))


@router.get("/api/cinemahall/", response_model=list[CinemaHallRead], tags=["Cinema Hall"])
async def list_cinemahall_route():
    try:
        return await list_cinemahall()
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))




@router.post("/api/director/", response_model=DirectorRead, tags=["Director"])
async def create_director_route(director: DirectorCreate):
    try:
        return await create_Director(director.name)
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.put("/api/director/{director_id}", response_model=DirectorRead, tags=["Director"])
async def update_director_route(director_id: int, director: DirectorCreate):
    try:
        return await update_director(director.name, director_id)
    except Exception as e:
        raise HTTPException(status_code=404, detail=str(e))


@router.delete(
    "/api/director/{director_id}", response_model=DirectorBase, tags=["Director"]
)
async def delete_director_route(director_id: int):
    try:
        return await delete_director(None, director_id)
    except Exception as e:
        raise HTTPException(status_code=404, detail=str(e))


@router.get("/api/director/", response_model=list[DirectorRead], tags=["Director"])
async def list_director_route():
    try:
        return await list_director()
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))




@router.post("/api/movies/", response_model=MovieRead, tags=["Movies"])
async def create_movies_route(movie: MovieCreate):
    try:
        return await create_movie(movie.title, movie.release_year, movie.genre)
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.put("/api/movies/{movie_id}", response_model=MovieRead, tags=["Movies"])
async def update_movies_route(movie_id: int, movie: MovieCreate):
    try:
        return await update_movie(
            movie_id, movie.title, movie.release_year, movie.genre
        )
    except Exception as e:
        raise HTTPException(status_code=404, detail=str(e))


@router.delete("/api/movies/{movie_id}", response_model=MovieBase, tags=["Movies"])
async def delete_movies_route(movie_id: int, movie: MovieBase):
    try:
        return await delete_movie(movie_id, movie.title)
    except Exception as e:
        raise HTTPException(status_code=404, detail=str(e))


@router.get("/api/movies/", response_model=list[MovieRead], tags=["Movies"])
async def list_movies_route():
    try:
        return await list_movies()
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.get("/api/search/movie/", response_model=list[MovieRead], tags=["Search Movies"])
async def search_movies(movie_name: str):
    try:
        return await search_movie(movie_name)
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.get("/api/sold/", response_model=dict, tags=["Most Sold Ticket"])
async def most_sold_ticket_route():
    try:
        return await most_sold_ticket()
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.get("/api/movies_actor/", response_model=list[str], tags=["Movies/Actor"])
async def movies_actor_route():
    try:
        return await movies_actors()
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))
