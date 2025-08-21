import joblib
import os
import time
import sys
import json
import numpy as np
from psutil import virtual_memory, cpu_percent, sensors_battery
from matplotlib import pyplot as plt
from PyQt5.QtGui import QIcon
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QLabel,
    QLineEdit, QPushButton, QWidget,
    QVBoxLayout, QHBoxLayout, QProgressBar,
    QMessageBox, QFileDialog
)

FILE_NAME = "aet_sign_data.json"

class AetherModel:
    def path(self):
        try:
            self.model_path = "aether_ai.joblib"
            self.aet_ai = joblib.load(self.model_path)
        except FileNotFoundError:
            QMessageBox.information(self, "Error", "File not found")
            self.aet_ai = None
        except Exception as e:
            QMessageBox.critical(self, "Error", f"An error occurred: {e}")
            self.aet_ai = None
        return self.aet_ai

    def model_predict(self):
        self.aet = self.path()
        self.data = np.array([self.central, self.memory, self.battery]).reshape(1, -1)
        self.pred = self.aet.predict(self.data)
        return self.pred

class CentralUsage(QWidget):
    def __init__(self):
        super(CentralUsage(), self).__init__()
        self.setWindowTitle("Central Usage")
        self.setGeometry(100, 100, 800, 600)
        self.setToolTip("Central Usage Monitoring")
        try:
            self.setWindowIcon(QIcon())
        except Exception as e:
            print(f"Error setting window icon: {e}")
            pass
        self.initUI()

    def initUI(self):
        layout = QVBoxLayout()

        self.cpu_label = QLabel("CPU Usage", self)
        layout.addWidget(self.cpu_label)

        self.cpu_data = []
        for _ in range(10):
            usage = cpu_percent()
            self.cpu_data.append(usage)
            time.sleep(0.5)

        self.graph_central_usage()

    def graph_central_usage(self):
        plt.figure(figsize=(10, 5))
        plt.plot(self.cpu_data, label='CPU Usage')
        plt.xlabel('Time')
        plt.ylabel('Usage (%)')
        plt.title('CPU Usage Over Time')
        plt.legend()
        plt.grid(True)
        plt.show()

class MemoryUsage(QWidget):
    def __init__(self):
        super(MemoryUsage(), self).__init__()
        self.setWindowTitle("Memory Usage")
        self.setGeometry(100, 100, 800, 600)
        self.setToolTip("Memory Usage Monitoring")
        try:
            self.setWindowIcon(QIcon())
        except Exception as e:
            print(f"Error setting window icon: {e}")
            pass
        self.initUI()

    def initUI(self):
        layout = QVBoxLayout()

        self.memory_label = QLabel("Memory Usage", self)
        layout.addWidget(self.memory_label)

        self.memory_data = []
        for _ in range(10):
            usage = virtual_memory().percent
            self.memory_data.append(usage)
            time.sleep(0.5)

        self.graph_memory_usage()

    def graph_memory_usage(self):
        plt.figure(figsize=(10, 5))
        plt.plot(self.memory_data, label='Memory Usage')
        plt.xlabel('Time')
        plt.ylabel('Usage (%)')
        plt.title('Memory Usage Over Time')
        plt.legend()
        plt.grid(True)
        plt.show()

