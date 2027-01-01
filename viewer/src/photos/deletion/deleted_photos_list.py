from pathlib import Path

from viewer.src.database.database_access import DatabaseAccess


class DeletedPhotosList:
    def __init__(self, database:DatabaseAccess):
        self._database = database
        list_from_database = self._database.get_deleted_photos_list()
        print(f'DeletedPhotosList: list_from_database={list_from_database}')
        self._deleted_list:set[str] = set(list_from_database)

    def add_deleted_photo(self, photo:str):
        self._database.add_deleted_photo(photo)
        self._deleted_list.add(photo)

    def has_photo_been_deleted(self, photo:str) -> bool:
        name = Path(photo).name
        return name in self._deleted_list