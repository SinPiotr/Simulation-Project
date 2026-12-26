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

        self.pump1 = PumpDraw(100, 300, 10.0, "pump1")

        self.pipe1 = PipeDraw(self.PipeRefenrece(self.tank1.BottomMiddlePipePoint(), self.pump1.GetPositionStart()), 12, Qt.gray, QColor(0 , 180 , 255))
        self.pipe2 = PipeDraw(self.PipeRefenrece(self.pump1.GetPositionEnd(), self.tank2.TopLeftPipePoiont()), 12, Qt.gray, QColor(0 , 180 , 255))

    def PipeRefenrece(self, start, end):

        mid_y = (start[1] + end[1]) / 2
        points = [start, (start[0], mid_y), (end[0], mid_y), end]
        return points