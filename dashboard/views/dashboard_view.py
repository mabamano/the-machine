from PySide6.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QLabel, 
                             QFrame, QScrollArea, QSizePolicy)
from PySide6.QtGui import QPixmap, QFont
from PySide6.QtCore import Qt, Signal, Slot, QSize
from ..widgets.video_player import VideoPlayer, StreamContainer
from ..widgets.alert_card import AlertCard

class DashboardView(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.layout = QVBoxLayout(self)
        self.layout.setContentsMargins(0, 0, 0, 0)
        self.layout.setSpacing(0)
        
        self.setStyleSheet("background-color: #ffffff; color: #333;")
        
        # 1. HERO SECTION (Dynamic Widget)
        self.hero_widget = QFrame()
        self.hero_widget.setFixedHeight(280)
        self.hero_widget.setObjectName("HeroWidget")
        self.hero_widget.setStyleSheet("""
            QFrame#HeroWidget {
                background-color: #003366;
                border-bottom: 5px solid #0072bc;
            }
        """)
        
        hero_layout = QVBoxLayout(self.hero_widget)
        hero_layout.setContentsMargins(60, 0, 60, 0)
        
        # Background Pattern / Image (Layered)
        self.hero_bg = QLabel(self.hero_widget)
        self.hero_bg.setPixmap(QPixmap("dashboard/assets/hero_banner.png").scaledToWidth(1600, Qt.SmoothTransformation))
        self.hero_bg.setFixedSize(2000, 280)
        self.hero_bg.move(0, 0)
        self.hero_bg.setStyleSheet("opacity: 0.3;") # Dimmed for text readability
        self.hero_bg.lower()
        
        # mission Title Overlay
        self.hero_title = QLabel("MISSION OBJECTIVE: PREVENTIVE DIGITAL SURVEILLANCE")
        self.hero_title.setStyleSheet("color: #ffffff; font-size: 28px; font-weight: bold; background: transparent;")
        
        self.hero_motto = QLabel("Secure Tomorrow, Today | AI-Driven Public Safety Infrastructure")
        self.hero_motto.setStyleSheet("color: #00ccff; font-size: 14px; font-weight: 500; background: transparent;")
        
        hero_layout.addStretch()
        hero_layout.addWidget(self.hero_title)
        hero_layout.addWidget(self.hero_motto)
        hero_layout.addSpacing(40)
        
        # Status Badge (Top Right of Hero)
        self.status_badge = QLabel("SYSTEM STATUS: OPERATIONAL", self.hero_widget)
        self.status_badge.setAlignment(Qt.AlignCenter)
        self.status_badge.setFixedSize(220, 35)
        self.status_badge.setStyleSheet("""
            background-color: #008000; 
            color: white; 
            font-weight: bold; 
            border-radius: 17px; 
            border: 2px solid #00ff00;
        """)
        self.status_badge.move(1100, 30)
        
        self.layout.addWidget(self.hero_widget)
        
        # 2. MAIN CONTENT AREA (3 Columns)
        content_wrapper = QWidget()
        content_layout = QHBoxLayout(content_wrapper)
        content_layout.setContentsMargins(40, 30, 40, 30)
        content_layout.setSpacing(30)
        
        # COLUMN 1: LIVE FEED HIGHLIGHTS
        col1 = QVBoxLayout()
        c1_title = QLabel("LIVE FEED HIGHLIGHTS")
        c1_title.setStyleSheet("font-weight: bold; color: #0072bc; border-bottom: 2px solid #0072bc; padding-bottom: 5px;")
        col1.addWidget(c1_title)
        
        self.live_preview = StreamContainer("CENTRAL FEED")
        self.live_preview.setFixedHeight(350)
        col1.addWidget(self.live_preview)
        col1.addStretch()
        
        # COLUMN 2: SYSTEM INSIGHTS
        col2 = QVBoxLayout()
        c2_title = QLabel("SYSTEM INSIGHTS")
        c2_title.setStyleSheet("font-weight: bold; color: #0072bc; border-bottom: 2px solid #0072bc; padding-bottom: 5px;")
        col2.addWidget(c2_title)
        
        self.stat_list_container = QFrame()
        self.stat_list_container.setStyleSheet("background-color: #f7f9fa; border: 1px solid #eee; border-radius: 4px;")
        sl_layout = QVBoxLayout(self.stat_list_container)
        
        self.cameras_box = self._create_stat_item("Active Cameras", "0", "#0072bc")
        self.alerts_box = self._create_stat_item("Security Alerts", "0", "#ff5555")
        self.people_box = self._create_stat_item("People Detected", "0", "#2196f3")
        
        sl_layout.addWidget(self.cameras_box)
        sl_layout.addWidget(self.alerts_box)
        sl_layout.addWidget(self.people_box)
        sl_layout.addStretch()
        
        col2.addWidget(self.stat_list_container)
        col2.addStretch()
        
        # COLUMN 3: RECENT SECURITY INCIDENTS
        col3 = QVBoxLayout()
        c3_title = QLabel("RECENT INCIDENTS")
        c3_title.setStyleSheet("font-weight: bold; color: #0072bc; border-bottom: 2px solid #0072bc; padding-bottom: 5px;")
        col3.addWidget(c3_title)
        
        self.scroll_area = QScrollArea()
        self.scroll_area.setWidgetResizable(True)
        self.scroll_area.setStyleSheet("background: #fff; border: 1px solid #eee; border-radius: 4px;")
        self.scroll_content = QWidget()
        self.scroll_content.setStyleSheet("background-color: #ffffff;")
        self.scroll_layout = QVBoxLayout(self.scroll_content)
        self.scroll_layout.setAlignment(Qt.AlignTop)
        self.scroll_area.setWidget(self.scroll_content)
        
        col3.addWidget(self.scroll_area)
        
        content_layout.addLayout(col1, stretch=1)
        content_layout.addLayout(col2, stretch=1)
        content_layout.addLayout(col3, stretch=1)
        
        self.layout.addWidget(content_wrapper)

    def _create_stat_item(self, label, value, color):
        item = QFrame()
        item.setStyleSheet(f"border-bottom: 1px solid #eee; padding: 10px;")
        layout = QHBoxLayout(item)
        
        l_label = QLabel(label)
        l_label.setStyleSheet("font-size: 14px; color: #666;")
        
        v_label = QLabel(value)
        v_label.setStyleSheet(f"font-size: 20px; font-weight: bold; color: {color};")
        
        layout.addWidget(l_label)
        layout.addStretch()
        layout.addWidget(v_label)
        return item

    def add_alert(self, alert_type, message, severity="High"):
        card = AlertCard(alert_type, message, severity=severity)
        self.scroll_layout.insertWidget(0, card)
        
        # Limit alert history to 50 for performance
        if self.scroll_layout.count() > 50:
            last_item = self.scroll_layout.takeAt(self.scroll_layout.count() - 1)
            if last_item.widget():
                last_item.widget().deleteLater()
        
        # Update alert count (Simulated increment)
        current = int(self.alerts_box.findChildren(QLabel)[0].text())
        self.alerts_box.findChildren(QLabel)[0].setText(str(current + 1))

    def update_frame(self, frame):
        self.live_preview.player.update_frame(frame)
        
    def update_stats(self, cam_count, p_count):
        self.cameras_box.findChildren(QLabel)[0].setText(str(cam_count))
        self.people_box.findChildren(QLabel)[0].setText(str(p_count))

if __name__ == "__main__":
    from PySide6.QtWidgets import QApplication
    import sys
    app = QApplication(sys.argv)
    window = DashboardView()
    window.show()
    sys.exit(app.exec())
