import sys
import hashlib
from db_management import Db
from baseWindow import BaseWindow
from PyQt6.QtWidgets import QApplication, QMainWindow, QPushButton, QWidget, \
    QGridLayout, QLabel, QLineEdit


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.user_role = None
        self.baseWindow = None
        self.myDataBase = Db()
        self.setWindowTitle("My App")
        main_widget = QWidget()
        self.setCentralWidget(main_widget)
        layout = QGridLayout()
        main_widget.setLayout(layout)
        layout.addWidget(QLabel("Логин"), 0, 0)
        layout.addWidget(QLabel("Пароль"), 1, 0)
        self.login_entry = QLineEdit()
        self.pass_entry = QLineEdit()
        layout.addWidget(self.login_entry, 0, 1)
        layout.addWidget(self.pass_entry, 1, 1)
        self.login_btn = QPushButton("Вход")
        self.login_btn.clicked.connect(self.login_handler)
        self.guest_btn = QPushButton("Я гость 8-(")
        self.guest_btn.clicked.connect(self.guest_login)
        layout.addWidget(self.login_btn, 2, 0, 1, 2)
        layout.addWidget(self.guest_btn, 3, 0, 1, 2)

    def login_handler(self):
        user_login_input = self.login_entry.text().strip()
        sql = "SELECT password, role FROM users WHERE login=%s"
        self.myDataBase.cur.execute(sql, (user_login_input,))
        ans = self.myDataBase.cur.fetchone()

        self.user_role = ans[1]
        user_password = ans[0]

        m = hashlib.sha256()
        t = self.pass_entry.text().strip()
        m.update(t.encode())
        user_input_password_hash = m.hexdigest()
        print(user_input_password_hash)

        if user_password == user_input_password_hash:
            if self.baseWindow is None:
                self.baseWindow = BaseWindow(int(self.user_role))
                self.baseWindow.show()
            else:
                self.baseWindow.close()
                self.baseWindow = None


    def guest_login(self):
        if self.baseWindow is None:
            self.baseWindow = BaseWindow(1)
            self.baseWindow.show()
        else:
            self.baseWindow.close()
            self.baseWindow = None


app = QApplication(sys.argv)

window = MainWindow()
window.show()

app.exec()
