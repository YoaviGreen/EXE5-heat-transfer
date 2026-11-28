# Graph.py - graph window: plot the temperatures and export the data
from PySide6.QtWidgets import QApplication, QWidget, QLabel, QComboBox, QPushButton
from matplotlib.backends.backend_qtagg import FigureCanvasQTAgg, NavigationToolbar2QT
from matplotlib.figure import Figure


class GraphWindow(QWidget):

    def __init__(self, main_window=None):
        super().__init__()
        self.main_window = main_window    # remember who the main window is
        self.initUI()

    def initUI(self):
        self.setWindowTitle('Graphs - Heat Transfer Simulator')
        self.setGeometry(300, 120, 820, 620)

        self.body_label = QLabel('Body:', self)
        self.body_label.setGeometry(20, 20, 50, 35)

        self.body_combo = QComboBox(self)
        self.body_combo.setGeometry(75, 20, 140, 35)
        self.body_combo.addItem('Body 1')
        self.body_combo.addItem('Body 2')

        self.plot_button = QPushButton('Plot', self)
        self.plot_button.setGeometry(235, 20, 120, 35)

        self.clear_button = QPushButton('Clear', self)
        self.clear_button.setGeometry(365, 20, 120, 35)

        self.export_button = QPushButton('Export to Excel', self)
        self.export_button.setGeometry(640, 20, 160, 35)

        self.figure = Figure(dpi=110)
        self.ax = self.figure.add_subplot(1, 1, 1)
        self.ax.set_title('Temperature vs. Time', fontsize=16, color=(0.2, 0.2, 0.2))
        self.ax.set_xlabel('Time [s]', fontsize=13)
        self.ax.set_ylabel('Temperature [°C]', fontsize=13)
        self.ax.spines['top'].set_visible(False)
        self.ax.spines['right'].set_visible(False)
        self.figure.tight_layout()

        self.canvas = FigureCanvasQTAgg(self.figure)
        self.canvas.setParent(self)
        self.canvas.setGeometry(20, 120, 780, 480)

        self.toolbar = NavigationToolbar2QT(self.canvas, self)
        self.toolbar.setGeometry(20, 70, 780, 40)
        self.toolbar.setObjectName('graph_toolbar')


if __name__ == '__main__':
    app = QApplication()
    with open('style.qss', 'r') as f:
        app.setStyleSheet(f.read())
    window = GraphWindow()
    window.show()
    app.exec()