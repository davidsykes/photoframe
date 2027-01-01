from contextlib import closing
from pathlib import Path
import sqlite3

from viewer.src.database.database_access import DatabaseAccess


class PhotoFrameDatabase(DatabaseAccess):
    def __init__(self, database_path):
        self._database_path = Path(database_path)

    def _connect(self):
        return sqlite3.connect(self._database_path)

    def initialise(self):
        with closing(self._connect()) as connection:
            connection.execute(
                '''
                CREATE TABLE IF NOT EXISTS settings (
                name TEXT PRIMARY KEY,
                value TEXT NOT NULL
                )
                '''
                )
            connection.execute(
                '''
                CREATE TABLE IF NOT EXISTS deleted_photos (
                photo TEXT PRIMARY KEY
                )
                '''
            )
            connection.commit()

    def set_setting(self, name:str, value:str):
        with closing(self._connect()) as connection:
            connection.execute(
                '''
                INSERT INTO settings (name, value)
                VALUES (?, ?)
                ON CONFLICT(name)
                DO UPDATE SET value = excluded.value
                ''',
                (name, value),
            )
            connection.commit()

    def get_setting(self, name:str):
        with closing(self._connect()) as connection:
            row = connection.execute(
                '''
                SELECT value
                FROM settings
                WHERE name = ?
                ''',
                (name,),
            ).fetchone()

        if row is None:
            return None

        return row[0]

    def add_deleted_photo(self, photo:str) -> None:
        print(f'PhotoFrameDatabase: add_deleted_photo({photo})')
        with closing(self._connect()) as connection:
            connection.execute(
                '''
                INSERT INTO deleted_photos (photo)
                VALUES (?)
                ON CONFLICT(photo)
                DO NOTHING
                ''',
                (photo,),
            )
            connection.commit()

    def get_deleted_photos_list(self) -> list[str]:
        with closing(self._connect()) as connection:
            rows = connection.execute(
                '''
                SELECT photo
                FROM deleted_photos
                '''
            ).fetchall()

        return [row[0] for row in rows]