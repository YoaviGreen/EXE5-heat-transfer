# Main.py - main window of the heat transfer simulator
from PySide6.QtWidgets import QApplication, QWidget, QLabel, QSlider, QDoubleSpinBox, QPushButton, QComboBox
from PySide6.QtCore import Qt, QTimer
from Body import Body
from About import AboutWindow
from Graph import GraphWindow


class HeatTransfer(QWidget):
    def __init__(self):
        super().__init__()
        # add other window variables here
        self.about_window = AboutWindow()
        self.graph_window = GraphWindow(self)

        # initialize the timer and placeholder bodies
        self.physical_body_1 = Body(1, 1, 0)
        self.physical_body_2 = Body(1, 1, 0)

        # add other needed variables
        self.current_time = 0
        self.history_time = []
        self.history_temp_1body = []
        self.history_temp_2body = []

        self.materials = {
            'Custom': None,
            'Water': 4186,
            'Aluminum': 900,
            'Iron': 450,
            'Copper': 385,
        }

        self.timer = QTimer(self)
        self.timer.timeout.connect(self.timer_method)

        self.setupUI()

    def setupUI(self):
        self.setWindowTitle('Heat Transfer Simulator')
        self.setGeometry(200, 100, 900, 570)

        self.slider_1_label = QLabel('Set T1', self)
        self.slider_1_label.setGeometry(20, 25, 70, 25)
        self.slider_1_label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.slider_1 = QSlider(Qt.Orientation.Vertical, self)
        self.slider_1.setGeometry(40, 60, 30, 260)
        self.slider_1.setRange(0, 200)
        self.slider_1.setValue(200)
        self.slider_1.valueChanged.connect(self.left_temperature_changed)

        self.body_1 = QLabel('1', self)
        self.body_1.setGeometry(100, 60, 180, 260)
        self.body_1.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.temp_1_label = QLabel('T1:', self)
        self.temp_1_label.setGeometry(15, 335, 85, 30)

        self.temp_1_output = QDoubleSpinBox(self)
        self.temp_1_output.setGeometry(100, 335, 180, 30)
        self.temp_1_output.setRange(0, 200)
        self.temp_1_output.setDecimals(3)
        self.temp_1_output.setSuffix(' °C')
        self.temp_1_output.setValue(200)
        self.temp_1_output.setReadOnly(True)
        self.temp_1_output.setObjectName('output')

        self.body_2 = QLabel('2', self)
        self.body_2.setGeometry(620, 60, 180, 260)
        self.body_2.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.slider_2_label = QLabel('Set T2', self)
        self.slider_2_label.setGeometry(810, 25, 70, 25)
        self.slider_2_label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.slider_2 = QSlider(Qt.Orientation.Vertical, self)
        self.slider_2.setGeometry(830, 60, 30, 260)
        self.slider_2.setRange(0, 200)
        self.slider_2.setValue(0)
        self.slider_2.valueChanged.connect(self.right_temperature_changed)

        self.temp_2_label = QLabel('T2:', self)
        self.temp_2_label.setGeometry(535, 335, 85, 30)

        self.temp_2_output = QDoubleSpinBox(self)
        self.temp_2_output.setGeometry(620, 335, 180, 30)
        self.temp_2_output.setRange(0, 200)
        self.temp_2_output.setDecimals(3)
        self.temp_2_output.setSuffix(' °C')
        self.temp_2_output.setValue(0)
        self.temp_2_output.setReadOnly(True)
        self.temp_2_output.setObjectName('output')

        self.mass_1_label = QLabel('Mass 1:', self)
        self.mass_1_label.setGeometry(15, 380, 85, 30)

        self.mass_1_input = QDoubleSpinBox(self)
        self.mass_1_input.setGeometry(100, 380, 180, 30)
        self.mass_1_input.setRange(0.01, 1000)
        self.mass_1_input.setValue(10)
        self.mass_1_input.setSuffix(' kg')

        self.c_1_label = QLabel('Heat cap. 1:', self)
        self.c_1_label.setGeometry(15, 420, 85, 30)

        self.c_1_input = QDoubleSpinBox(self)
        self.c_1_input.setGeometry(100, 420, 180, 30)
        self.c_1_input.setRange(0.01, 10000)
        self.c_1_input.setValue(1)
        self.c_1_input.setSuffix(' J/kg°C')
        self.c_1_input.editingFinished.connect(self.c_1_edited)

        self.material_1_label = QLabel('Material 1:', self)
        self.material_1_label.setGeometry(15, 460, 85, 30)

        self.material_1_combo = QComboBox(self)
        self.material_1_combo.setGeometry(100, 460, 180, 30)
        for material in self.materials:
            self.material_1_combo.addItem(material)
        self.material_1_combo.currentTextChanged.connect(self.material_1_changed)

        self.mass_2_label = QLabel('Mass 2:', self)
        self.mass_2_label.setGeometry(535, 380, 85, 30)

        self.mass_2_input = QDoubleSpinBox(self)
        self.mass_2_input.setGeometry(620, 380, 180, 30)
        self.mass_2_input.setRange(0.01, 1000)
        self.mass_2_input.setValue(10)
        self.mass_2_input.setSuffix(' kg')

        self.c_2_label = QLabel('Heat cap. 2:', self)
        self.c_2_label.setGeometry(535, 420, 85, 30)

        self.c_2_input = QDoubleSpinBox(self)
        self.c_2_input.setGeometry(620, 420, 180, 30)
        self.c_2_input.setRange(0.01, 10000)
        self.c_2_input.setValue(1)
        self.c_2_input.setSuffix(' J/kg°C')
        self.c_2_input.editingFinished.connect(self.c_2_edited)

        self.material_2_label = QLabel('Material 2:', self)
        self.material_2_label.setGeometry(535, 460, 85, 30)

        self.material_2_combo = QComboBox(self)
        self.material_2_combo.setGeometry(620, 460, 180, 30)
        for material in self.materials:
            self.material_2_combo.addItem(material)
        self.material_2_combo.currentTextChanged.connect(self.material_2_changed)

        self.heater_1_label = QLabel('Heater 1:', self)
        self.heater_1_label.setGeometry(15, 500, 85, 30)

        self.heater_1_input = QDoubleSpinBox(self)
        self.heater_1_input.setGeometry(100, 500, 180, 30)
        self.heater_1_input.setRange(0, 10000)
        self.heater_1_input.setValue(0)
        self.heater_1_input.setSuffix(' W')

        self.heater_2_label = QLabel('Heater 2:', self)
        self.heater_2_label.setGeometry(535, 500, 85, 30)

        self.heater_2_input = QDoubleSpinBox(self)
        self.heater_2_input.setGeometry(620, 500, 180, 30)
        self.heater_2_input.setRange(0, 10000)
        self.heater_2_input.setValue(0)
        self.heater_2_input.setSuffix(' W')

        self.sigma_label = QLabel('Conductivity σ:', self)
        self.sigma_label.setGeometry(300, 70, 110, 30)

        self.sigma_input = QDoubleSpinBox(self)
        self.sigma_input.setGeometry(410, 70, 190, 30)
        self.sigma_input.setRange(0.01, 10000)
        self.sigma_input.setValue(1)
        self.sigma_input.setSuffix(' W/°C')

        self.dt_label = QLabel('Time step Δt:', self)
        self.dt_label.setGeometry(300, 115, 110, 30)

        self.dt_input = QDoubleSpinBox(self)
        self.dt_input.setGeometry(410, 115, 190, 30)
        self.dt_input.setDecimals(3)
        self.dt_input.setSingleStep(0.01)
        self.dt_input.setRange(0.001, 1)
        self.dt_input.setValue(0.01)
        self.dt_input.setSuffix(' s')

        self.start_button = QPushButton('Start', self)
        self.start_button.setGeometry(330, 170, 240, 50)
        self.start_button.setCheckable(True)
        self.start_button.setObjectName('start_button')
        self.start_button.clicked.connect(self.start_stop_button_method)

        self.graph_button = QPushButton('Graph', self)
        self.graph_button.setGeometry(315, 240, 82, 40)
        self.graph_button.clicked.connect(self.show_graph_window)

        self.about_button = QPushButton('About', self)
        self.about_button.setGeometry(503, 240, 82, 40)
        self.about_button.clicked.connect(self.show_about_window)

        self.status_label = QLabel('', self)
        self.status_label.setGeometry(300, 290, 300, 40)
        self.status_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.status_label.setWordWrap(True)
        self.status_label.setObjectName('status_label')

        self.reset_button = QPushButton('Reset', self)
        self.reset_button.setGeometry(409, 240, 82, 40)
        self.reset_button.clicked.connect(self.reset_inputs)

        self.left_temperature_changed()
        self.right_temperature_changed()

    def reset_inputs(self):
        self.slider_1.setValue(200)
        self.slider_2.setValue(0)
        self.left_temperature_changed()
        self.right_temperature_changed()

        self.mass_1_input.setValue(10)
        self.mass_2_input.setValue(10)

        self.material_1_combo.setCurrentText('Custom')
        self.material_2_combo.setCurrentText('Custom')
        self.c_1_input.setValue(1)
        self.c_2_input.setValue(1)

        self.heater_1_input.setValue(0)
        self.heater_2_input.setValue(0)
        self.sigma_input.setValue(1)
        self.dt_input.setValue(0.01)

        self.set_status('')

    def material_1_changed(self, material):
        heat_capacity = self.materials[material]
        if heat_capacity is not None:
            self.c_1_input.setValue(heat_capacity)

    def material_2_changed(self, material):
        heat_capacity = self.materials[material]
        if heat_capacity is not None:
            self.c_2_input.setValue(heat_capacity)

    def c_1_edited(self):
        current_material = self.material_1_combo.currentText()
        if current_material != 'Custom' and self.materials[current_material] != self.c_1_input.value():
            self.material_1_combo.setCurrentText('Custom')

    def c_2_edited(self):
        current_material = self.material_2_combo.currentText()
        if current_material != 'Custom' and self.materials[current_material] != self.c_2_input.value():
            self.material_2_combo.setCurrentText('Custom')

    def set_status(self, message, color='#f39c12'):
        self.status_label.setText(message)
        self.status_label.setStyleSheet(f'color: {color};')

    def set_inputs_enabled(self, enabled):
        self.slider_1.setEnabled(enabled)
        self.slider_2.setEnabled(enabled)
        self.mass_1_input.setEnabled(enabled)
        self.c_1_input.setEnabled(enabled)
        self.material_1_combo.setEnabled(enabled)
        self.mass_2_input.setEnabled(enabled)
        self.c_2_input.setEnabled(enabled)
        self.material_2_combo.setEnabled(enabled)
        self.sigma_input.setEnabled(enabled)
        self.dt_input.setEnabled(enabled)
        self.heater_1_input.setEnabled(enabled)
        self.heater_2_input.setEnabled(enabled)
        self.reset_button.setEnabled(enabled)

    def start_stop_button_method(self):
        if self.start_button.isChecked():
            m1 = self.mass_1_input.value()
            c1 = self.c_1_input.value()
            m2 = self.mass_2_input.value()
            c2 = self.c_2_input.value()
            sigma = self.sigma_input.value()
            dt = self.dt_input.value()

            k = sigma * dt * (1 / (m1 * c1) + 1 / (m2 * c2))
            if k > 1:
                self.start_button.setChecked(False)
                self.set_status(f'Unstable: k = {k:.2f} > 1. Reduce Δt or σ, or increase mass / heat capacity.')
                return

            self.set_status('')

            self.physical_body_1 = Body(m1, c1, self.temp_1_output.value())
            self.physical_body_2 = Body(m2, c2, self.temp_2_output.value())

            self.current_time = 0
            self.history_time = []
            self.history_temp_1body = []
            self.history_temp_2body = []

            self.history_time.append(0)
            self.history_temp_1body.append(self.physical_body_1.temperature)
            self.history_temp_2body.append(self.physical_body_2.temperature)

            self.set_inputs_enabled(False)
            interval_ms = int(dt * 1000)
            self.timer.start(interval_ms)
            self.start_button.setText('Stop')
        else:
            self.timer.stop()
            self.start_button.setText('Start')
            self.set_inputs_enabled(True)

    def timer_method(self):
        # physics steps to calculate the new Q1 and Q2
        sigma = self.sigma_input.value()
        dt = self.dt_input.value()
        heater_1 = self.heater_1_input.value()
        heater_2 = self.heater_2_input.value()
        t1 = self.physical_body_1.temperature
        t2 = self.physical_body_2.temperature

        i1 = sigma * (t2 - t1)
        i2 = sigma * (t1 - t2)

        dq1 = (i1 + heater_1) * dt
        dq2 = (i2 + heater_2) * dt

        # add heat to the bodies using their heat_add method and get the new T1 and T2
        new_t1 = self.physical_body_1.heat_add(dq1)
        new_t2 = self.physical_body_2.heat_add(dq2)

        if new_t1 > 200 or new_t2 > 200:
            self.start_button.setChecked(False)
            self.start_stop_button_method()
            self.set_status('Stopped: a body reached 200 °C', '#e74c3c')
            return

        self.current_time += dt
        self.history_time.append(self.current_time)
        self.history_temp_1body.append(new_t1)
        self.history_temp_2body.append(new_t2)

        # UI update of both the values (slider and number) and colors
        self.slider_1.setValue(int(new_t1))
        self.temp_1_output.setValue(new_t1)
        self.set_body_color(self.body_1, new_t1)

        self.slider_2.setValue(int(new_t2))
        self.temp_2_output.setValue(new_t2)
        self.set_body_color(self.body_2, new_t2)

        if heater_1 == 0 and heater_2 == 0 and new_t1 - new_t2 < 0.0005 and new_t2 - new_t1 < 0.0005:
            self.start_button.setChecked(False)
            self.start_stop_button_method()
            self.set_status(f'Equilibrium reached at {new_t1:.2f} °C', '#2ecc71')

    def set_body_color(self, body, temperature):
        red = int(temperature / 200 * 255)
        body.setStyleSheet(f'background-color: rgb({red}, 0, 0); color: white; border: 2px solid #333; font-size: 40px;')

    def left_temperature_changed(self):
        temperature = self.slider_1.value()
        self.temp_1_output.setValue(temperature)
        self.set_body_color(self.body_1, temperature)

    def right_temperature_changed(self):
        temperature = self.slider_2.value()
        self.temp_2_output.setValue(temperature)
        self.set_body_color(self.body_2, temperature)

    def show_about_window(self):
        self.about_window.show()

    def show_graph_window(self):
        self.graph_window.show()

    def closeEvent(self, event):
        self.graph_window.close()
        self.about_window.close()
        self.timer.stop()


if __name__ == '__main__':
    app = QApplication()
    with open('style.qss', 'r') as f:
        app.setStyleSheet(f.read())
    window = HeatTransfer()
    window.show()
    app.exec()