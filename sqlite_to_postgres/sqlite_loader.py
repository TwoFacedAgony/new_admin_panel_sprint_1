import logging
import sqlite3
from collections.abc import Iterator

from entities import Record
from tables import TABLES_BY_NAME

logger = logging.getLogger(__name__)

BATCH_SIZE = 100


class SQLiteLoader:
    def __init__(
        self,
        connection: sqlite3.Connection,
        batch_size: int = BATCH_SIZE,
    ):
        self.connection = connection
        self.connection.row_factory = sqlite3.Row
        self.batch_size = batch_size

    def load_table(self, table_name: str) -> Iterator[Record]:
        table = TABLES_BY_NAME[table_name]
        cursor = self.connection.cursor()
        try:
            cursor.execute(table.query)
            while True:
                rows = cursor.fetchmany(self.batch_size)
                if not rows:
                    break
                for row in rows:
                    yield self._to_record(table.model, row)
        except sqlite3.Error:
            logger.exception('Failed to read table %s from SQLite', table_name)
            raise
        finally:
            cursor.close()

    def _to_record(self, model: type[Record], row: sqlite3.Row) -> Record:
        payload = dict(row)
        if 'created_at' in payload:
            payload['created'] = payload.pop('created_at')
        if 'updated_at' in payload:
            payload['modified'] = payload.pop('updated_at')
        return model(**payload)
