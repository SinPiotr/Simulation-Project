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
        
        # setting all buttons/sliders
        
    # Main loop
    def MainLoop(self):
        self.update()


    # function drawing all window elements
    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.Antialiasing)

        # loops to draw elements t = tanks, p = pumps, pi = pipes
        for t in self.sim.tanks:
           t.Draw(painter)
           t.valve.Draw(painter)

        for p in self.sim.pumps: p.Draw(painter)

        for pi in self.sim.pipes: pi.Draw(painter)


