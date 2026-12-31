import unittest
from unittest.mock import Mock

from common.src.system_operations import SystemOperations
from viewer.src.data.remote_config_data import RemoteConfigData
from viewer.src.new_app_or_new_photos_detector import NewAppOrNewPhotosDetector
from viewer.src.data.remote_config_data_loader import RemoteConfigDataLoader
from viewer.src.viewer_exit_exception import ViewerExitException

class NewAppOrNewPhotosDetectorTests(unittest.TestCase):
    def test_nothing_happens_until_the_version_changes(self):
        self.out.poll()
        self.out.poll()
        self.out.poll()
        self.out.poll()

        self.remote_config_version_loader.get_config_data.return_value =(
            RemoteConfigData('4.5.6', ['photo folders'], []))
        with self.assertRaises(ViewerExitException) as context:
            self.out.poll()
        self.assertEqual(str(context.exception),
                         "100 -> Version changed from 1.2.3 to 4.5.6.")

    def setUp(self):
        self.remote_config_version_loader = Mock(spec=RemoteConfigDataLoader)
        self.remote_config_version_loader.get_config_data.return_value =(
            RemoteConfigData('1.2.3', ['photo folders'], []))
        self.system_operations = Mock(spec=SystemOperations)
        self.out = NewAppOrNewPhotosDetector(
            self.remote_config_version_loader,
            '1.2.3')