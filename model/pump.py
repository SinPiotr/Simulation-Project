# class for logic of the pump

class Pump:
    def __init__(self, speed):

        self.speed = speed
        self.pumping = False
        self.flow = False

    def Switch(self):
        self.pumping = not self.pumping

    def IfPumping(self):
        return self.pumping
        