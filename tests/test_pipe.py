import pip
import pytest
from model.pipe import Pipe

@pytest.fixture
def pipe():
    return Pipe()

# testing init state
def test_InitState(pipe):
    assert pipe.fluid_flow == False
    assert pipe.GetFlow() == False

# testing changing flow status
def test_ChangeFlow(pipe):

    pipe.ChangeFlow()
    assert pipe.fluid_flow == True
    assert pipe.GetFlow() == True

    pipe.ChangeFlow()
    assert pipe.fluid_flow == False
    assert pipe.GetFlow() == False

# testing switching flow multiple times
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

def test_SwitchFlowMultipleTimes(pipe, switches, expected):
    for _ in range(switches):
        pipe.ChangeFlow()

    assert pipe.fluid_flow is expected
    assert pipe.GetFlow() is expected