class AetherMain(QMainWindow):
    def __init__(self):
        super(AetherMain(), self).__init__()
        self.setWindowTitle("Aether AI Application")
        self.setGeometry(100, 100, 800, 600)
        self.setToolTip("Aether AI Application")
        try:
            self.setWindowIcon(QIcon())
        except Exception as e:
            print(f"Error setting window icon: {e}")
            pass
        self.initUI()

    def initUI(self):
        layout = QVBoxLayout()

        self.central = cpu_percent()
        self.memory = virtual_memory().percent
        self.battery = sensors_battery().percent if sensors_battery() else None

        self.cpu_label = QLabel(f"CPU Usage: {self.central}%", self)
        self.memory_label = QLabel(f"Memory Usage: {self.memory}%", self)
        if self.battery is not None:
            self.battery_label = QLabel(f"Battery Usage: {self.battery}%", self)
        else:
            self.battery_label = QLabel("Battery Usage: Not Available", self)

        self.cpu_progress = QProgressBar(self)
        self.cpu_progress.setValue(self.central)
        self.cpu_progress.setRange(0, 100)
        self.cpu_progress.setFormat("CPU Usage: %p%")

        self.memory_progress = QProgressBar(self)
        self.memory_progress.setValue(self.memory)
        self.memory_progress.setRange(0, 100)
        self.memory_progress.setFormat("Memory Usage: %p%")

        if self.battery is not None:
            self.battery_progress = QProgressBar(self)
            self.battery_progress.setValue(self.battery)
            self.battery_progress.setRange(0, 100)
            self.battery_progress.setFormat("Battery Usage: %p%")
        else:
            self.battery_progress = QProgressBar(self)
            self.battery_progress.setValue(0)
            self.battery_progress.setFormat("Battery Usage: Not Available")

        self.cpu_button = QPushButton("CPU Usage", self)
        self.cpu_button.clicked.connect(self.update_central_usage)
        self.cpu_button.setToolTip("Show CPU usage")

        self.memory_button = QPushButton("Memory Usage", self)
        self.memory_button.clicked.connect(self.update_memory_usage)
        self.memory_button.setToolTip("Show Memory usage")

        self.exit_button = QPushButton("Exit", self)
        self.exit_button.clicked.connect(self.closeApp)
        self.exit_button.setToolTip("Exit the application")

        layout.addWidget(self.cpu_label)
        layout.addWidget(self.cpu_progress)
        layout.addWidget(self.memory_label)
        layout.addWidget(self.memory_progress)
        layout.addWidget(self.battery_label)
        layout.addWidget(self.battery_progress)
        layout.addWidget(self.exit_button)
        layout.addWidget(self.cpu_button)
        layout.addWidget(self.memory_button)

    def update_central_usage(self):
        self.central_widget = CentralUsage()
        self.central_widget.show()

    def update_memory_usage(self):
        self.memory_widget = MemoryUsage()
        self.memory_widget.show()

    def closeApp(self):
        reply = QMessageBox.question(self, 'Exit Confirmation',
                                     "Are you sure you want to exit?",
                                     QMessageBox.Yes | QMessageBox.No,
                                     QMessageBox.No)
        if reply == QMessageBox.Yes:
            QApplication.quit()

    def show_warning_event(self):
        pass

class SignIn(QWidget):
    def __init__(self):
        super(SignIn, self).__init__()
        self.setWindowTitle("Sign In")
        self.setGeometry(100, 100, 400, 300)
        self.setToolTip("Sign In to Aether AI Application")
        try:
            self.setWindowIcon(QIcon())
        except Exception as e:
            print(f"Error setting window icon: {e}")
            pass
        self.initUI()

    def initUI(self):
        layout = QVBoxLayout()

        main_label = QLabel("Sign In to Aether AI Application", self)
        layout.addWidget(main_label)

        name_layout = QHBoxLayout()
        name_label = QLabel("Name:", self)
        name_label.setMinimumWidth(100)
        self.name_input = QLineEdit(self)
        self.name_input.setPlaceholderText("Please enter your name and surname")
        name_layout.addWidget(name_label)
        name_layout.addWidget(self.name_input)

        email_layout = QHBoxLayout()
        email_label = QLabel("Email:", self)
        email_label.setMinimumWidth(100)
        self.email_input = QLineEdit(self)
        self.email_input.setPlaceholderText("Please enter your email address")
        email_layout.addWidget(email_label)
        email_layout.addWidget(self.email_input)

        password_layout = QHBoxLayout()
        password_label = QLabel("Password:", self)
        password_label.setMinimumWidth(100)
        self.password_input = QLineEdit(self)
        self.password_input.setEchoMode(QLineEdit.Password)
        self.password_input.setPlaceholderText("Please enter your password")
        password_layout.addWidget(password_label)
        password_layout.addWidget(self.password_input)

        button_layout = QHBoxLayout()
        self.sign_in_button = QPushButton("Sign In", self)
        self.sign_in_button.clicked.connect(self.sign_in)
        button_layout.addWidget(self.sign_in_button)

        layout.addLayout(name_layout)
        layout.addLayout(email_layout)
        layout.addLayout(password_layout)
        layout.addLayout(button_layout)

    def sign_in(self):
        self.is_sign = False

        self.user_data = {
            "name": self.name_input.text(),
            "email": self.email_input.text(),
            "password": self.password_input.text()
        }

        if os.path.exists(FILE_NAME):
            with open(FILE_NAME, "r") as file:
                try:
                    data = json.load(file)
                except json.JSONDecodeError:
                    data = []
        else:
            data = []
        for user in data:
            if (user["name"] == self.user_data["name"] and
                user["email"] == self.user_data["email"] and
                user["password"] == self.user_data["password"]):
                self.is_sign = True
                break
        if self.is_sign:
            QMessageBox.information(self, "Success", "Sign In Successful")
            self.main_window = AetherMain()
            self.main_window.show()
            self.close()
        else:
            QMessageBox.warning(self, "Warning", "Sign In Failed. Please check your credentials.")
            SignUp.__init__()

