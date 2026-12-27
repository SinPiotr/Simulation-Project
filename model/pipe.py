class Pipe:
    def __init__(self):
        self.fluid_flow = False

    def ChangeFlow(self):
        self.fluid_flow = not self.fluid_flow

    def GetFlow(self):
        return self.fluid_flow