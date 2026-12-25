import logging
import os
import sqlite3
from pathlib import Path

import psycopg
from psycopg import ClientCursor, connection as _connection
from psycopg import sql
from psycopg.rows import dict_row

from postgres_saver import PostgresSaver
from sqlite_loader import SQLiteLoader
from tables import TABLES

logger = logging.getLogger(__name__)


def load_from_sqlite(
    connection: sqlite3.Connection,
    pg_conn: _connection,
) -> None:
    """Основной метод загрузки данных из SQLite в Postgres"""
    sqlite_loader = SQLiteLoader(connection)
    postgres_saver = PostgresSaver(pg_conn)

    for table in TABLES:
        logger.info('Migrating table %s', table.name)
        postgres_saver.save_table(
            table.name,
            sqlite_loader.load_table(table.name),
        )

    _assert_counts(connection, pg_conn)


def _assert_counts(
    sqlite_conn: sqlite3.Connection,
    pg_conn: _connection,
) -> None:
    sqlite_cursor = sqlite_conn.cursor()
    try:
        with pg_conn.cursor() as pg_cursor:
            for table in TABLES:
                sqlite_count = sqlite_cursor.execute(
                    'SELECT COUNT(*) FROM {}'.format(table.name)
                ).fetchone()[0]
                pg_cursor.execute(
                    sql.SQL(
                        'SELECT COUNT(*) AS count FROM content.{table}'
                    ).format(table=sql.Identifier(table.name))
                )
                pg_count = pg_cursor.fetchone()['count']
                if sqlite_count != pg_count:
                    raise RuntimeError(
                        f'Row count mismatch for {table.name}: '
                        f'SQLite={sqlite_count}, PostgreSQL={pg_count}'
                    )
                logger.info('%s rows matched: %s', table.name, sqlite_count)
    finally:
        sqlite_cursor.close()


def _dsn() -> dict:
    password = os.environ.get('DB_PASSWORD')
    if not password:
        raise RuntimeError('DB_PASSWORD is not set')
    return {
        'dbname': os.environ.get('DB_NAME', 'movies_database'),
        'user': os.environ.get('DB_USER', 'app'),
        'password': password,
        'host': os.environ.get('DB_HOST', '127.0.0.1'),
        'port': os.environ.get('DB_PORT', '5432'),
    }


if __name__ == '__main__':
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s %(levelname)s %(name)s: %(message)s',
    )
    sqlite_path = Path(__file__).resolve().parent / 'db.sqlite'
    with sqlite3.connect(sqlite_path) as sqlite_conn, psycopg.connect(
        **_dsn(),
        row_factory=dict_row,
        cursor_factory=ClientCursor,
    ) as pg_conn:
        load_from_sqlite(sqlite_conn, pg_conn)
