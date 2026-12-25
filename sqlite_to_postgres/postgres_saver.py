import logging
from collections.abc import Iterable

from psycopg import connection as _connection
from psycopg import sql

from entities import Record
from tables import TABLES_BY_NAME

logger = logging.getLogger(__name__)


class PostgresSaver:
    def __init__(self, connection: _connection):
        self.connection = connection

    def save_table(self, table_name: str, records: Iterable[Record]) -> int:
        table = TABLES_BY_NAME[table_name]
        temp_table = f'tmp_{table.name}'
        copied = 0
        try:
            with self.connection.cursor() as cursor:
                cursor.execute(
                    sql.SQL(
                        'CREATE TEMP TABLE {temp} '
                        '(LIKE content.{table} INCLUDING DEFAULTS) '
                        'ON COMMIT DROP'
                    ).format(
                        temp=sql.Identifier(temp_table),
                        table=sql.Identifier(table.name),
                    )
                )
                copy_sql = sql.SQL(
                    'COPY {temp} ({columns}) FROM STDIN'
                ).format(
                    temp=sql.Identifier(temp_table),
                    columns=sql.SQL(', ').join(
                        sql.Identifier(column) for column in table.columns
                    ),
                )
                with cursor.copy(copy_sql) as copy:
                    for record in records:
                        copy.write_row(record.as_row())
                        copied += 1
                cursor.execute(
                    sql.SQL(
                        'INSERT INTO content.{table} ({columns}) '
                        'SELECT {columns} FROM {temp} '
                        'ON CONFLICT DO NOTHING'
                    ).format(
                        table=sql.Identifier(table.name),
                        columns=sql.SQL(', ').join(
                            sql.Identifier(column) for column in table.columns
                        ),
                        temp=sql.Identifier(temp_table),
                    )
                )
        except Exception:
            logger.exception(
                'Failed to write table %s to PostgreSQL',
                table_name,
            )
            raise
        logger.info('Prepared %s rows for %s', copied, table.name)
        return copied
