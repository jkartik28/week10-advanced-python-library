import pytest
from advanced_lib.decorators import retry, RetryError

def test_retry_success():
    calls = {"count": 0}

    @retry(attempts=3)
    def func():
        calls["count"] += 1
        if calls["count"] < 2:
            raise ValueError
        return "ok"

    assert func() == "ok"


def test_retry_failure():
    @retry(attempts=2)
    def fail():
        raise ValueError

    with pytest.raises(RetryError):
        fail()
