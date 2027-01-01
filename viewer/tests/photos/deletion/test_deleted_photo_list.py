import unittest
from unittest.mock import Mock

from viewer.src.database.database_access import DatabaseAccess
from viewer.src.photos.deletion.deleted_photos_list import DeletedPhotosList

class DeletedPhotosListTests(unittest.TestCase):
    def test_initially_photos_are_not_deleted(self):
        self.assertFalse(self.out.has_photo_been_deleted('Photo 1'))
        self.assertFalse(self.out.has_photo_been_deleted('Photo 2'))
        self.assertFalse(self.out.has_photo_been_deleted('Photo 3'))
        
    def test_photos_can_be_marked_as_deleted(self):
        self.out.add_deleted_photo('Photo 2')

        self.assertFalse(self.out.has_photo_been_deleted('Photo 1'))
        self.assertTrue(self.out.has_photo_been_deleted('Photo 2'))
        self.assertFalse(self.out.has_photo_been_deleted('Photo 3'))
        
    def test_marking_photos_as_deleted_updates_the_database(self):
        self.out.add_deleted_photo('Photo 2')

        self.database.add_deleted_photo.assert_called_once_with('Photo 2')

    def setUp(self):
        self.database = Mock(spec=DatabaseAccess)
        self.out = DeletedPhotosList(self.database)