from pathlib import Path
import unittest
from unittest.mock import Mock

from viewer.src.database.database_access import DatabaseAccess
from viewer.src.photos.deletion.deleted_photos_list import DeletedPhotosList

class DeletedPhotosListTests(unittest.TestCase):
    def test_the_delete_list_is_initialised(self):
        self.assertFalse(self.out.has_photo_been_deleted(self.photo(1)))
        self.assertFalse(self.out.has_photo_been_deleted(self.photo(2)))
        self.assertFalse(self.out.has_photo_been_deleted(self.photo(3)))
        self.assertTrue(self.out.has_photo_been_deleted(self.photo(4)))

    def test_photos_can_be_marked_as_deleted(self):
        self.out.add_deleted_photo('Photo 2.jpg')

        self.assertFalse(self.out.has_photo_been_deleted(self.photo(1)))
        self.assertTrue(self.out.has_photo_been_deleted(self.photo(2)))
        self.assertFalse(self.out.has_photo_been_deleted(self.photo(3)))
        self.assertTrue(self.out.has_photo_been_deleted(self.photo(4)))

    def test_marking_photos_as_deleted_updates_the_database(self):
        self.out.add_deleted_photo('Photo 2.jpg')

        self.database.add_deleted_photo.assert_called_once_with('Photo 2.jpg')

    def setUp(self):
        self.database = Mock(spec=DatabaseAccess)
        self.database.get_deleted_photos_list.return_value = ['Photo 4.jpg']
        self.out = DeletedPhotosList(self.database)

    def photo(self, number:int) -> str:
        spath = Path('path/to/photo') / f'Photo {number}.jpg'
        return str(spath)