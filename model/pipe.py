class Pipe:
    def __init__(self):
        self.fluid_flow = False
        self.capacity = 20.0
        self.current_ammount = 0.0

    def ChangeFlow(self):
        self.fluid_flow = not self.fluid_flow
        if self.current_ammount == 0.0:
            self.current_ammount = 8.5
        else:
            self.current_ammount = 0.0

    def GetFlow(self):
        return self.fluid_flow

    def AddFluid(self, ammount):
        if ammount >= 0.0:
            free_space = self.capacity - self.current_ammount  # caltulating free space in the pipe
            added = min(free_space, ammount) # chekcing with are smaller free space or adding value and selecting that value to add
            self.current_ammount += added
        else: added = 0
        return added

    def RemoveFluid(self, ammount):
        if ammount >= 0.0:
            removed = min(self.current_ammount, ammount)
            self.current_ammount -= removed
        else: removed = 0
        return removed