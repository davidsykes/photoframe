from pathlib import Path
from common.src.action_result_recorder import ActionResultRecorder
from common.src.config_file_updater import ConfigFileUpdater
from common.src.remote_files_retriever import RemoteFilesRetriever
from common.src.config_file_loader import ConfigFileLoader
from common.src.system_operations import SystemOperations
from common.src.whole_project_configuration import WholeProjectConfiguration
from viewer.src.awake_periods.awake_decider import AwakeDecider
from viewer.src.awake_periods.awake_schedule import AwakeSchedule
from viewer.src.awake_periods.awake_schedule_checker import AwakeScheduleChecker
from viewer.src.cycle_stop_detector import CycleStopDetector
from viewer.src.data.command_line_options import CommandLineOptions
from viewer.src.data.photo_set import PhotoSet
from viewer.src.database.photo_frame_database import PhotoFrameDatabase
from viewer.src.display.display_on_off_controller import DisplayOnOffController
from viewer.src.display.display_scaler import DisplayScaler
from viewer.src.display.display_type import DisplayType
from viewer.src.display.display_wrapper import DisplayWrapper
from viewer.src.display.image_provider import ImageProvider
from common.src.subprocess_wrapper import SubprocessWrapper
from viewer.src.display.wlopm_commands import WlopmCommands
from viewer.src.display.wlr_randr_commands import WlrRandrCommands
from viewer.src.logic.image_display_duration_seconds_value_wrapper import ImageDisplayDurationSecondsWrapper
from viewer.src.logic.random_monitor import RandomMonitor
from viewer.src.main.main_loop import MainLoop
from viewer.src.menus.definitions.integer_value_modifier_menu import IntegerValueModifierMenu
from viewer.src.menus.definitions.settings_menu import SettingsMenu
from viewer.src.menus.definitions.time_modifier_menu import TimeModifierMenu
from viewer.src.menus.definitions.wifi_menu2 import WiFiMenu2
from viewer.src.menus.framework.event_handler import EventHandler
from viewer.src.menus.framework.events_handler import EventsHandler
from viewer.src.menus.definitions.first_menu import FirstMenu
from viewer.src.menus.definitions.debug_menu import DebugMenu
from viewer.src.menus.framework.menu_handler import MenuHandler
from viewer.src.menus.framework.menu_navigator import MenuNavigator
from viewer.src.monitoring.memory_monitor import MemoryMonitor
from viewer.src.monitoring.pid_rss_extractor import PIDRSSExtractor
from viewer.src.new_app_or_new_photos_detector import NewAppOrNewPhotosDetector
from viewer.src.data.remote_config_data_loader import RemoteConfigDataLoader
from viewer.src.photos.deletion.deleted_photos_list import DeletedPhotosList
from viewer.src.photos.deletion.photo_deleter import PhotoDeleter
from viewer.src.photos.historic_photo_chooser import HistoricPhotoChooser
from viewer.src.photos.loading_photo_sets.photo_set_date_retriever import PhotoSetDateRetriever
from viewer.src.photos.loading_photo_sets.photo_set_loader import PhotoSetLoader
from viewer.src.photos.loading_photo_sets.photo_sets_loader import PhotoSetsLoader
from viewer.src.photos.loading_photo_sets.random_weighter import RandomWeighter
from viewer.src.photos.loading_photo_sets.no_photos_to_show_handler import NoPhotosToProvideHandler
from viewer.src.photos.photo_history import PhotoHistory
from viewer.src.photos.sequential_photos.next_photo_to_show_cache import NextPhotoToShowCache
from viewer.src.photos.sequential_photos.next_photo_to_show_generator import NextPhotoToShowGenerator
from viewer.src.photos.sequential_photos.photo_from_photo_set_selector import PhotoFromPhotoSetSelector
from viewer.src.photos.sequential_photos.random_photo_selector import RandomPhotoSelector
from viewer.src.photos.loading_photo_sets.image_from_file_loader import ImageFromFileLoader
from viewer.src.photos.photo_to_display_chooser import PhotoToDisplayChooser
from viewer.src.photos.sequential_photos.random_photo_set_selector import RandomPhotoSetSelector
from viewer.src.status.action_status_result_status_updater import ActionStatusResultStatusUpdater
from viewer.src.status.application_status import ApplicationStatus
from viewer.src.logic.action_timer import ActionTimer
from viewer.src.status.version_loader import VersionLoader
from viewer.src.logic.randomiser import Randomiser
from viewer.src.wifi.hotspot_elucidator import HotSpotElucidator
from viewer.src.wifi.ssid_connector import SSIDConnector
from viewer.src.wifi.wifi_controller import WiFiController


