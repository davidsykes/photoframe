from typing import Protocol


class DatabaseAccess(Protocol):
    def add_deleted_photo(self, photo:str) -> None:
        ...
    def get_deleted_photos_list(self) -> list[str]:
        ...
