CREATE SCHEMA IF NOT EXISTS content;

CREATE TABLE IF NOT EXISTS content.film_work (
    id uuid PRIMARY KEY,
    created TIMESTAMP WITH TIME ZONE NOT NULL,
    modified TIMESTAMP WITH TIME ZONE NOT NULL,
    title TEXT NOT NULL,
    description TEXT NOT NULL DEFAULT '',
    creation_date DATE,
    rating DOUBLE PRECISION,
    type TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS content.genre (
    id uuid PRIMARY KEY,
    created TIMESTAMP WITH TIME ZONE NOT NULL,
    modified TIMESTAMP WITH TIME ZONE NOT NULL,
    name TEXT NOT NULL,
    description TEXT NOT NULL DEFAULT ''
);

CREATE TABLE IF NOT EXISTS content.person (
    id uuid PRIMARY KEY,
    created TIMESTAMP WITH TIME ZONE NOT NULL,
    modified TIMESTAMP WITH TIME ZONE NOT NULL,
    full_name TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS content.person_film_work (
    id uuid PRIMARY KEY,
    role TEXT NOT NULL,
    created TIMESTAMP WITH TIME ZONE NOT NULL,
    film_work_id uuid NOT NULL REFERENCES content.film_work (id) ON DELETE CASCADE DEFERRABLE INITIALLY DEFERRED,
    person_id uuid NOT NULL REFERENCES content.person (id) ON DELETE CASCADE DEFERRABLE INITIALLY DEFERRED,
    CONSTRAINT person_film_work_film_work_person_role_uniq UNIQUE (film_work_id, person_id, role)
);

CREATE TABLE IF NOT EXISTS content.genre_film_work (
    id uuid PRIMARY KEY,
    created TIMESTAMP WITH TIME ZONE NOT NULL,
    film_work_id uuid NOT NULL REFERENCES content.film_work (id) ON DELETE CASCADE DEFERRABLE INITIALLY DEFERRED,
    genre_id uuid NOT NULL REFERENCES content.genre (id) ON DELETE CASCADE DEFERRABLE INITIALLY DEFERRED,
    CONSTRAINT genre_film_work_film_work_id_genre_id_uniq UNIQUE (film_work_id, genre_id)
);

CREATE INDEX IF NOT EXISTS film_work_creation_date_idx
    ON content.film_work (creation_date);

CREATE INDEX IF NOT EXISTS genre_film_work_genre_id_idx
    ON content.genre_film_work (genre_id);

CREATE INDEX IF NOT EXISTS person_film_work_person_id_idx
    ON content.person_film_work (person_id);
