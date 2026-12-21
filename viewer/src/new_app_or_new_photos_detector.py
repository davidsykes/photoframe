from viewer.src.data.remote_config_data_loader import RemoteConfigDataLoader
from viewer.src.viewer_exit_exception import ViewerExitException

class NewAppOrNewPhotosDetector:
    def __init__(self,
                 remote_config_version_loader:RemoteConfigDataLoader,
                 initial_remote_config_version:str):
        self._version_retriever = remote_config_version_loader
        self._last_version = initial_remote_config_version

    def poll(self) -> None:
        config_data = self._version_retriever.get_config_data()
        current_version = config_data.version
        if self._last_version != current_version:
            raise ViewerExitException(
                100,
                f"Version changed from {self._last_version} to {current_version}.")