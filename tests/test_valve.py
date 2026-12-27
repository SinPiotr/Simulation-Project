import pytest
from model.valve import Valve

@pytest.fixture
def valve():
    return Valve()

# test init
def tset_InitState(valve):
    assert valve.open == False

# test opening and closing valve
def test_OpenCloseValve(valve):
    valve.Move()
    assert valve.open == True
    assert valve.IsOpen() == True

    valve.Move()
    assert valve.open == False
    assert valve.IsOpen() == False

# testing changing status of the valve multiple times
@pytest.mark.parametrize(
    "switches, expected",
    [
        (0, False),
        (1, True),
        (2, False),
        (3, True),
        (4, False),
    ],
)

def test_MultipleOpeningClosingValve(valve, switches, expected):
    for _ in range(switches):
        valve.Move()

    assert valve.open is expected
    assert valve.IsOpen() is expected