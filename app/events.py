from sqlalchemy import event
from sqlalchemy.orm import Session

from models import Actor, CinemaHall, Director, Movie, Ticket


@event.listens_for(Session, "after_flush")
def log_changes(session, flush_context):
    for obj in session.new:
        if isinstance(obj, Movie):
            print(f"[INSERT] Movie created: ID={obj.id}, title={obj.title}")
        elif isinstance(obj, Director):
            print(f"[INSERT] Director created: ID={obj.id}, name={obj.name}")
        elif isinstance(obj, CinemaHall):
            print(f"[INSERT] CinemaHall created: ID={obj.id}, name={obj.name}")
        elif isinstance(obj, Actor):
            print(f"[INSERT] Actor created: ID={obj.id}, name={obj.name}")
        elif isinstance(obj, Ticket):
            print(f"[INSERT] Ticket created: ID={obj.id}, movie_id={obj.movie_id}")

    for obj in session.dirty:
        if session.is_modified(obj):
            if isinstance(obj, Movie):
                print(f"[UPDATE] Movie updated: ID={obj.id}, title={obj.title}")
            elif isinstance(obj, Director):
                print(f"[UPDATE] Director updated: ID={obj.id}, name={obj.name}")
            elif isinstance(obj, CinemaHall):
                print(f"[UPDATE] CinemaHall updated: ID={obj.id}, name={obj.name}")
            elif isinstance(obj, Actor):
                print(f"[UPDATE] Actor updated: ID={obj.id}, name={obj.name}")
            elif isinstance(obj, Ticket):
                print(f"[UPDATE] Ticket updated: ID={obj.id}, movie_id={obj.movie_id}")

    for obj in session.deleted:
        if isinstance(obj, Movie):
            print(f"[DELETE] Movie deleted: ID={obj.id}, title={obj.title}")
        elif isinstance(obj, Director):
            print(f"[DELETE] Director deleted: ID={obj.id}, name={obj.name}")
        elif isinstance(obj, CinemaHall):
            print(f"[DELETE] CinemaHall deleted: ID={obj.id}, name={obj.name}")
        elif isinstance(obj, Actor):
            print(f"[DELETE] Actor deleted: ID={obj.id}, name={obj.name}")
        elif isinstance(obj, Ticket):
            print(f"[DELETE] Ticket deleted: ID={obj.id}, movie_id={obj.movie_id}")
