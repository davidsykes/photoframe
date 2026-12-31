from pathlib import Path
from common.src.system_operations import SystemOperations


APP_ROOT = Path(__file__).resolve().parent
PROJECT_ROOT = APP_ROOT.parent

def main() -> int:
    system_operations = SystemOperations()
    system_operations.set_logger('web_server', '..')
    system_operations.log(f"Starting Web Server from {PROJECT_ROOT}")
    return 0

def log_trace(system_operations:SystemOperations, trace:list[str]):
    for t in trace:
        system_operations.error(t)

if __name__ == '__main__':
    raise SystemExit(main())