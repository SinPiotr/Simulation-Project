import pytest
from model.pump import Pump


@pytest.fixture
def pump():
    return Pump(10.0)

# testing initial state
def test_InitialState(pump):
    assert pump.speed == 10.0
    assert pump.pumping is False
    assert pump.flow is False
    assert pump.IfPumping() is False

# testing initial state with diffrent parameters
@pytest.mark.parametrize("speed", [0, 5, 12.5])
def test_InitSpeed(speed):
    pump = Pump(speed)

    assert pump.speed == speed
    assert pump.pumping is False

# testing turn on/off function
def test_SwitchOnAndOff(pump):
    pump.Switch()
    assert pump.pumping is True
    assert pump.IfPumping() is True

    pump.Switch()
    assert pump.pumping is False
    assert pump.IfPumping() is False

# testing switching pump multiple times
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

def test_SwitchMultipleTimes(pump, switches, expected):
    for _ in range(switches):
        pump.Switch()

    assert pump.IfPumping() is expected