import pytest

from log_analysis.logs import analyze_logs


def test_sample():
    assert analyze_logs(
        [
            "10.0.0.1 GET /home 200",
            "10.0.0.2 POST /pay 500",
            "10.0.0.3 GET /cart 502",
            "10.0.0.2 GET /pay 503",
        ]
    ) == (["10.0.0.2", "10.0.0.3"], {"10.0.0.2": 2, "10.0.0.3": 1})


def test_empty():
    assert analyze_logs([]) == ([], {})


def test_threshold():
    assert analyze_logs(["10.0.0.1 GET / 499", "10.0.0.2 GET / 500"])[0] == ["10.0.0.2"]


def test_ipv6():
    assert analyze_logs(["::1 GET / 503"]) == (["::1"], {"::1": 1})


@pytest.mark.parametrize(
    "line", ["bad line", "bad GET / 500", "::1 GET / nope", "::1 GET / 600"]
)
def test_invalid_log(line):
    with pytest.raises(ValueError):
        analyze_logs([line])
