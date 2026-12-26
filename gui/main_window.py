import sys
from PyQt5.QtWidgets import QApplication, QWidget, QPushButton, QLabel
from PyQt5.QtCore import Qt, QTimer, QPointF
from PyQt5.QtGui import QPainter, QColor, QPen, QPainterPath
from model.simulation import Simulation

class MainWindow(QWidget):
    def __init__(self):
        super().__init__()
        # setting window size and bacground color
        self.setWindowTitle("Brewery simulation")
        self.setFixedSize(900, 600)
        self.setStyleSheet("background-color: #222;")

        # setting timer
        self.timer = QTimer()
        self.timer.timeout.connect(self.MainLoop)

        self.sim = Simulation()
        

        
    # Main loop
    def MainLoop(self):
        self.update()


    # function drawing all window elements
    def paintEvent(self, event):
        p = QPainter(self)
        p.setRenderHint(QPainter.Antialiasing)

        self.sim.tank1.Draw(p)
        self.sim.tank2.Draw(p)
        self.sim.pipe1.Draw(p)
        self.sim.tank1.valve.Draw(p)
        self.sim.pump1.Draw(p, self.sim.pipe1.model.GetFlow(), self.sim.pipe1.GetFluidColor())
        self.sim.pipe2.Draw(p)


