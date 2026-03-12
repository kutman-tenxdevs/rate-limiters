import time

from token_bucket import TokenBucket
from leaking_bucket import LeakingBucket
from fixed_window_counter import FixedWindowCounter
from sliding_window_log import SlidingWindowLog
from sliding_window_counter import SlidingWindowCounter


def run_demo(name, limiter, total_requests, delay=0.15):
    print(f"\n{'=' * 45}")
    print(f"  {name}")
    print(f"{'=' * 45}")
    for i in range(1, total_requests + 1):
        result = limiter.allow()
        status = "ALLOWED" if result else "REJECTED"
        print(f"  Request {i:>2}: {status}")
        time.sleep(delay)


run_demo(
    "Token Bucket  (capacity=5, refill=2/s)",
    TokenBucket(capacity=5, refill_rate=2),
    total_requests=10,
)

run_demo(
    "Leaking Bucket  (capacity=5, leak=2/s)",
    LeakingBucket(capacity=5, leak_rate=2),
    total_requests=10,
)

run_demo(
    "Fixed Window Counter  (limit=3, window=1s)",
    FixedWindowCounter(limit=3, window_size=1),
    total_requests=8,
)

run_demo(
    "Sliding Window Log  (limit=3, window=1s)",
    SlidingWindowLog(limit=3, window_size=1),
    total_requests=8,
)

run_demo(
    "Sliding Window Counter  (limit=3, window=1s)",
    SlidingWindowCounter(limit=3, window_size=1),
    total_requests=8,
)
