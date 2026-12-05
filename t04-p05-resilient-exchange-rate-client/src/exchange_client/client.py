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

from collections.abc import Callable
from functools import wraps
from math import isfinite
from time import monotonic
from time import sleep as real_sleep
from typing import ParamSpec, TypeVar

P = ParamSpec("P")
R = TypeVar("R")


def retry(
    times: int = 3,
    *,
    delay: float = 0.0,
    sleep: Callable[[float], None] = real_sleep,
    exceptions: tuple[type[Exception], ...] = (ConnectionError, TimeoutError),
) -> Callable[[Callable[P, R]], Callable[P, R]]:
    """Retry transient failures, making at most times underlying calls."""
    if times < 1 or not isfinite(delay) or delay < 0:
        raise ValueError("Attempts must be positive and delay non-negative")

    def decorate(function: Callable[P, R]) -> Callable[P, R]:
        @wraps(function)
        def wrapper(*args: P.args, **kwargs: P.kwargs) -> R:
            for attempt in range(1, times):
                try:
                    return function(*args, **kwargs)
                except exceptions:
                    print(f"attempt {attempt} failed")
                    sleep(delay)
            # The last failure is allowed to propagate to the caller.
            return function(*args, **kwargs)

        return wrapper

    return decorate


def ttl_cache(
    seconds: float = 60,
    *,
    clock: Callable[[], float] = monotonic,
) -> Callable[[Callable[P, R]], Callable[P, R]]:
    """Cache successful results by arguments until the injected clock expires them."""
    if not isfinite(seconds) or seconds < 0:
        raise ValueError("Cache lifetime must be finite and non-negative")

    def decorate(function: Callable[P, R]) -> Callable[P, R]:
        cache: dict[tuple, tuple[float, R]] = {}

        @wraps(function)
        def wrapper(*args: P.args, **kwargs: P.kwargs) -> R:
            key = (args, tuple(sorted(kwargs.items())))
            try:
                hash(key)
            except TypeError:
                # Lists/dicts cannot be dictionary keys; still call the function.
                return function(*args, **kwargs)
            now = clock()
            # Remove expired entries so old argument values do not accumulate.
            for old_key in list(cache):
                if cache[old_key][0] <= now:
                    del cache[old_key]
            if key in cache:
                print("cache hit")
                return cache[key][1]
            result = function(*args, **kwargs)
            cache[key] = (clock() + seconds, result)
            return result

        return wrapper

    return decorate


def demonstrate(currency: str = "USD") -> None:
    """Run the workbook scenario using a fake API and a controllable clock."""
    calls = 0
    current_time = 0.0

    def clock() -> float:
        return current_time

    def sleep(seconds: float) -> None:
        nonlocal current_time
        current_time += seconds

    @ttl_cache(seconds=60, clock=clock)
    @retry(times=3, delay=1, sleep=sleep)
    def get_rate(code: str) -> float:
        nonlocal calls
        calls += 1
        if code != "USD":
            raise ValueError("This demonstration provides only the USD example rate")
        if calls <= 2:
            raise ConnectionError("Simulated transient API failure")
        return 83.2

    print(get_rate(currency))
    current_time += 10
    print(get_rate(currency))
    print("underlying calls =", calls)


def main() -> None:
    """Read the example currency and demonstrate retry plus caching."""
    try:
        currency = input("Currency [USD]: ").strip().upper() or "USD"
        demonstrate(currency)
    except (ValueError, ConnectionError, TimeoutError) as error:
        print("Error:", error)


if __name__ == "__main__":
    main()
