import pytest
from model.tank import Tank

@pytest.fixture
def tank():
    return Tank()

# testing initializiation
def test_InitialState(tank):
    assert tank.current_ammount == 0.0
    assert tank.capacity == 100.0
    assert tank.CurrentLevel() == 0.0
    assert tank.IfFull() is False
    assert tank.IfEmpty() is True

# testing adding fluid
def test_AddFluid(tank):
    added = tank.AddFluid(30.0)

    assert added == pytest.approx(30.0)
    assert tank.current_ammount == pytest.approx(30.0)
    assert tank.CurrentLevel() == pytest.approx(0.3)
    assert tank.IfEmpty() is False
    assert tank.IfFull() is False

# testing if tank can not overflow
def test_TankOverflow(tank):
    tank.AddFluid(80.0)
    added = tank.AddFluid(50.0)

    assert added == pytest.approx(20.0)
    assert tank.current_ammount == pytest.approx(100.0)
    assert tank.CurrentLevel() == pytest.approx(1.0)
    assert tank.IfFull() is True

# testing removing fluid from tank
def test_RemoveFluid(tank):
    tank.AddFluid(50.0)
    removed = tank.RemoveFluid(20.0)

    assert removed == pytest.approx(20.0)
    assert tank.current_ammount == pytest.approx(30.0)
    assert tank.CurrentLevel() == pytest.approx(0.3)

# testing updating level
def test_UpdateLevel(tank):
    tank.current_ammount = 45.0
    tank.UpdateLevel()

    assert tank.CurrentLevel() == pytest.approx(0.45)


# testing if fluid ammount can not go under 0
def test_RemovingFluidBelowZero(tank):
    tank.AddFluid(20.0)
    removed = tank.RemoveFluid(50.0)

    assert removed == pytest.approx(20.0)
    assert tank.current_ammount == pytest.approx(0.0)
    assert tank.CurrentLevel() == pytest.approx(0.0)
    assert tank.IfEmpty() is True

# testing adding fluid with negative ammount
def test_AddFluidNegativeValue(tank):
    added = tank.AddFluid(-30.0)

    assert added == pytest.approx(0.0)
    assert tank.current_ammount == pytest.approx(0.0)
    assert tank.CurrentLevel() == pytest.approx(0.0)
    assert tank.IfEmpty() is True
    assert tank.IfFull() is False

# testing removing fluid with negative ammount
def test_RemovingFluidBelowZero(tank):
    tank.AddFluid(20.0)
    removed = tank.RemoveFluid(-50.0)

    assert removed == pytest.approx(0.0)
    assert tank.current_ammount == pytest.approx(20.0)
    assert tank.CurrentLevel() == pytest.approx(0.2)
    assert tank.IfEmpty() is False

# testing thresholds of empty and full status
@pytest.mark.parametrize(
    "amount, expected",
    [
        (0.0, True),
        (0.1, True),
        (0.2, False),
    ],
)
def test_IfTankIsEmpty(tank, amount, expected):
    tank.AddFluid(amount)

    assert tank.IfEmpty() is expected


@pytest.mark.parametrize(
    "amount, expected",
    [
        (99.8, False),
        (99.9, True),
        (100.0, True),
    ],
)
def test_IfTankIsFull(tank, amount, expected):
    tank.AddFluid(amount)

    assert tank.IfFull() is expected
