import unittest
from unittest.mock import Mock

from viewer.src.photos.deletion.deleted_photos_list import DeletedPhotosList
from viewer.src.photos.deletion.photo_deleter import PhotoDeleter
from viewer.src.photos.photo_history import PhotoHistory

class PhotoDeletorTests(unittest.TestCase):
    def test_photos_are_removed_from_the_history(self):
        self.out.delete_photo('photo')

        self.photo_history.delete_photo.assert_called_once_with('photo')
        
    def test_photos_are_added_to_the_deleted_list(self):
        self.out.delete_photo('photo')

        self.deleted_photos.add_deleted_photo.assert_called_once_with('photo')

    def setUp(self):
        self.deleted_photos = Mock(spec=DeletedPhotosList)
        self.photo_history = Mock(spec=PhotoHistory)
        self.out = PhotoDeleter(
            self.deleted_photos,
            self.photo_history
        )