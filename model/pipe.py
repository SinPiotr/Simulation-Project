class Pipe:
    def __init__(self):
        self.fluid_flow = False

    def IfFlow(self, flow):
        self.fluid_flow = flow

    def GetFlow(self):
        return self.fluid_flow