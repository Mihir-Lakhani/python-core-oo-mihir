import tracemalloc

import pytest

from revenue_aggregation.revenue import compare_memory


def test_million_order_sample():
    total, list_peak, generator_peak = compare_memory(1_000_000)
    assert total == 749250000
    assert list_peak > generator_peak


def test_empty():
    assert compare_memory(0)[0] == 0


def test_exclusive_threshold():
    assert compare_memory(1001)[0] == 0
    assert compare_memory(1002)[0] == 1001


def test_negative_count():
    with pytest.raises(ValueError):
        compare_memory(-1)


def test_preserves_existing_profiler():
    tracemalloc.start()
    try:
        with pytest.raises(RuntimeError):
            compare_memory(10)
        assert tracemalloc.is_tracing()
    finally:
        tracemalloc.stop()
