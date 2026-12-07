# Graph.py - graph window: plot the temperatures and export the data
from PySide6.QtWidgets import QApplication, QWidget, QLabel, QComboBox, QPushButton, QFileDialog
from PySide6.QtCore import QUrl
from PySide6.QtGui import QDesktopServices
from matplotlib.backends.backend_qtagg import FigureCanvasQTAgg, NavigationToolbar2QT
from matplotlib.figure import Figure


class GraphWindow(QWidget):

    def __init__(self, main_window=None):
        super().__init__()
        self.main_window = main_window
        self.initUI()

    def initUI(self):
        self.setWindowTitle('Graphs - Heat Transfer Simulator')
        self.setGeometry(300, 120, 820, 645)

        self.body_label = QLabel('Body:', self)
        self.body_label.setGeometry(20, 20, 50, 35)

        self.body_combo = QComboBox(self)
        self.body_combo.setGeometry(75, 20, 140, 35)
        self.body_combo.addItem('Body 1')
        self.body_combo.addItem('Body 2')

        self.plot_button = QPushButton('Plot', self)
        self.plot_button.setGeometry(235, 20, 120, 35)
        self.plot_button.clicked.connect(self.plot_graph)

        self.clear_button = QPushButton('Clear', self)
        self.clear_button.setGeometry(365, 20, 120, 35)
        self.clear_button.clicked.connect(self.clear_graph)

        self.export_button = QPushButton('Export to Excel', self)
        self.export_button.setGeometry(640, 20, 160, 35)
        self.export_button.clicked.connect(self.export_to_csv)

        self.status_label = QLabel('', self)
        self.status_label.setGeometry(20, 60, 780, 25)
        self.status_label.setObjectName('status_label')

        self.figure = Figure(dpi=110)
        self.ax = self.figure.add_subplot(1, 1, 1)
        self.setup_axes()
        self.figure.tight_layout()

        self.canvas = FigureCanvasQTAgg(self.figure)
        self.canvas.setParent(self)
        self.canvas.setGeometry(20, 145, 780, 480)

        self.toolbar = NavigationToolbar2QT(self.canvas, self)
        self.toolbar.setGeometry(20, 95, 780, 40)
        self.toolbar.setObjectName('graph_toolbar')

    def setup_axes(self):
        self.ax.set_title('Temperature vs. Time', fontsize=16, color=(0.2, 0.2, 0.2))
        self.ax.set_xlabel('Time [s]', fontsize=13)
        self.ax.set_ylabel('Temperature [°C]', fontsize=13)
        self.ax.spines['top'].set_visible(False)
        self.ax.spines['right'].set_visible(False)

    def set_status(self, message, color='#f39c12'):
        self.status_label.setText(message)
        self.status_label.setStyleSheet(f'color: {color};')

    def plot_graph(self):
        if self.main_window is None or len(self.main_window.history_time) == 0:
            self.set_status('Run a simulation first.')
            return

        self.set_status('')
        times = self.main_window.history_time
        choice = self.body_combo.currentText()
        if choice == 'Body 1':
            temps = self.main_window.history_temp_1body
        else:
            temps = self.main_window.history_temp_2body

        self.ax.plot(times, temps, linewidth=2, label=f'{choice}, start {temps[0]:.0f} °C')
        self.ax.legend()
        self.figure.tight_layout()
        self.canvas.draw()

    def clear_graph(self):
        self.set_status('')
        self.ax.clear()
        self.setup_axes()
        self.canvas.draw()

    def export_to_csv(self):
        if self.main_window is None or len(self.main_window.history_time) == 0:
            self.set_status('Run a simulation first.')
            return

        file_name, _ = QFileDialog.getSaveFileName(self, 'Save experiment data', 'experiment_data.csv', 'CSV files (*.csv)')
        if file_name == '':
            return

        try:
            with open(file_name, 'w') as f:
                f.write('Time [s],Temperature 1 [C],Temperature 2 [C]\n')
                for i in range(len(self.main_window.history_time)):
                    t = self.main_window.history_time[i]
                    t1 = self.main_window.history_temp_1body[i]
                    t2 = self.main_window.history_temp_2body[i]
                    f.write(f'{t:.3f},{t1:.3f},{t2:.3f}\n')
        except PermissionError:
            self.set_status('Close the file in Excel and try again.')
            return

        self.set_status(f'Exported {len(self.main_window.history_time)} rows to {file_name}', '#2ecc71')
        QDesktopServices.openUrl(QUrl.fromLocalFile(file_name))


if __name__ == '__main__':
    app = QApplication()
    with open('style.qss', 'r') as f:
        app.setStyleSheet(f.read())
    window = GraphWindow()
    window.show()
    app.exec()