class PhotoFrameApp:
    def __init__(self, command_line_options:CommandLineOptions):
        self._command_line_options = command_line_options

    def run(self, system_operations:SystemOperations, PROJECT_ROOT:Path):
        config_file_loader = ConfigFileLoader(system_operations)
        whole_project_configuration = WholeProjectConfiguration(
            config_file_loader
        )
        viewer_config_file_name = "viewer/viewer_config.json"
        viewer_configuration = config_file_loader.load_config_file(Path(viewer_config_file_name))
        if viewer_configuration is None:
            return 1
        images_folder = Path(whole_project_configuration.images_folder)
        status_updater = ApplicationStatus()
        remote_config_url = whole_project_configuration.remote_config_url
        remote_files_retriever = RemoteFilesRetriever(system_operations)
        action_status_result_status_updater = ActionStatusResultStatusUpdater(
            status_updater,
            system_operations)
        action_result_recorder = ActionResultRecorder(
            'Download remote config', action_status_result_status_updater)
        config_file_updater = ConfigFileUpdater(
            remote_files_retriever,
            config_file_loader,
            system_operations,
            action_result_recorder)
        status_updater.update_status('Filter', whole_project_configuration.photo_set_filter)
        VersionLoader(system_operations, status_updater)\
            .load_version_details(PROJECT_ROOT / 'VERSION')
        remote_config_version_loader = RemoteConfigDataLoader(
            config_file_updater,
            config_file_loader,
            status_updater,
            remote_config_url,
            PROJECT_ROOT / 'remote_viewer_config.json',
            )
        initial_remote_config_data = remote_config_version_loader.get_config_data()
        new_app_or_new_photos_detector = NewAppOrNewPhotosDetector(
            remote_config_version_loader,
            initial_remote_config_data.version
        )
        time_between_version_checks_seconds = viewer_configuration.get(
            "time_between_version_checks_seconds")
        timed_new_app_or_new_photos_detector = ActionTimer(
            'Remote update',
            system_operations,
            new_app_or_new_photos_detector.poll,
            time_between_version_checks_seconds)
        cycle_stop_detector = CycleStopDetector(
            [timed_new_app_or_new_photos_detector]
        )
        from viewer.src.monitoring.logs_analyser import LogsAnalyser
        LogsAnalyser(system_operations,
                     PROJECT_ROOT,
                     status_updater,
                     whole_project_configuration.viewer_app_working_folder).analyse_logs()

        display = None
        if self._command_line_options.display_type == DisplayType.PC_TEST_VERSION:
            from viewer.src.display.pcdisplay import PCSystemDisplay
            from viewer.src.menus.framework.events_emulator import EventsEmulator
            events = EventsEmulator(system_operations)
            display = PCSystemDisplay(events)
        elif self._command_line_options.display_type == DisplayType.PI_DISPLAY_VERSION:
            from viewer.src.display.pidisplay import PiSystemDisplay
            display = PiSystemDisplay(system_operations,
                                      status_updater,
                                      whole_project_configuration.hide_mouse)
        else:
            raise ValueError(f"Unknown display type: {self._display_type}")
        display_scalar = DisplayScaler(display)
        display.initialise_display(DisplayWrapper(display, display_scalar))

        photo_history = PhotoHistory(50)
        historic_photo_chooser = HistoricPhotoChooser(photo_history)
        randomiser = Randomiser()

        photo_sets = self.load_photo_sets(system_operations,
                                            initial_remote_config_data,
                                            images_folder,
                                            status_updater)
        random_monitor = RandomMonitor(photo_sets)
        photo_frame_database = PhotoFrameDatabase(
            whole_project_configuration.database_path
        )
        photo_frame_database.initialise()
        image_display_duration_seconds_value_wrapper = ImageDisplayDurationSecondsWrapper(
            photo_frame_database,
            whole_project_configuration.image_display_duration_seconds
        )
        deleted_photo_list = DeletedPhotosList(photo_frame_database)
        photo_deleter = PhotoDeleter(deleted_photo_list, photo_history)

        sequential_photo_chooser = self.build_random_photo_selector_module(
            system_operations,
            image_display_duration_seconds_value_wrapper,
            randomiser,
            photo_sets,
            photo_history,
            random_monitor,
            deleted_photo_list
        )

        awake_schedule = AwakeSchedule(photo_frame_database)
        status_updater.update_status('Wake time', awake_schedule.get_wake_time())
        status_updater.update_status('Sleep time', awake_schedule.get_sleep_time())
        awake_schedule_checker = AwakeScheduleChecker(
            system_operations,
            awake_schedule,
            self._command_line_options.always_awake
        )
        subprocess_wrapper = SubprocessWrapper()
        subprocess_command_generator = WlrRandrCommands()
        subprocess_command_generator = WlopmCommands()
        display_on_off_controller = DisplayOnOffController(
            subprocess_wrapper,
            subprocess_command_generator,
            status_updater,
            system_operations)
        display_on_off_controller.initialise()
        awake_decider = AwakeDecider(awake_schedule_checker, display_on_off_controller)

        events_handler, menu_handler = self.set_up_menu_system(
            subprocess_wrapper,
            status_updater,
            awake_decider,
            display_on_off_controller,
            random_monitor,
            display,
            system_operations,
            historic_photo_chooser,
            awake_schedule,
            image_display_duration_seconds_value_wrapper,
            initial_remote_config_data.photo_types,
            photo_deleter
        )

        image_from_file_loader = ImageFromFileLoader(display)
        if len(photo_sets) > 0:
            photo_path_provider = PhotoToDisplayChooser(
                awake_decider,
                historic_photo_chooser,
                sequential_photo_chooser
                )
        else:
            photo_path_provider = NoPhotosToProvideHandler(PROJECT_ROOT)
        image_provider = ImageProvider(
            photo_path_provider,
            image_from_file_loader)
        main_loop = MainLoop(
            cycle_stop_detector,
            image_provider,
            display,
            events_handler,
            menu_handler)
        try:
            main_loop.loop()
        finally:
            display_on_off_controller.display_on()

    def load_photo_sets(self,
                        system_operations:SystemOperations,
                        remote_config_data,
                        path_to_photo_sets,
                        status_updater):
        random_weighter = RandomWeighter(system_operations.get_today())
        photo_set_loader = PhotoSetLoader(system_operations,
                                          random_weighter,
                                          status_updater,
                                          {'.json', '.txt'})
        photo_set_date_retriever = PhotoSetDateRetriever()
        photo_sets_loader = PhotoSetsLoader(
            system_operations,
            photo_set_loader,
            photo_set_date_retriever
        )
        photo_sets = photo_sets_loader.load_photo_sets(
            remote_config_data,
            path_to_photo_sets)
        return photo_sets

    def build_random_photo_selector_module(self,
                                           system_operations,
                                           image_display_duration_seconds_value_wrapper,
                                           randomiser:Randomiser,
                                           photo_sets:list[PhotoSet],
                                           photo_history,
                                           random_monitor,
                                           deleted_photo_list:DeletedPhotosList):
        random_photo_set_selector = RandomPhotoSetSelector(
            randomiser,
            photo_sets,
            random_monitor)
        photo_from_photo_set_selecter = PhotoFromPhotoSetSelector(
            randomiser,
            random_monitor
        )
        random_photo_selector = RandomPhotoSelector(
            random_photo_set_selector,
            photo_from_photo_set_selecter)
        next_photo_to_show_generator = NextPhotoToShowGenerator(
            random_photo_selector,
            photo_history,
            deleted_photo_list,
            50
        )
        next_photo_to_show_timer = ActionTimer(
                'Image change new',
                system_operations,
                next_photo_to_show_generator.generate_next_photo,
                image_display_duration_seconds_value_wrapper.get
            )

        return NextPhotoToShowCache(next_photo_to_show_timer,
                                    photo_history)

    def set_up_menu_system(self,
                           subprocess_wrapper,
                           status_updater,
                           awake_decider,
                           display_on_off_controller,
                           random_monitor,
                           display,
                           system_operations:SystemOperations,
                           historic_photo_chooser,
                           awake_schedule,
                           image_display_duration_seconds_value_wrapper,
                           photo_types:list[str],
                           photo_deleter:PhotoDeleter):
        pid_rss_extractor = PIDRSSExtractor()
        memory_monitor = MemoryMonitor(
            subprocess_wrapper,
            status_updater,
            pid_rss_extractor)
        memory_monitor.check_memory_usage()
        debug_menu = DebugMenu(
            status_updater,
            awake_decider,
            display_on_off_controller,
            random_monitor,
            memory_monitor
            )
        menu_handler = MenuHandler(system_operations, historic_photo_chooser)
        menu_navigator = MenuNavigator(menu_handler,
                                       awake_schedule,
                                       image_display_duration_seconds_value_wrapper)
        menu_navigator.add_menu('time_modifier', TimeModifierMenu())
        menu_navigator.add_menu('value_modifier', IntegerValueModifierMenu())

        wifi_controller = WiFiController(subprocess_wrapper)
        hotspot_elucidator = HotSpotElucidator(wifi_controller)
        ssid_connector = SSIDConnector(wifi_controller)
        # menu_navigator.add_menu('wifi_menuXX', WiFiMenu(system_operations,
        #                                               hotspot_elucidator,
        #                                               ssid_connector,
        #                                               wifi))
        menu_navigator.add_menu('wifi_menu', WiFiMenu2(system_operations,
                                                      ssid_connector,
                                                      photo_types))



        settings_menu = SettingsMenu(menu_navigator, debug_menu, awake_decider)

        first_menu = FirstMenu(menu_handler, settings_menu, debug_menu,
                               historic_photo_chooser,
                               photo_deleter)
        menu_handler.set_main_menu(first_menu)
        event_handler = EventHandler(menu_handler, system_operations)
        events_handler = EventsHandler(display, event_handler, awake_decider)
        return events_handler, menu_handler