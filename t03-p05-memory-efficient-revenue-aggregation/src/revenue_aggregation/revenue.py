"""3.5 - Memory-Efficient Revenue Aggregation - Hard

Industry scenario:
    A finance job crashed with an out-of-memory error while summing a
    million-row order file using a list comprehension. The fix was a
    generator expression.

Task:
    Generate 1,000,000 orders where amount = i % 2000.
    Compute the total of amounts above 1000 using:
        (a) a list comprehension
        (b) a generator expression

    Measure peak memory with tracemalloc for both and report the difference.

Sample input:
    n = 1_000_000

Sample output:
    Total revenue (amount > 1000): 749250000
    List comprehension peak memory : ~ 8 MB or more
    Generator expression peak memory: < 0.1 MB

    The total is exact; the memory figures are indicative and depend on
    your machine.

Industry skill learned:
    Lazy evaluation and memory profiling, essential for data pipelines.
"""

import tracemalloc


def compare_memory(n: int) -> tuple[int, int, int]:
    """Return revenue and independent list/generator peak allocations in bytes."""
    if n < 0:
        raise ValueError("Number of orders cannot be negative")
    if tracemalloc.is_tracing():
        raise RuntimeError("Stop the existing tracemalloc session before comparing")

    tracemalloc.start()
    try:
        list_total = sum([i % 2000 for i in range(n) if i % 2000 > 1000])
        _, list_peak = tracemalloc.get_traced_memory()
    finally:
        tracemalloc.stop()

    tracemalloc.start()
    try:
        generator_total = sum(i % 2000 for i in range(n) if i % 2000 > 1000)
        _, generator_peak = tracemalloc.get_traced_memory()
    finally:
        tracemalloc.stop()

    if list_total != generator_total:
        raise RuntimeError("The aggregation methods produced different totals")
    return list_total, list_peak, generator_peak


def main() -> None:
    """Compare memory for a user-selected number of generated orders."""
    try:
        text = input("Number of orders [1000000]: ").strip()
        n = int(text) if text else 1_000_000
        total, list_peak, generator_peak = compare_memory(n)
        print("Total revenue (amount > 1000):", total)
        print(f"List comprehension peak memory : {list_peak / 1_000_000:.4f} MB")
        print(f"Generator expression peak memory: {generator_peak / 1_000_000:.4f} MB")
        print(
            f"Peak memory difference: {(list_peak - generator_peak) / 1_000_000:.4f} MB"
        )
    except (ValueError, RuntimeError) as error:
        print("Invalid input:", error)


if __name__ == "__main__":
    main()
