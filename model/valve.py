class Valve:
    def __init__(self):
        self.open = False

    def Move(self):
        self.open = not self.open

    def IsOpen(self):
        return self.open