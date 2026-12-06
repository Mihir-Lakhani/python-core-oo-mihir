"""4.5 - Resilient Exchange-Rate Client with Retry and Cache Decorators - Hard

Industry scenario:
    A fintech app calls a flaky exchange-rate API. It must retry transient
    failures and cache successful answers for 60 seconds to save paid calls.

Task:
    Implement @retry(times=3) and @ttl_cache(seconds=60) using closures and
    functools.wraps. Inject the clock and sleep functions so the behavior
    is testable. Count real calls to the underlying function.

Sample input:
    # Underlying get_rate('USD') fails twice, then returns 83.2.
    get_rate('USD')
    get_rate('USD')  # 10 seconds later

Sample output:
    attempt 1 failed
    attempt 2 failed
    83.2
    cache hit
    83.2
    underlying calls = 3

Industry skill learned:
    Decorators and closures for resilience and cost control.

Solution notes:
    Put the cache outside retry so a cache hit skips every real attempt.
    Only successful results are cached. Entries expire exactly at their TTL.
    The interactive demonstration uses a simulated API and clock; no paid
    service is called and there is no real waiting.
"""

import time
from functools import wraps


def retry(times=3, sleep=time.sleep):
    """Retry connection failures, with an injectable sleep function."""
    if times < 1:
        raise ValueError("At least one attempt is required")

    def decorate(function):
        @wraps(function)
        def wrapper(*args, **kwargs):
            for attempt in range(1, times + 1):
                try:
                    return function(*args, **kwargs)
                except (ConnectionError, TimeoutError):
                    print(f"attempt {attempt} failed")
                    if attempt == times:
                        raise
                    sleep(1)

        return wrapper

    return decorate


def ttl_cache(seconds=60, clock=time.monotonic):
    """Cache successful results for the given lifetime in seconds."""
    if seconds < 0:
        raise ValueError("Cache lifetime cannot be negative")

    def decorate(function):
        cache: dict = {}

        @wraps(function)
        def wrapper(*args, **kwargs):
            # The arguments identify which result belongs in the cache.
            key = (args, tuple(sorted(kwargs.items())))

            if key in cache:
                result, saved_at = cache[key]
                if clock() - saved_at < seconds:
                    print("cache hit")
                    return result

            result = function(*args, **kwargs)
            cache[key] = (result, clock())
            return result

        return wrapper

    return decorate


def demonstrate(currency="USD"):
    """Simulate two failures and a later cache hit without real waiting."""
    calls = 0
    current_time = 0

    def clock():
        return current_time

    def sleep(seconds):
        nonlocal current_time
        current_time += seconds

    @ttl_cache(seconds=60, clock=clock)
    @retry(times=3, sleep=sleep)
    def get_rate(code):
        nonlocal calls
        if code != "USD":
            raise ValueError("This example provides only the USD rate")
        calls += 1
        if calls <= 2:
            raise ConnectionError("Temporary failure")
        return 83.2

    print(get_rate(currency))
    current_time += 10
    print(get_rate(currency))
    print("underlying calls =", calls)


if __name__ == "__main__":
    try:
        currency = input("Currency [USD]: ").strip().upper() or "USD"
        demonstrate(currency)
    except (ValueError, ConnectionError, TimeoutError) as error:
        print("Error:", error)
