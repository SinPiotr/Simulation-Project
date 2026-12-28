from PyQt5.QtWidgets import QApplication, QWidget, QPushButton, QLabel
from PyQt5.QtCore import Qt, QTimer, QPointF
from PyQt5.QtGui import QPainter, QColor, QPen, QPainterPath
from math import *

from gui.tank_view import TankDraw
from gui.pipe_view import PipeDraw
from gui.pump_view import PumpDraw

class Simulation:
    def __init__(self):
        
        # adding tanks, pipes and other stuf
        self.tank1 = TankDraw(50, 50, 100, 200, QColor(0, 120, 255, 200), name="tank1")
        self.tank2 = TankDraw(450, 250, 100, 200, QColor(0, 120, 255, 200), name="tank2")
        self.tank3 = TankDraw(700, 50, 100, 200, QColor(0, 120, 255, 200), name="tank3")

        self.tanks = [self.tank1, self.tank2, self.tank3]

        self.pump1 = PumpDraw(250, 180, 10.0, "pump1", QColor(0 , 180 , 255))
        self.pump2 = PumpDraw(650, 180, 20.0, "pump2", QColor(0 , 180 , 255))

        self.pumps = [self.pump1, self.pump2]

        # pipes between tank1, pump1 and tank2
        self.pipe1 = PipeDraw(self.PipeRefenreceTankToPump(self.tank1.BottomMiddlePipePoint(), self.pump1.GetPositionStart()), 12, Qt.gray, QColor(0 , 180 , 255))
        self.pipe2 = PipeDraw(self.PipeRefenreceTankToPump(self.tank2.TopLeftPipePoint(), self.pump1.GetPositionEnd()), 12, Qt.gray, QColor(0 , 180 , 255))
        #pipes between tank3, pump2 and tank2
        self.pipe3 = PipeDraw(self.PipeRefenreceTankToPump(self.tank3.BottomMiddlePipePoint(), self.pump2.GetPositionEnd()), 12, Qt.gray, QColor(0 , 180 , 255))
        self.pipe4 = PipeDraw(self.PipeRefenreceTankToPump(self.tank2.TopRigthPipePoint(), self.pump2.GetPositionStart()), 12, Qt.gray, QColor(0 , 180 , 255))
        # pipes to fill up tank1 and tank 3
        self.pipe5 = PipeDraw(self.PipeRefenreceTankToPump([150, 0], self.tank1.TopMiddlePipePoint()), 12, Qt.gray, QColor(0 , 180 , 255))
        self.pipe6 = PipeDraw(self.PipeRefenreceTankToPump([800, 0], self.tank3.TopMiddlePipePoint()), 12, Qt.gray, QColor(0 , 180 , 255))

        self.pipes = [self.pipe1, self.pipe2, self.pipe3, self.pipe4, self.pipe5, self.pipe6]

    def Logic(self):

        # filling up tanks 1 and 3
        if self.pipe5.model.fluid_flow:
            self.tank1.model.AddFluid(8.5)

        if self.pipe6.model.fluid_flow:
            self.tank3.model.AddFluid(8.5)

        # start flow to the pipes
        if self.tank1.valve.model.open:
            self.pipe1.model.fluid_flow = True
            self.MovingFluidTankToPipe(self.tank1, self.pipe1)
        else:
            self.pipe1.model.fluid_flow = False
            

        if self.tank3.valve.model.open:
            self.pipe3.model.fluid_flow = True
            self.MovingFluidTankToPipe(self.tank3, self.pipe3)
        else:
            self.pipe3.model.fluid_flow = False
            

        # changing pumps fluid flow status
        if self.pipe1.model.current_ammount > 0.0:
            self.pump1.model.flow = True
        else:
            self.pump1.model.flow = False

        if self.pipe3.model.current_ammount > 0.0:
            self.pump2.model.flow = True
        else:
            self.pump2.model.flow = False

        # changing flow status for pipes between pumps and tank 2
        if self.pump1.model.flow and self.pump1.model.pumping:
            self.pipe2.model.fluid_flow = True
            self.MovingFluidPipeToPipe(self.pipe1, self.pipe2, self.pump1.model.speed)
        else:
            self.pipe2.model.fluid_flow = False

        if self.pump2.model.flow and self.pump2.model.pumping:
            self.pipe4.model.fluid_flow = True
            self.MovingFluidPipeToPipe(self.pipe3, self.pipe4, self.pump2.model.speed)
        else:
            self.pipe4.model.fluid_flow = False

        # filling up tank 2 with separation for flow from tank 1 and tank 3
        # from flow tank 1
        if self.pipe2.model.fluid_flow and not self.tank2.model.IfFull():
            ammount = self.tank2.model.capacity - self.tank2.model.current_ammount
            self.tank2.model.AddFluid(self.pipe2.model.RemoveFluid(ammount))

        # from flow tank 3
        if self.pipe4.model.fluid_flow and not self.tank2.model.IfFull():
            ammount = self.tank2.model.capacity - self.tank2.model.current_ammount
            self.tank2.model.AddFluid(self.pipe4.model.RemoveFluid(ammount))

    def MovingFluidTankToPipe(self, tank, pipe):
        g = 9.81
        speed = sqrt(g * tank.heigth * tank.model.level)
        free_space = pipe.model.capacity - pipe.model.current_ammount
        to_move = min(speed, free_space)
        pipe.model.AddFluid(to_move)
        tank.model.RemoveFluid(to_move)

    def MovingFluidPipeToPipe(self, source_pipe, target_pipe, pump_speed):
        free_space = target_pipe.model.capacity - target_pipe.model.current_ammount
        to_move = min(pump_speed, free_space)
        removed = source_pipe.model.RemoveFluid(to_move)
        target_pipe.model.AddFluid(removed)


    def PipeRefenreceTankToPump(self, start, end):

        points = [start, (start[0], end[1]), end]
        return points

