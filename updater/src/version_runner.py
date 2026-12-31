from common.src.system_operations import SystemOperations
from updater.src.sandbox import Sandbox
from updater.src.subprocess_exec import SubprocessExec
from updater.src.version_repeater import DownloadResult


class VersionRunner:
    def __init__(self,
                 system_operations:SystemOperations,
                 subprocess_exec:SubprocessExec,
                 sandbox:Sandbox,
                 parameters):
        self._system_operations = system_operations
        self._subprocess_exec = subprocess_exec
        self._sandbox = sandbox
        self._parameters = parameters

    def run_version(self, name):
        release_folder = self._sandbox.get_version_folder(name)
        self.launch_app(
            release_folder,
            'synchroniser.synchroniser_main',
            '',
            3)
        self._subprocess_exec.launch_app_no_wait(
            release_folder,
            'web_server.web_server_main')
        exit_code = self.launch_app(
            release_folder,
            'viewer.viewer_app',
            self._parameters,
            10)
        if exit_code == 100:
            self._system_operations.log(
                f"Version {name} has been stopped due to version change.")
            return DownloadResult.CHECK_FOR_UPDATES
        if exit_code == 101:
            self._system_operations.log(
                f"Version {name} has been stopped by a Control-C event.")
            return DownloadResult.VERSION_APPLICATION_QUIT
        return DownloadResult.VERSION_APPLICATION_ENDED_UNEXPECTEDLY

    def launch_app(self, release_folder, module_name, parameters:str, sleep_time):
        self._system_operations.log(f'Launch {module_name} from {release_folder}')
        return self._subprocess_exec.launch_app(
            release_folder,
            module_name,
            parameters,
            sleep_time)
