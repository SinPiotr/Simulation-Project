from os import path
from PyQt5.QtWidgets import QApplication, QWidget, QPushButton, QLabel
from PyQt5.QtCore import Qt, QTimer, QPointF
from PyQt5.QtGui import QPainter, QColor, QPen, QPainterPath
from model.pipe import Pipe

class PipeDraw:
    def __init__(self, points, thickness, p_color, f_color):
        
        self.points = [QPointF(float(p[0]), float(p[1])) for p in points] # reference points for drawing pipe
        self.thickness = thickness
        self.pipe_color = p_color
        self.fluid_color = f_color
        self.model = Pipe() # logic of the pipe
        
    def Draw(self, painter):

        if len(self.points) < 2: # pipe need 3 or more reference points
            return

        # setting a path for drawing a pipe
        path = QPainterPath()
        path.moveTo(self.points[0])

        for p in self.points[1:]:
            path.lineTo(p)

        pipe_pen = QPen(self.pipe_color, self.thickness, Qt.SolidLine, Qt.RoundCap, Qt.RoundJoin)
        painter.setPen(pipe_pen)
        painter.setBrush(Qt.NoBrush)
        painter.drawPath(path)

        # drawing flowwing fluid in the pipe
        if self.model.current_ammount > 0.0:
            fluid_pen = QPen(self.fluid_color, self.thickness - 4, Qt.SolidLine, Qt.RoundCap, Qt.RoundJoin)
            painter.setPen(fluid_pen)
            painter.drawPath(path)
        

    def GetFluidColor(self):
        return self.fluid_color
