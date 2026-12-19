import random
import time

from payouts.settlement import split_payout


def test_split_is_fast_enough_for_the_morning_batch():
    start = time.perf_counter()
    time.sleep(random.uniform(0.005, 0.030))  # stands in for fetching the day's batch
    split_payout(1_000_000, 7)
    assert time.perf_counter() - start < 0.015
