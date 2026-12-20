from pathlib import Path

from common.src.action_result_recorder_protocol import ActionResultRecorderProtocol
from common.src.config_file_loader import ConfigFileLoader
from common.src.remote_files_retriever import RemoteFilesRetriever
from common.src.system_operations import SystemOperations

class ConfigFileUpdater:
    def __init__(self,
                 remote_files_retriever:RemoteFilesRetriever,
                 config_file_loader:ConfigFileLoader,
                 sys_operations:SystemOperations,
                 status_updater:ActionResultRecorderProtocol):
        self._remote_files_retriever = remote_files_retriever
        self._config_file_loader = config_file_loader
        self._sys_operations = sys_operations
        self._status_updater = status_updater

    def update_config_file(self, remote_url:str, local_file_path:Path):
        local_file_path = Path(local_file_path)
        temp_local_file_path = local_file_path.with_suffix('.new')
        success = False
        if self._remote_files_retriever.download_file_or_return_false(
            remote_url, temp_local_file_path) is True:
            if (self._config_file_loader.load_config_file(
                temp_local_file_path) is not None):
                self._sys_operations.replace_file(
                    temp_local_file_path, local_file_path)
                success = True
            else:
                self._sys_operations.delete_file(temp_local_file_path)
        self._status_updater.update_status(success)