from sqlalchemy import create_engine, select
from sqlalchemy.orm import Session

from database import get_database_url
from models import Room

engine = create_engine(
    get_database_url(),
    connect_args={"connect_timeout": 5},
)

try:
    with Session(engine) as session:
        statement = select(Room).order_by(Room.id)
        rooms = session.scalars(statement).all()

        for room in rooms:
            print(room.id, room.name, room.description)
finally:
    engine.dispose()