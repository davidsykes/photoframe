from viewer.src.awake_periods.awake_schedule import AwakeSchedule


class AwakeScheduleChecker:
    def __init__(self,
                 system_operations,
                 awake_schedule:AwakeSchedule,
                 always_awake):
        self._system_operations = system_operations
        self._awake_schedule = awake_schedule
        self.always_awake = always_awake

    def are_we_awake(self):
        if self.always_awake:
            return True
        current_time = self._system_operations.get_current_time_of_day()
        if current_time >= self._awake_schedule.get_wake_time() and \
            current_time < self._awake_schedule.get_sleep_time():
            return True
        return False
    