class GameTime:

    START_HOUR = 6
    END_HOUR = 22
    MINUTES_PER_HOUR = 60

    def __init__(self):
        self._day = 1
        self._minutes = self.START_HOUR * self.MINUTES_PER_HOUR


    def __str__(self):
        return f"Day {self._day} | {self.formatted_time}"

    @property
    def day(self):
        return self._day

    @property
    def hour(self):
        return self._minutes // self.MINUTES_PER_HOUR

    @property
    def minute(self):
        return self._minutes % self.MINUTES_PER_HOUR

    @property
    def formatted_time(self):
        period = "AM" if self.hour < 12 else "PM"
        display_hour = self.hour % 12 or 12

        return f"{display_hour}:{self.minute:02d} {period}"

    @property
    def remaining_minutes(self):
        return (self.END_HOUR * self.MINUTES_PER_HOUR - self._minutes)

    @property
    def is_day_over(self):
        return self.remaining_minutes == 0

    def can_advance(self, minutes):
        if type(minutes) is not int or minutes <= 0:
            raise ValueError("Minutes must be a positive integer.")

        return minutes <= self.remaining_minutes

    def advance_time(self, minutes):
        if not self.can_advance(minutes):
            return False

        self._minutes += minutes
        return True

    def next_day(self):
        self._day += 1
        self._minutes = self.START_HOUR * self.MINUTES_PER_HOUR