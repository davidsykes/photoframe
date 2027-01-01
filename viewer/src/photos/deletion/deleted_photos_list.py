from viewer.src.database.database_access import DatabaseAccess


class DeletedPhotosList:
    def __init__(self, database:DatabaseAccess):
        self._database = database
        self._deleted_list:set[str] = set()

    def add_deleted_photo(self, photo:str):
        self._database.add_deleted_photo(photo)
        self._deleted_list.add(photo)

    def has_photo_been_deleted(self, photo:str) -> bool:
        return photo in self._deleted_list