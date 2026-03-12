import time


class FixedWindowCounter:
    def __init__(self, limit, window_size):
        self.limit = limit
        self.window_size = window_size
        self.counter = 0
        self.window_start = time.time()

    def allow(self):
        now = time.time()
        if now - self.window_start >= self.window_size:
            self.counter = 0
            self.window_start = now
        if self.counter < self.limit:
            self.counter += 1
            return True
        return False
