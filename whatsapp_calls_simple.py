import sys
import os
from datetime import datetime

try:
    from PyQt6.QtWidgets import *
    from PyQt6.QtCore import *
    from PyQt6.QtGui import *
    PYQT_VERSION = 6
except ImportError:
    try:
        from PyQt5.QtWidgets import *
        from PyQt5.QtCore import *
        from PyQt5.QtGui import *
        PYQT_VERSION = 5
    except ImportError:
        print("ERROR: No se encontró PyQt6 ni PyQt5")
        print("Ejecute install_dependencies.bat primero")
        input("Presione Enter para salir...")
        sys.exit(1)

# Datos de ejemplo
sample_calls = [
    {
        "id": "1",
        "date": "2023-12-15",
        "start_time": "17:01",
        "duration": "5:23",
        "contact_name": "Virginia Laura Urieles",
        "phone_number": "+57 300 8601128",
        "call_type": "voice",
        "call_direction": "outgoing",
        "call_status": "missed"
    },
    {
        "id": "2",
        "date": "2023-12-15",
        "start_time": "14:15",
        "duration": "2:45",
        "contact_name": "Juan Pérez",
        "phone_number": "+57 300 1234567",
        "call_type": "video",
        "call_direction": "incoming",
        "call_status": "answered"
    }
]

class CallManager:
    def __init__(self):
        self.calls = sample_calls
        
    def add_call(self, call_data):
        call_data["id"] = str(len(self.calls) + 1)
        self.calls.append(call_data)
        
    def get_calls_by_date(self):
        grouped = {}
        for call in self.calls:
            date_obj = datetime.strptime(call["date"], "%Y-%m-%d")
            today = datetime.now().date()
            call_date = date_obj.date()
            
            if call_date == today:
                date_key = "Hoy"
            elif (today - call_date).days == 1:
                date_key = "Ayer"
            else:
                date_key = date_obj.strftime("%d de %B")
            
            if date_key not in grouped:
                grouped[date_key] = []
            grouped[date_key].append(call)
        
        return list(grouped.items())

class WhatsAppStyles:
    @staticmethod
    def get_styles():
        return """
        QMainWindow { background-color: #f0f2f5; }
        QWidget#header { background-color: #075e54; color: white; }
        QLabel#title { font-size: 20px; font-weight: bold; color: white; padding: 15px; }
        QPushButton#whatsapp_button { 
            background-color: #25d366; color: white; border-radius: 25px; 
            padding: 12px 20px; font-weight: bold; font-size: 16px; 
        }
        QFrame#call_card { 
            background-color: white; padding: 15px; 
            border-bottom: 1px solid #e9edef; 
        }
        QLabel#contact_name { font-size: 16px; font-weight: bold; color: #111b21; }
        QLabel#call_info { font-size: 14px; color: #667781; }
        """

class CallCard(QFrame):
    def __init__(self, call_data):
        super().__init__()
        self.call_data = call_data
        self.setObjectName("call_card")
        self.setup_ui()
        
    def setup_ui(self):
        layout = QHBoxLayout()
        
        # Avatar simple
        avatar = QLabel("👤")
        avatar.setFixedSize(50, 50)
        avatar.setAlignment(Qt.AlignmentFlag.AlignCenter)
        avatar.setStyleSheet("background-color: #25d366; border-radius: 25px; font-size: 20px;")
        layout.addWidget(avatar)
        
        # Info
        info_layout = QVBoxLayout()
        
        name_label = QLabel(self.call_data["contact_name"])
        name_label.setObjectName("contact_name")
        info_layout.addWidget(name_label)
        
        direction = "Saliente" if self.call_data["call_direction"] == "outgoing" else "Entrante"
        status_map = {"answered": "Contestada", "missed": "Sin contestar", "declined": "Rechazada"}
        status = status_map.get(self.call_data["call_status"], "")
        
        if self.call_data["call_status"] == "answered":
            info_text = f"{direction}, {self.call_data['duration']}"
        else:
            info_text = f"{direction}, {status}"
            
        info_label = QLabel(info_text)
        info_label.setObjectName("call_info")
        info_layout.addWidget(info_label)
        
        layout.addLayout(info_layout)
        layout.addStretch()
        
        # Tiempo
        time_label = QLabel(self.call_data["start_time"])
        time_label.setObjectName("call_info")
        layout.addWidget(time_label)
        
        self.setLayout(layout)

class CallListWidget(QWidget):
    def __init__(self, call_manager):
        super().__init__()
        self.call_manager = call_manager
        self.setup_ui()
        
    def setup_ui(self):
        layout = QVBoxLayout()
        layout.setContentsMargins(0, 0, 0, 0)
        
        # Header
        header = QWidget()
        header.setObjectName("header")
        header_layout = QHBoxLayout()
        
        title = QLabel("Llamadas")
        title.setObjectName("title")
        header_layout.addWidget(title)
        header_layout.addStretch()
        
        header.setLayout(header_layout)
        layout.addWidget(header)
        
        # Lista
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setStyleSheet("background-color: white;")
        
        content = QWidget()
        content_layout = QVBoxLayout(content)
        
        grouped_calls = self.call_manager.get_calls_by_date()
        
        for date_key, calls in grouped_calls:
            date_label = QLabel(date_key)
            date_label.setStyleSheet("font-weight: bold; color: #667781; padding: 10px;")
            content_layout.addWidget(date_label)
            
            for call in calls:
                call_card = CallCard(call)
                content_layout.addWidget(call_card)
        
        content_layout.addStretch()
        scroll.setWidget(content)
        layout.addWidget(scroll)
        
        self.setLayout(layout)

class WhatsAppApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.call_manager = CallManager()
        self.setup_ui()
        
    def setup_ui(self):
        self.setWindowTitle("WhatsApp - Llamadas")
        self.setStyleSheet(WhatsAppStyles.get_styles())
        self.resize(400, 700)
        
        call_list = CallListWidget(self.call_manager)
        self.setCentralWidget(call_list)

def main():
    app = QApplication(sys.argv)
    
    try:
        window = WhatsAppApp()
        window.show()
        sys.exit(app.exec())
    except Exception as e:
        QMessageBox.critical(None, "Error", f"Error al iniciar la aplicación:\n{str(e)}")
        sys.exit(1)

if __name__ == "__main__":
    main()
