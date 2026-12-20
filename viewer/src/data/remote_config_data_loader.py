from pathlib import Path

from common.src.config_file_loader import ConfigFileLoader
from common.src.config_file_updater import ConfigFileUpdater
from viewer.src.data.remote_config_data import RemoteConfigData
from viewer.src.status.application_status import ApplicationStatus
from viewer.src.viewer_exit_exception import ViewerExitException


class RemoteConfigDataLoader:
    def __init__(self,
                 config_file_updater:ConfigFileUpdater,
                 config_file_loader:ConfigFileLoader,
                 status_updater:ApplicationStatus,
                 remote_config_url:str,
                 local_config_path:Path):
        self._config_file_updater = config_file_updater
        self._config_file_loader = config_file_loader
        self._status_updater = status_updater
        self._remote_config_url = remote_config_url
        self._local_config_path = local_config_path

    def get_config_data(self) -> RemoteConfigData:
        self._config_file_updater.update_config_file(
            self._remote_config_url,
            self._local_config_path)
        config = self._config_file_loader.load_config_file(
            self._local_config_path)
        if config is None:
            raise ViewerExitException(102, "Config file not found.")
        version = config.get('version')
        photo_folders = config.get('photo_folders')
        photo_types = config.get_or_default('photo_types', [])
        self._status_updater.update_status('Last Version Check', version)
        return RemoteConfigData(
            version,
            photo_folders,
            photo_types
        )
