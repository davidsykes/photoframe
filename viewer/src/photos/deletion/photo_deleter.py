from viewer.src.photos.deletion.deleted_photos_list import DeletedPhotosList
from viewer.src.photos.photo_history import PhotoHistory


class PhotoDeleter:
    def __init__(self,
                 deleted_photos_list:DeletedPhotosList,
                 photo_history:PhotoHistory):
        self._deleted_photos_list = deleted_photos_list
        self._photo_history = photo_history

    def delete_photo(self, photo:str):
        self._deleted_photos_list.add_deleted_photo(photo)
        self._photo_history.delete_photo(photo)