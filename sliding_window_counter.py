import time


class SlidingWindowCounter:
    def __init__(self, limit, window_size):
        self.limit = limit
        self.window_size = window_size
        self.current_count = 0
        self.previous_count = 0
        self.window_start = time.time()

    def allow(self):
        now = time.time()
        elapsed = now - self.window_start

        if elapsed >= self.window_size * 2:
            self.previous_count = 0
            self.current_count = 0
            self.window_start = now
        elif elapsed >= self.window_size:
            self.previous_count = self.current_count
            self.current_count = 0
            self.window_start += self.window_size

        elapsed_in_current = now - self.window_start
        weight = 1 - (elapsed_in_current / self.window_size)
        estimated = self.previous_count * weight + self.current_count

        if estimated < self.limit:
            self.current_count += 1
            return True
        return False
