from PySide6.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QLabel, 
                             QLineEdit, QPushButton, QFrame, QSizePolicy, QMessageBox)
from PySide6.QtCore import Qt, Signal, Slot
from PySide6.QtGui import QFont, QPalette, QColor, QLinearGradient, QBrush, QPixmap

class LoginWindow(QWidget):
    authenticated = Signal(bool)

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Smart Surveillance System - Security Login")
        self.showMaximized() # Required by UI_Rules
        self.setStyleSheet("""
            QWidget { 
                background-color: #f7f9fa; 
                color: #333; 
                font-family: 'Inter', 'Segoe UI', sans-serif; 
            }
            
            QFrame#Header {
                background-color: #ffffff;
                border-bottom: 2px solid #005691;
            }
            
            QFrame#BlueBar {
                background-color: #0072bc;
                min-height: 40px;
            }
            
            QLabel#LogoLabel {
                border: none;
            }
            
            QLabel#LoginHeader {
                font-size: 24px;
                font-weight: bold;
                color: #003366;
                margin-bottom: 15px;
            }
            
            QLineEdit { 
                background-color: #fff; 
                border: 1px solid #ccc; 
                border-radius: 4px; 
                padding: 12px; 
                font-size: 14px; 
                color: #333; 
            }
            
            QLineEdit:focus { 
                border: 1px solid #0072bc; 
            }
            
            QPushButton#LoginBtn { 
                background-color: #f7941d; 
                color: #fff; 
                font-weight: bold; 
                padding: 12px; 
                border-radius: 4px; 
                font-size: 16px; 
                border: none;
            }
            
            QPushButton#LoginBtn:hover { 
                background-color: #e88512; 
            }
            
            QFrame#LoginCard {
                background-color: #ffffff;
                border: 1px solid #ddd;
                border-radius: 8px;
            }
            
            QLabel#Footer {
                color: #ffffff;
                font-size: 11px;
                background-color: #003366;
                padding: 10px;
            }
        """)

        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)
        
        # 1. HEADER SECTION (White with logos)
        self.header = QFrame()
        self.header.setObjectName("Header")
        self.header.setFixedHeight(100)
        h_layout = QHBoxLayout(self.header)
        h_layout.setContentsMargins(50, 0, 50, 0)
        
        # India Gov / Project Logo
        self.proj_logo = QLabel()
        self.proj_logo.setPixmap(QPixmap("dashboard/assets/gov_logo.png").scaledToHeight(60, Qt.SmoothTransformation))
        h_layout.addWidget(self.proj_logo)
        
        h_layout.addStretch()
        
        # MeitY Logo
        self.meity_logo = QLabel()
        self.meity_logo.setPixmap(QPixmap("dashboard/assets/meity_logo.png").scaledToHeight(50, Qt.SmoothTransformation))
        h_layout.addWidget(self.meity_logo)
        
        main_layout.addWidget(self.header)
        
        # 2. BLUE BAR
        self.blue_bar = QFrame()
        self.blue_bar.setObjectName("BlueBar")
        main_layout.addWidget(self.blue_bar)
        
        # 3. BODY SECTION (Centered Login Card)
        body = QWidget()
        body_layout = QVBoxLayout(body)
        body_layout.setAlignment(Qt.AlignCenter)
        
        login_card = QFrame()
        login_card.setObjectName("LoginCard")
        login_card.setFixedWidth(450)
        c_layout = QVBoxLayout(login_card)
        c_layout.setContentsMargins(40, 40, 40, 40)
        c_layout.setSpacing(15)
        
        login_header = QLabel("SYSTEM LOGIN")
        login_header.setObjectName("LoginHeader")
        login_header.setAlignment(Qt.AlignCenter)
        
        self.user_input = QLineEdit()
        self.user_input.setPlaceholderText("Official Username")
        self.user_input.setText("admin")
        
        self.pass_input = QLineEdit()
        self.pass_input.setPlaceholderText("Password")
        self.pass_input.setEchoMode(QLineEdit.Password)
        self.pass_input.setText("admin")
        
        self.btn_login = QPushButton("LOGIN TO PROTECTED AREA")
        self.btn_login.setObjectName("LoginBtn")
        self.btn_login.clicked.connect(self._handle_login)
        self.btn_login.setCursor(Qt.PointingHandCursor)
        
        c_layout.addWidget(login_header)
        c_layout.addWidget(self.user_input)
        c_layout.addWidget(self.pass_input)
        c_layout.addWidget(self.btn_login)
        
        body_layout.addWidget(login_card)
        main_layout.addWidget(body, stretch=1)
        
        # 4. FOOTER
        self.footer = QLabel("Ministry of Electronics & Information Technology | Government of India | © 2024 Digital Surveillance Mission")
        self.footer.setObjectName("Footer")
        self.footer.setAlignment(Qt.AlignCenter)
        main_layout.addWidget(self.footer)

    def _handle_login(self):
        user = self.user_input.text().strip()
        pwd = self.pass_input.text().strip()
        
        if user == "admin" and pwd == "admin":
            print("Login successful")
            self.authenticated.emit(True)
        else:
            QMessageBox.warning(self, "Access Denied", "Invalid administrative credentials. Please try again.")

if __name__ == "__main__":
    from PySide6.QtWidgets import QApplication
    import sys
    app = QApplication(sys.argv)
    window = LoginWindow()
    window.show()
    sys.exit(app.exec())