class SignUp(QWidget):
    def __init__(self):
        super(SignUp, self).__init__()
        self.setWindowTitle("Sign Up")
        self.setGeometry(100, 100, 400, 300)
        self.setToolTip("Sign Up for Aether AI Application")
        try:
            self.setWindowIcon(QIcon())
        except Exception as e:
            print(f"Error setting window icon: {e}")
            pass
        self.initUI()

    def initUI(self):
        layout = QVBoxLayout()

        main_label = QLabel("Sign Up", self)
        layout.addWidget(main_label)

        name_layout = QHBoxLayout()
        name_label = QLabel("Name:", self)
        name_label.setMinimumWidth(100)
        self.name_input = QLineEdit(self)
        self.name_input.setPlaceholderText("Please enter your name and surname")
        name_layout.addWidget(name_label)
        name_layout.addWidget(self.name_input)

        email_layout = QHBoxLayout()
        email_label = QLabel("Email:", self)
        email_label.setMinimumWidth(100)
        self.email_input = QLineEdit(self)
        self.email_input.setPlaceholderText("Please enter your email address")
        email_layout.addWidget(email_label)
        email_layout.addWidget(self.email_input)

        password_layout = QHBoxLayout()
        password_label = QLabel("Password:", self)
        password_label.setMinimumWidth(100)
        self.password_input = QLineEdit(self)
        self.password_input.setEchoMode(QLineEdit.Password)
        self.password_input.setPlaceholderText("Please enter your password")
        password_layout.addWidget(password_label)
        password_layout.addWidget(self.password_input)

        button_layout = QHBoxLayout()
        self.sign_up_button = QPushButton("Sign Up", self)
        self.sign_up_button.setToolTip("Sign Up to Aether AI Application")
        self.sign_up_button.clicked.connect(self.sign_up)
        button_layout.addWidget(self.sign_up_button)

        layout.addLayout(name_layout)
        layout.addLayout(email_layout)
        layout.addLayout(button_layout)

    def sign_up(self):
        if self.check_sign() == True:
            SignIn.sign_in(self)
        else:
            QMessageBox.warning(self, "Warning", "Sign Up Failed")

    def check_sign(self):
        self.is_sign = False
        self.user_data = {
            "name" : self.name_input.text(),
            "email" : self.email_input.text(),
            "password" : self.password_input.text()
        }

        if os.path.exists(FILE_NAME):
            with open(FILE_NAME, "r") as file:
                try:
                    data = json.load(file)
                except json.JSONDecodeError:
                    data = []
        else:
            data = []

        data.append(self.user_data)
        with open(FILE_NAME, "w") as file:
            json.dump(data, file, indent=4)
            self.is_sign = True

        return self.is_sign

class AetherSign(QWidget):
    def __init__(self):
        super(AetherSign, self).__init__()
        self.setWindowTitle("Aether AI Application")
        self.setGeometry(100, 100, 800, 600)
        self.setToolTip("Aether AI Application")
        self.initUI()

    def initUI(self):
        self.widget = QWidget(self)
        self.setCentralWidget(self.widget)

        layout = QVBoxLayout()

        main_label = QLabel("I'd like to welcome you to my AetherAI-App 2.0" ,self.widget)
        desc_label = QLabel("This is a simple application to monitor CPU and RAM usage", self.widget)
        desc_label.setWordWrap(True)
        layout.addWidget(main_label)
        layout.addWidget(desc_label)

        self.sign_in_button = QPushButton("Sign In", self.widget)
        self.sign_in_button.clicked.connect(self.open_sign_in)
        self.sign_up_button = QPushButton("Sign Up", self.widget)
        self.sign_up_button.clicked.connect(self.open_sign_up)

        layout.addWidget(self.sign_in_button)
        layout.addWidget(self.sign_up_button)
        self.widget.setLayout(layout)

    def open_sign_in(self):
        self.sign_in_window = SignIn()
        self.sign_in_window.show()

    def open_sign_up(self):
        self.sign_up_window = SignUp()
        self.sign_up_window.show()

def start_app():
    app = QApplication(sys.argv)
    app.setApplicationName("Aether AI Application")
    app.setOrganizationName("Aether AI")
    app.setOrganizationDomain("aetherai.com")

    main_window = AetherSign()
    main_window.show()

    sys.exit(app.exec_())
