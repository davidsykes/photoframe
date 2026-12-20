from pathlib import Path
import sys
import traceback
from common.src.system_operations import SystemOperations
from viewer.src.data.command_line_options import CommandLineOptions
from viewer.src.photo_frame_app import PhotoFrameApp
from viewer.src.viewer_exit_exception import ViewerExitException


APP_ROOT = Path(__file__).resolve().parent
PROJECT_ROOT = APP_ROOT.parent

def main() -> int:
    system_operations = SystemOperations()
    system_operations.set_logger('viewer', '..')
    system_operations.log(f"Starting Photo Frame Viewer from {PROJECT_ROOT}")
    try:
        command_line_options = CommandLineOptions(sys.argv)
        app = PhotoFrameApp(command_line_options)
        result = app.run(system_operations, PROJECT_ROOT)
        return result
    except ViewerExitException as e:
        system_operations.log(f'Exiting due to viewer exit exception {e}')
        return e.exit_code
    except KeyboardInterrupt as e:
        system_operations.log('Exiting due to keyboard interrupt')
        return 1
    except Exception as e:
        system_operations.error(f'Main Loop Exception: {e}')
        log_trace(system_operations,
                  traceback.format_exc().splitlines())
    return 0

def log_trace(system_operations:SystemOperations, trace:list[str]):
    for t in trace:
        system_operations.error(t)

if __name__ == '__main__':
    raise SystemExit(main())