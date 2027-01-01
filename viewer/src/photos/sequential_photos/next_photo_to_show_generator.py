from viewer.src.photos.deletion.deleted_photos_list import DeletedPhotosList
from viewer.src.photos.photo_history import PhotoHistory
from viewer.src.photos.sequential_photos.random_photo_selector import RandomPhotoSelector


class NextPhotoToShowGenerator:
    def __init__(self,
                 random_photo_selector:RandomPhotoSelector,
                 photo_history:PhotoHistory,
                 deleted_photo_list:DeletedPhotosList,
                 maximum_selection_attempts:int):
        self._random_photo_selector = random_photo_selector
        self._photo_history = photo_history
        self._deleted_photo_list = deleted_photo_list
        self._maximum_selection_attempts = maximum_selection_attempts

    def generate_next_photo(self) -> str:
        photo = self._random_photo_selector.select_photo()
        for _ in range(self._maximum_selection_attempts-1):
            print(f'Try photo={photo}')
            if self.photo_is_ok_to_show(photo):
                break
            photo = self._random_photo_selector.select_photo()
        print(f'NextPhotoToShowGenerator: generate_next_photo: photo={photo}')
        return photo

    def photo_is_ok_to_show(self, photo:str):
        if self._photo_history.has_photo_been_shown_recently(
                photo):
            return False
        if self._deleted_photo_list.has_photo_been_deleted(photo):
            return False
        return True
