from viewer.src.photos.sequential_photos.photo_from_photo_set_selector import PhotoFromPhotoSetSelector
from viewer.src.photos.sequential_photos.random_photo_set_selector import RandomPhotoSetSelector


class RandomPhotoSelector:
    def __init__(self,
                 random_photo_set_selector:RandomPhotoSetSelector,
                 photo_from_photo_set_selecter:PhotoFromPhotoSetSelector):
         self._random_photo_set_selector = random_photo_set_selector
         self._photo_from_photo_set_selecter = photo_from_photo_set_selecter

    def select_photo(self):
         photo_set = self._random_photo_set_selector.select_photo_set()
         photo = self._photo_from_photo_set_selecter.select_photo(photo_set)
         return photo