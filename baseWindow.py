from PyQt6.QtWidgets import (QApplication,
                             QMainWindow, QPushButton,
                             QLabel, QVBoxLayout, QWidget)


class BaseWindow(QWidget):
    def __init__(self, _role):
        super().__init__()

        if _role == 1:
            role_text = "Гость"
        if _role == 2:
            role_text = "Клиент"
        if _role == 3:
            role_text = "Менеджер"
        if _role == 4:
            role_text = "Админ"

        layout = QVBoxLayout()
        self.label = QLabel("Основное окно")
        layout.addWidget(self.label)
        self.role_label = QLabel(role_text)
        layout.addWidget(self.role_label)
        self.setLayout(layout)
