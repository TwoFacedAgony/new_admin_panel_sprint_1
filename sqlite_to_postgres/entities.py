from dataclasses import dataclass, fields
from datetime import date, datetime
from uuid import UUID


def _as_uuid(value):
    if isinstance(value, UUID):
        return value
    return UUID(str(value))


def _as_datetime(value):
    if value is None or isinstance(value, datetime):
        return value
    return datetime.fromisoformat(str(value))


def _as_date(value):
    if value in (None, '') or isinstance(value, date):
        return value
    return date.fromisoformat(str(value))


def _empty_if_none(value):
    return '' if value is None else value


@dataclass
class Record:
    def as_row(self) -> tuple:
        return tuple(getattr(self, field.name) for field in fields(self))


@dataclass
class FilmWork(Record):
    id: UUID
    title: str
    description: str
    creation_date: date | None
    rating: float | None
    type: str
    created: datetime
    modified: datetime

    def __post_init__(self):
        self.id = _as_uuid(self.id)
        self.description = _empty_if_none(self.description)
        self.creation_date = _as_date(self.creation_date)
        self.created = _as_datetime(self.created)
        self.modified = _as_datetime(self.modified)


@dataclass
class Genre(Record):
    id: UUID
    name: str
    description: str
    created: datetime
    modified: datetime

    def __post_init__(self):
        self.id = _as_uuid(self.id)
        self.description = _empty_if_none(self.description)
        self.created = _as_datetime(self.created)
        self.modified = _as_datetime(self.modified)


@dataclass
class Person(Record):
    id: UUID
    full_name: str
    created: datetime
    modified: datetime

    def __post_init__(self):
        self.id = _as_uuid(self.id)
        self.created = _as_datetime(self.created)
        self.modified = _as_datetime(self.modified)


@dataclass
class GenreFilmWork(Record):
    id: UUID
    film_work_id: UUID
    genre_id: UUID
    created: datetime

    def __post_init__(self):
        self.id = _as_uuid(self.id)
        self.film_work_id = _as_uuid(self.film_work_id)
        self.genre_id = _as_uuid(self.genre_id)
        self.created = _as_datetime(self.created)


@dataclass
class PersonFilmWork(Record):
    id: UUID
    film_work_id: UUID
    person_id: UUID
    role: str
    created: datetime

    def __post_init__(self):
        self.id = _as_uuid(self.id)
        self.film_work_id = _as_uuid(self.film_work_id)
        self.person_id = _as_uuid(self.person_id)
        self.created = _as_datetime(self.created)
