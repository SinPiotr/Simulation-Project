import sys
from PyQt5.QtWidgets import QApplication, QWidget, QPushButton, QLabel, QHBoxLayout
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
        self.running = False
        
        # setting all buttons/sliders
        self.SetupButtons()

     
    def SetupButtons(self):
        controls = [
            ("Start/Stop", self.SwitchSim),
            ("Fill tank 1", self.sim.pipe5.model.ChangeFlow),
            ("Open/Close Valve 1", self.sim.tank1.valve.model.Move),
            ("On/Off Pump 1", self.sim.pump1.model.Switch),
            ("Fill tank 3", self.sim.pipe6.model.ChangeFlow),
            ("Open/Close Valve 3", self.sim.tank3.valve.model.Move),
            ("On/Off Pump 2", self.sim.pump2.model.Switch),
        ]

        panel = QWidget(self)
        panel.setGeometry(10, 545, 880, 40)

        layout = QHBoxLayout(panel)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(8)

        self.buttons = []
        for text, handler in controls:
            btn = QPushButton(text)
            btn.setFixedHeight(30)
            btn.setStyleSheet("background-color: #444; color: white;")
            btn.clicked.connect(handler)
            layout.addWidget(btn)
            self.buttons.append(btn)

       
    def SwitchSim(self):
        if self.running: self.timer.stop()
        else: self.timer.start(200)
        self.running = not self.running

    # Main loop
    def MainLoop(self):
        self.sim.Logic()
        self.update()
        print(self.sim.pipe6.model.fluid_flow)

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


