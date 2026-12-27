from PyQt5.QtWidgets import QApplication, QWidget, QPushButton, QLabel
from PyQt5.QtCore import Qt, QTimer, QPointF
from PyQt5.QtGui import QPainter, QColor, QPen, QPainterPath

from gui.tank_view import TankDraw
from gui.pipe_view import PipeDraw
from gui.pump_view import PumpDraw

class Simulation:
    def __init__(self):
        
        # adding tanks, pipes and other stuf
        self.tank1 = TankDraw(50, 50, 100, 200, QColor(0, 120, 255, 200), name="tank1")
        self.tank2 = TankDraw(450, 250, 100, 200, QColor(0, 120, 255, 200), name="tank2")
        self.tank3 = TankDraw(700, 50, 100, 200, QColor(0, 120, 255, 2000), name="tank3")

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

        self.pipes = [self.pipe1, self.pipe2, self.pipe3, self.pipe4]


    
    def PipeRefenreceTankToPump(self, start, end):

        points = [start, (start[0], end[1]), end]
        return points

