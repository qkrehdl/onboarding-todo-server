from collections.abc import Iterator

from sqlalchemy import create_engine, inspect
from sqlalchemy.orm import DeclarativeBase, Session, sessionmaker

from app.config import settings


engine = create_engine(settings.database_url, echo=True)
SessionLocal = sessionmaker(engine)


class Base(DeclarativeBase):
    pass


def init_db() -> None:
    from app.models import todo

    with engine.begin() as connection:
        Base.metadata.create_all(connection)
        columns = inspect(connection).get_columns("todo")
        if not any(column["name"] == "due_date" for column in columns):
            connection.exec_driver_sql("ALTER TABLE todo ADD COLUMN due_date DATE")


def get_session() -> Iterator[Session]:
    with SessionLocal() as session:
        yield session
