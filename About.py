# About.py - About window with picture and GitHub link
from PySide6.QtWidgets import QApplication, QWidget, QLabel
from PySide6.QtGui import QPixmap
from PySide6.QtCore import Qt


class AboutWindow(QWidget):

    def __init__(self):
        super().__init__()
        self.initUI()

    def initUI(self):
        self.setWindowTitle('About - Heat Transfer Simulator')
        self.setGeometry(250, 150, 380, 650)
        self.setObjectName('about_window')

        self.project_title = QLabel('Heat Transfer Simulator', self)
        self.project_title.setGeometry(20, 20, 340, 35)
        self.project_title.setObjectName('about_title')
        self.project_title.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.course_label = QLabel('Practical Programming · Dr. Tal Alon', self)
        self.course_label.setGeometry(20, 55, 340, 22)
        self.course_label.setObjectName('about_course')
        self.course_label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.my_name = QLabel('Yoav Grunstein', self)
        self.my_name.setGeometry(20, 95, 340, 40)
        self.my_name.setObjectName('about_name')
        self.my_name.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.my_email = QLabel('📧 yoav10g@gmail.com', self)
        self.my_email.setGeometry(20, 145, 340, 25)
        self.my_email.setObjectName('about_email')
        self.my_email.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.linkedin_label = QLabel('<a href="https://www.linkedin.com/in/yoav-grunstein-095666270/" style="color: #f39c12; text-decoration: none;">🔗 My LinkedIn Profile</a>', self)
        self.linkedin_label.setGeometry(20, 175, 340, 25)
        self.linkedin_label.setOpenExternalLinks(True)
        self.linkedin_label.setObjectName('about_link')
        self.linkedin_label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.github_label = QLabel('<a href="https://github.com/YoaviGreen/EXE5-heat-transfer" style="color: #f39c12; text-decoration: none;">💻 Source code on GitHub</a>', self)
        self.github_label.setGeometry(20, 205, 340, 25)
        self.github_label.setOpenExternalLinks(True)
        self.github_label.setObjectName('about_link')
        self.github_label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.my_picture = QLabel(self)
        self.my_picture.setGeometry(50, 245, 280, 380)
        self.my_picture.setObjectName('about_picture')

        image = QPixmap("harry kane ballon d'or.jpg").scaled(264, 364)
        self.my_picture.setPixmap(image)
        self.my_picture.setAlignment(Qt.AlignmentFlag.AlignCenter)


if __name__ == '__main__':
    app = QApplication()
    with open('style.qss', 'r') as f:
        app.setStyleSheet(f.read())
    window = AboutWindow()
    window.show()
    app.exec()