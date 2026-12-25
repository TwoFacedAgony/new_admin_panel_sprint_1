from dataclasses import dataclass

from entities import (
    FilmWork,
    Genre,
    GenreFilmWork,
    Person,
    PersonFilmWork,
    Record,
)


@dataclass(frozen=True)
class TableSpec:
    name: str
    query: str
    model: type[Record]
    columns: tuple[str, ...]


TABLES = (
    TableSpec(
        name='genre',
        query=(
            'SELECT DISTINCT id, name, description, created_at, updated_at '
            'FROM genre'
        ),
        model=Genre,
        columns=('id', 'name', 'description', 'created', 'modified'),
    ),
    TableSpec(
        name='person',
        query=(
            'SELECT DISTINCT id, full_name, created_at, updated_at '
            'FROM person'
        ),
        model=Person,
        columns=('id', 'full_name', 'created', 'modified'),
    ),
    TableSpec(
        name='film_work',
        query=(
            'SELECT DISTINCT id, title, description, creation_date, rating, '
            'type, created_at, updated_at FROM film_work'
        ),
        model=FilmWork,
        columns=(
            'id',
            'title',
            'description',
            'creation_date',
            'rating',
            'type',
            'created',
            'modified',
        ),
    ),
    TableSpec(
        name='genre_film_work',
        query=(
            'SELECT DISTINCT id, film_work_id, genre_id, created_at '
            'FROM genre_film_work'
        ),
        model=GenreFilmWork,
        columns=('id', 'film_work_id', 'genre_id', 'created'),
    ),
    TableSpec(
        name='person_film_work',
        query=(
            'SELECT DISTINCT id, film_work_id, person_id, role, created_at '
            'FROM person_film_work'
        ),
        model=PersonFilmWork,
        columns=('id', 'film_work_id', 'person_id', 'role', 'created'),
    ),
)

TABLES_BY_NAME = {table.name: table for table in TABLES}
