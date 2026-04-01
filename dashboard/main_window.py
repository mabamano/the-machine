from PySide6.QtWidgets import (QMainWindow, QWidget, QHBoxLayout, QVBoxLayout, 
                             QStackedWidget, QLabel, QPushButton, QFrame, QSizePolicy)
from PySide6.QtGui import QFont, QPixmap, QIcon
from PySide6.QtCore import Qt, Signal, Slot, QSize
from .views.dashboard_view import DashboardView
from .views.cameras_view import CamerasView
from .views.find_view import FindView
from .views.anomalies_view import AnomaliesView

class MainWindow(QMainWindow):
    logout_requested = Signal()

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Digital Surveillance Mission | Government of India")
        self.resize(1400, 900)
        self.setStyleSheet("""
            QMainWindow {
                background-color: #ffffff;
            }
            QWidget#CentralWidget {
                background-color: #ffffff;
            }
            QFrame#TopHeader {
                background-color: #ffffff;
                border-top: 3px solid #f7941d; /* Saffron top */
                border-bottom: 2px solid #ddd;
            }
            QLabel#MissionTitle {
                color: #003366;
                font-size: 18px;
                font-weight: bold;
            }
            QLabel#MissionSubtitle {
                color: #666;
                font-size: 11px;
                font-weight: bold;
                letter-spacing: 1px;
            }
            QLabel#MissionClock {
                color: #0072bc;
                font-family: 'Consolas', monospace;
                font-size: 16px;
                font-weight: bold;
            }
            QFrame#NavBar {
                background-color: #0072bc;
                min-height: 50px;
            }
            QPushButton.NavBtn {
                background-color: transparent;
                color: #ffffff;
                font-weight: bold;
                font-size: 14px;
                border: none;
                padding: 0 20px;
                height: 50px;
            }
            QPushButton.NavBtn:hover {
                background-color: #005691;
            }
            QPushButton.NavBtn:checked {
                background-color: #003d66;
                border-bottom: 3px solid #f7941d;
            }
            QFrame#FooterBar {
                background-color: #003366;
                color: #ffffff;
                min-height: 40px;
            }
        """)
        
        self.central_widget = QWidget()
        self.central_widget.setObjectName("CentralWidget")
        self.setCentralWidget(self.central_widget)
        self.main_layout = QVBoxLayout(self.central_widget)
        self.main_layout.setContentsMargins(0, 0, 0, 0)
        self.main_layout.setSpacing(0)
        
        # 1. TOP HEADER (White section with Logos)
        self.top_header = QFrame()
        self.top_header.setObjectName("TopHeader")
        self.top_header.setFixedHeight(95)
        h_layout = QHBoxLayout(self.top_header)
        h_layout.setContentsMargins(40, 0, 40, 0)
        
        # MeitY Logo (Left)
        meity_logo = QLabel()
        meity_logo.setPixmap(QPixmap("dashboard/assets/meity_logo.png").scaledToHeight(50, Qt.SmoothTransformation))
        h_layout.addWidget(meity_logo)
        
        h_layout.addStretch()
        
        # 2. CENTRAL TITLE (Dual Language)
        self.center_title_container = QWidget()
        cv_layout = QVBoxLayout(self.center_title_container)
        cv_layout.setContentsMargins(0, 0, 0, 0)
        cv_layout.setSpacing(0)
        cv_layout.setAlignment(Qt.AlignCenter)
        
        self.title_label = QLabel("डिजिटल निगरानी मिशन | DIGITAL SURVEILLANCE MISSION")
        self.title_label.setObjectName("MissionTitle")
        self.title_label.setAlignment(Qt.AlignCenter)
        
        self.subtitle_label = QLabel("GOVERNMENT OF INDIA • MINISTRY OF ELECTRONICS & IT")
        self.subtitle_label.setObjectName("MissionSubtitle")
        self.subtitle_label.setAlignment(Qt.AlignCenter)
        
        cv_layout.addWidget(self.title_label)
        cv_layout.addWidget(self.subtitle_label)
        h_layout.addWidget(self.center_title_container)
        
        h_layout.addStretch()
        
        # 3. MISSION CLOCK & LOGO (Right)
        self.right_info = QWidget()
        rv_layout = QVBoxLayout(self.right_info)
        rv_layout.setContentsMargins(0, 0, 0, 0)
        rv_layout.setSpacing(2)
        rv_layout.setAlignment(Qt.AlignRight | Qt.AlignVCenter)
        
        self.clock_label = QLabel("MISSION TIME: 00:00:00")
        self.clock_label.setObjectName("MissionClock")
        
        # Start a real-time clock timer
        from PySide6.QtCore import QTimer, QDateTime
        self.timer = QTimer(self)
        self.timer.timeout.connect(self._update_clock)
        self.timer.start(1000)
        
        rv_layout.addWidget(self.clock_label)
        h_layout.addWidget(self.right_info)
        
        # Project Logo (Extreme Right)
        proj_logo = QLabel()
        proj_logo.setPixmap(QPixmap("dashboard/assets/gov_logo.png").scaledToHeight(60, Qt.SmoothTransformation))
        h_layout.addWidget(proj_logo)
        
        self.main_layout.addWidget(self.top_header)
        
        # 2. NAV BAR (Blue Bar)
        self.nav_bar = QFrame()
        self.nav_bar.setObjectName("NavBar")
        n_layout = QHBoxLayout(self.nav_bar)
        n_layout.setContentsMargins(40, 0, 40, 0)
        n_layout.setSpacing(0)
        
        self.nav_group = []
        nav_items = ["HOME", "LIVE FEEDS", "PERSON SEARCH", "ANOMALIES"]
        for i, text in enumerate(nav_items):
            btn = QPushButton(text)
            btn.setCheckable(True)
            btn.setProperty("class", "NavBtn")
            btn.setCursor(Qt.PointingHandCursor)
            btn.clicked.connect(lambda checked=False, idx=i: self._switch_view(idx))
            n_layout.addWidget(btn)
            self.nav_group.append(btn)
            
        n_layout.addStretch()
        
        # Logout button in Nav Bar
        self.btn_logout = QPushButton("LOGOUT")
        self.btn_logout.setProperty("class", "NavBtn")
        self.btn_logout.setStyleSheet("color: #ffccbc;") # Slightly different color for logout
        self.btn_logout.clicked.connect(self.logout_requested.emit)
        n_layout.addWidget(self.btn_logout)
        
        self.main_layout.addWidget(self.nav_bar)
        
        # Stacked Views
        self.stack = QStackedWidget()
        self.view_dashboard = DashboardView()
        self.view_cameras = CamerasView()
        self.view_find = FindView()
        self.view_anomalies = AnomaliesView()
        
        self.stack.addWidget(self.view_dashboard)
        self.stack.addWidget(self.view_cameras)
        self.stack.addWidget(self.view_find)
        self.stack.addWidget(self.view_anomalies)
        
        self.main_layout.addWidget(self.stack, stretch=1)
        
        # 4. FOOTER
        self.footer = QFrame()
        self.footer.setObjectName("FooterBar")
        f_layout = QHBoxLayout(self.footer)
        f_layout.setContentsMargins(40, 0, 40, 0)
        
        f_text = QLabel("Ministry of Electronics & Information Technology (MeitY) | Government of India | Support: admin@the-machine.gov.in")
        f_text.setStyleSheet("font-size: 12px;")
        f_layout.addWidget(f_text)
        
        f_layout.addStretch()
        f_layout.addWidget(QLabel("v2.4.0 Authorized Access Only"))
        
        self.main_layout.addWidget(self.footer)
        
    def _update_clock(self):
        from PySide6.QtCore import QDateTime
        self.clock_label.setText(f"MISSION TIME: {QDateTime.currentDateTime().toString('HH:mm:ss')}")

    def _switch_view(self, index):
        self.stack.setCurrentIndex(index)
        # Update nav buttons
        for i, btn in enumerate(self.nav_group):
            btn.setChecked(i == index)

if __name__ == "__main__":
    from PySide6.QtWidgets import QApplication
    import sys
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())
