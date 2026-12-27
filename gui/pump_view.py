from PyQt5.QtWidgets import QApplication, QWidget, QPushButton, QLabel
from PyQt5.QtCore import Qt, QTimer, QPointF
from PyQt5.QtGui import QPainter, QColor, QPen, QPainterPath
from model.pump import Pump

# class representing pump in the system
class PumpDraw:
    def __init__(self, x, y, speed, name, fluid_color):
        self.x = x
        self.y = y
        self.width = 30
        self.heigth = 30
        self.name = name
        self.fluid_color = fluid_color
        self.model = Pump(speed)

    def Draw(self, painter):

        # depend of the pump status draw diffrent color of the pump white if off, green if on
        if self.model.IfPumping():
            p_pen = QPen(Qt.green, 4)
        else:
            p_pen = QPen(Qt.white, 4)

        p_pen.setJoinStyle(Qt.MiterJoin)
        painter.setPen(p_pen)
        painter.setBrush(Qt.NoBrush)
        painter.drawRect(int(self.x), int(self.y), int(self.width), int(self.heigth))
        painter.setPen(Qt.white)
        painter.drawText(int(self.x), int(self.y + self.heigth + 10), self.name)

        # if fluid is flowing to the pump draw fluid inside the pump
        if self.model.flow:
            painter.setPen(Qt.NoPen)
            painter.setBrush(self.fluid_color)
            painter.drawRect(int(self.x + 3), int(self.y + 3), int(self.width - 3), int(self.heigth - 3))


    def GetPositionStart(self):
        point = [self.x, self.y + (self.heigth / 2)]
        return point

    def GetPositionEnd(self):
        point = [self.x + self.width, self.y + (self.heigth / 2)]
        return point