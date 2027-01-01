from typing import Protocol


class DatabaseAccess(Protocol):
    def add_deleted_photo(self, photo:str):
        ...
