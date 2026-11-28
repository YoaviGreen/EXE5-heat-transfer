from PySide6.QtWidgets import QApplication, QWidget, QLabel, QSlider, QDoubleSpinBox
from PySide6.QtCore import Qt


class HeatTransfer(QWidget):
    def __init__(self):
        super().__init__()
        self.setupUI()

    def setupUI(self):
        self.setWindowTitle('Heat Transfer Simulator')
        self.setGeometry(200, 100, 900, 520)

        self.slider_1 = QSlider(Qt.Orientation.Vertical, self)
        self.slider_1.setGeometry(40, 60, 30, 260)
        self.slider_1.setRange(0, 200)
        self.slider_1.setValue(200)

        self.body_1 = QLabel('1', self)
        self.body_1.setGeometry(100, 60, 180, 260)
        self.body_1.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.body_1.setStyleSheet('background-color: #e74c3c; border: 2px solid #333; font-size: 40px;')

        self.temp_1_label = QLabel('T1:', self)
        self.temp_1_label.setGeometry(100, 335, 40, 30)

        self.temp_1_output = QDoubleSpinBox(self)
        self.temp_1_output.setGeometry(140, 335, 140, 30)
        self.temp_1_output.setRange(0, 200)
        self.temp_1_output.setDecimals(3)
        self.temp_1_output.setSuffix(' °C')
        self.temp_1_output.setValue(200)
        self.temp_1_output.setReadOnly(True)
        self.temp_1_output.setObjectName('output')

        self.body_2 = QLabel('2', self)
        self.body_2.setGeometry(620, 60, 180, 260)
        self.body_2.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.body_2.setStyleSheet('background-color: #3498db; border: 2px solid #333; font-size: 40px;')

        self.slider_2 = QSlider(Qt.Orientation.Vertical, self)
        self.slider_2.setGeometry(830, 60, 30, 260)
        self.slider_2.setRange(0, 200)
        self.slider_2.setValue(0)

        self.temp_2_label = QLabel('T2:', self)
        self.temp_2_label.setGeometry(620, 335, 40, 30)

        self.temp_2_output = QDoubleSpinBox(self)
        self.temp_2_output.setGeometry(660, 335, 140, 30)
        self.temp_2_output.setRange(0, 200)
        self.temp_2_output.setDecimals(3)
        self.temp_2_output.setSuffix(' °C')
        self.temp_2_output.setValue(0)
        self.temp_2_output.setReadOnly(True)
        self.temp_2_output.setObjectName('output')


if __name__ == '__main__':
    app = QApplication()
    window = HeatTransfer()
    window.show()
    app.exec()