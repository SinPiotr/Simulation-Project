from PyQt5.QtWidgets import QApplication, QWidget, QPushButton, QLabel
from PyQt5.QtCore import Qt, QTimer, QPointF
from PyQt5.QtGui import QPainter, QColor, QPen, QPainterPath
from model.valve import Valve

class ValveDraw:
    def __init__(self, point, color):
        self.x = point[0]
        self.y = point[1]
        self.fluid_color = color
        self.model = Valve()
        
    def Draw(self, painter):
        
        
        painter.setPen(Qt.white)
        if self.model.IsOpen():
            painter.drawText(int(self.x - 50), int(self.y + 15), "Open")
            pen = QPen(self.fluid_color, 4)
            pen.setJoinStyle(Qt.MiterJoin)
            painter.setPen(pen)
            painter.drawLine(int(self.x - 8), int(self.y), int(self.x + 8), int(self.y))
        else:
            painter.drawText(int(self.x - 50), int(self.y + 15), "Close")
            pen = QPen(Qt.white, 4)
            pen.setJoinStyle(Qt.MiterJoin)
            painter.setPen(pen)
            painter.drawLine(int(self.x - 8), int(self.y), int(self.x + 8), int(self.y))