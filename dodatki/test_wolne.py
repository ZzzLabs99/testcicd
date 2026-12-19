import time

import pytest


@pytest.mark.parametrize("n", range(8))
def test_wolny(n):
    time.sleep(1)
    assert n >= 0
