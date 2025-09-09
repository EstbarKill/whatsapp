import sys
import os
from datetime import datetime
from PyQt6.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, 
                            QLabel, QPushButton, QLineEdit, QScrollArea, QFrame, QCheckBox,
                            QDateEdit, QTimeEdit, QComboBox, QStackedWidget, QButtonGroup,
                            QMessageBox)
from PyQt6.QtCore import Qt, QSize, QDate, QTime
from PyQt6.QtGui import QFont, QIcon, QColor, QPalette, QPixmap, QPainter, QPainterPath

# Función para obtener la ruta de recursos (funciona tanto en desarrollo como en .exe)
def resource_path(relative_path):
    try:
        # PyInstaller crea una carpeta temporal y almacena la ruta en _MEIPASS
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.abspath(".")
    return os.path.join(base_path, relative_path)

# Datos de ejemplo para las llamadas de WhatsApp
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
        "call_status": "missed",
        "avatar_path": "assets/default_avatar.png"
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
        "call_status": "answered",
        "avatar_path": "assets/default_avatar.png"
    },
    {
        "id": "3",
        "date": "2023-12-14",
        "start_time": "16:05",
        "duration": "0:45",
        "contact_name": "María González",
        "phone_number": "+57 300 9876543",
        "call_type": "voice",
        "call_direction": "outgoing",
        "call_status": "declined",
        "avatar_path": "assets/default_avatar.png"
    }
]

class WhatsAppCallManager:
    def __init__(self):
        self.calls = sample_calls
        
    def add_call(self, call_data):
        call_data["id"] = str(len(self.calls) + 1)
        self.calls.append(call_data)
        return call_data
    
    def update_call(self, call_id, updated_data):
        for i, call in enumerate(self.calls):
            if call["id"] == call_id:
                self.calls[i] = {**call, **updated_data}
                return self.calls[i]
        return None
    
    def delete_call(self, call_id):
        self.calls = [call for call in self.calls if call["id"] != call_id]
    
    def get_calls_by_date(self):
        grouped_calls = {}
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
            
            if date_key not in grouped_calls:
                grouped_calls[date_key] = []
            
            grouped_calls[date_key].append(call)
        
        date_order = ["Hoy", "Ayer"]
        sorted_dates = []
        
        for date in date_order:
            if date in grouped_calls:
                sorted_dates.append((date, grouped_calls[date]))
        
        for date_key in grouped_calls:
            if date_key not in date_order:
                sorted_dates.append((date_key, grouped_calls[date_key]))
        
        return sorted_dates

class WhatsAppStyles:
    @staticmethod
    def get_styles():
        return """
        QMainWindow {
            background-color: #f0f2f5;
        }
        QWidget#header {
            background-color: #075e54;
            color: white;
        }
        QLabel#title {
            font-size: 20px;
            font-weight: bold;
            color: white;
            padding: 15px;
        }
        QLabel#form_title {
            font-size: 20px;
            font-weight: bold;
            color: #075e54;
            padding: 15px;
        }
        QLabel#date_header {
            font-size: 14px;
            font-weight: bold;
            color: #667781;
            padding: 10px 15px 5px 15px;
        }
        QPushButton#whatsapp_button {
            background-color: #25d366;
            color: white;
            border-radius: 25px;
            padding: 12px 20px;
            font-weight: bold;
            font-size: 16px;
        }
        QPushButton#whatsapp_button:hover {
            background-color: #128c7e;
        }
        QPushButton#secondary_button {
            background-color: #34b7f1;
            color: white;
            border-radius: 20px;
            padding: 8px 16px;
            font-weight: bold;
        }
        QPushButton#action_button {
            background-color: transparent;
            color: #075e54;
            border: none;
            font-weight: bold;
        }
        QPushButton#delete_button {
            background-color: transparent;
            color: #e53e3e;
            border: none;
            font-weight: bold;
        }
        QFrame#call_card {
            background-color: white;
            border-radius: 0px;
            padding: 15px;
            border-bottom: 1px solid #e9edef;
        }
        QLabel#contact_name {
            font-size: 16px;
            font-weight: bold;
            color: #111b21;
        }
        QLabel#call_info {
            font-size: 14px;
            color: #667781;
        }
        QLabel#call_time {
            font-size: 14px;
            color: #667781;
        }
        QLineEdit, QDateEdit, QTimeEdit, QComboBox {
            border: 1px solid #d1d7db;
            border-radius: 8px;
            padding: 12px;
            background-color: white;
            font-size: 16px;
        }
        QCheckBox {
            spacing: 10px;
            font-size: 16px;
        }
        QLabel#form_label {
            font-size: 16px;
            color: #075e54;
            font-weight: bold;
            margin-bottom: 5px;
        }
        """

class CircularAvatar(QLabel):
    def __init__(self, size=50, parent=None):
        super().__init__(parent)
        self.size = size
        self.setFixedSize(size, size)
        self.setScaledContents(True)
        
    def set_avatar(self, pixmap):
        circular_pixmap = QPixmap(self.size, self.size)
        circular_pixmap.fill(Qt.GlobalColor.transparent)
        
        painter = QPainter(circular_pixmap)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        
        path = QPainterPath()
        path.addEllipse(0, 0, self.size, self.size)
        painter.setClipPath(path)
        
        scaled_pixmap = pixmap.scaled(self.size, self.size, Qt.AspectRatioMode.KeepAspectRatioByExpanding, Qt.TransformationMode.SmoothTransformation)
        painter.drawPixmap(0, 0, scaled_pixmap)
        painter.end()
        
        self.setPixmap(circular_pixmap)

class WhatsAppCallCard(QFrame):
    def __init__(self, call_data, parent=None):
        super().__init__(parent)
        self.call_data = call_data
        self.setObjectName("call_card")
        self.setup_ui()
        
    def setup_ui(self):
        layout = QHBoxLayout()
        layout.setContentsMargins(0, 0, 0, 0)
        
        # Avatar del contacto
        avatar = CircularAvatar(50)
        default_pixmap = QPixmap(50, 50)
        default_pixmap.fill(QColor("#25d366"))
        avatar.set_avatar(default_pixmap)
        layout.addWidget(avatar)
        
        # Información de la llamada
        info_layout = QVBoxLayout()
        info_layout.setSpacing(2)
        
        name_label = QLabel(self.call_data["contact_name"])
        name_label.setObjectName("contact_name")
        info_layout.addWidget(name_label)
        
        call_info = self.get_call_info_text()
        info_label = QLabel(call_info)
        info_label.setObjectName("call_info")
        info_layout.addWidget(info_label)
        
        layout.addLayout(info_layout)
        layout.addStretch()
        
        # Hora de la llamada
        time_layout = QVBoxLayout()
        time_layout.setAlignment(Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignTop)
        
        time_label = QLabel(self.call_data["start_time"])
        time_label.setObjectName("call_time")
        time_layout.addWidget(time_label)
        
        call_icon = self.get_call_icon()
        icon_label = QLabel(call_icon)
        icon_label.setAlignment(Qt.AlignmentFlag.AlignRight)
        time_layout.addWidget(icon_label)
        
        layout.addLayout(time_layout)
        self.setLayout(layout)
        
        # Hacer clickeable para editar
        self.mousePressEvent = lambda event: self.parent().parent().parent().edit_call(self.call_data)
    
    def get_call_info_text(self):
        direction = "Saliente" if self.call_data["call_direction"] == "outgoing" else "Entrante"
        status_map = {
            "answered": "Contestada",
            "missed": "Sin contestar",
            "declined": "Rechazada"
        }
        status = status_map.get(self.call_data["call_status"], "")
        
        if self.call_data["call_status"] == "answered":
            return f"{direction}, {self.call_data['duration']}"
        else:
            return f"{direction}, {status}"
    
    def get_call_icon(self):
        if self.call_data["call_type"] == "video":
            if self.call_data["call_direction"] == "outgoing":
                return "📹➡️"
            else:
                return "📹⬅️"
        else:
            if self.call_data["call_direction"] == "outgoing":
                if self.call_data["call_status"] == "missed":
                    return "📞❌"
                return "📞➡️"
            else:
                if self.call_data["call_status"] == "missed":
                    return "📞❌"
                return "📞⬅️"

class WhatsAppCallListWidget(QWidget):
    def __init__(self, call_manager, parent=None):
        super().__init__(parent)
        self.call_manager = call_manager
        self.setup_ui()
        self.update_calls()
        
    def setup_ui(self):
        layout = QVBoxLayout()
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)
        
        # Header de WhatsApp
        header = QWidget()
        header.setObjectName("header")
        header_layout = QHBoxLayout()
        
        back_button = QPushButton("←")
        back_button.setStyleSheet("color: white; background: transparent; border: none; font-size: 20px;")
        header_layout.addWidget(back_button)
        
        title = QLabel("Llamadas")
        title.setObjectName("title")
        header_layout.addWidget(title)
        
        header_layout.addStretch()
        
        menu_button = QPushButton("⋮")
        menu_button.setStyleSheet("color: white; background: transparent; border: none; font-size: 20px;")
        header_layout.addWidget(menu_button)
        
        header.setLayout(header_layout)
        layout.addWidget(header)
        
        # Área de desplazamiento
        scroll_area = QScrollArea()
        scroll_area.setWidgetResizable(True)
        scroll_area.setFrameShape(QFrame.Shape.NoFrame)
        scroll_area.setStyleSheet("background-color: white;")
        
        self.scroll_content = QWidget()
        self.scroll_layout = QVBoxLayout(self.scroll_content)
        self.scroll_layout.setAlignment(Qt.AlignmentFlag.AlignTop)
        self.scroll_layout.setContentsMargins(0, 0, 0, 0)
        self.scroll_layout.setSpacing(0)
        
        scroll_area.setWidget(self.scroll_content)
        layout.addWidget(scroll_area)
        
        self.setLayout(layout)
    
    def update_calls(self):
        while self.scroll_layout.count():
            child = self.scroll_layout.takeAt(0)
            if child.widget():
                child.widget().deleteLater()
        
        grouped_calls = self.call_manager.get_calls_by_date()
        
        if not grouped_calls:
            no_calls_label = QLabel("No hay llamadas registradas")
            no_calls_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
            no_calls_label.setStyleSheet("padding: 50px; color: #667781;")
            self.scroll_layout.addWidget(no_calls_label)
            return
        
        for date_key, calls in grouped_calls:
            date_header = QLabel(date_key)
            date_header.setObjectName("date_header")
            self.scroll_layout.addWidget(date_header)
            
            for call in calls:
                call_card = WhatsAppCallCard(call)
                self.scroll_layout.addWidget(call_card)

class WhatsAppCallFormWidget(QWidget):
    def __init__(self, call_manager, parent=None):
        super().__init__(parent)
        self.call_manager = call_manager
        self.editing_call = None
        self.setup_ui()
        
    def setup_ui(self):
        layout = QVBoxLayout()
        
        # Header
        header = QWidget()
        header.setObjectName("header")
        header_layout = QHBoxLayout()
        
        back_button = QPushButton("←")
        back_button.setStyleSheet("color: white; background: transparent; border: none; font-size: 20px;")
        back_button.clicked.connect(lambda: self.parent().parent().stacked_widget.setCurrentIndex(0))
        header_layout.addWidget(back_button)
        
        self.title_label = QLabel("Nueva llamada")
        self.title_label.setObjectName("title")
        header_layout.addWidget(self.title_label)
        
        header_layout.addStretch()
        header.setLayout(header_layout)
        layout.addWidget(header)
        
        # Formulario
        scroll_area = QScrollArea()
        scroll_area.setWidgetResizable(True)
        scroll_area.setFrameShape(QFrame.Shape.NoFrame)
        
        form_widget = QWidget()
        form_layout = QVBoxLayout(form_widget)
        form_layout.setSpacing(20)
        form_layout.setContentsMargins(20, 20, 20, 20)
        
        # Campos del formulario
        name_label = QLabel("Nombre del contacto:")
        name_label.setObjectName("form_label")
        form_layout.addWidget(name_label)
        
        self.contact_name_edit = QLineEdit()
        self.contact_name_edit.setPlaceholderText("Ej: Virginia Laura Urieles")
        form_layout.addWidget(self.contact_name_edit)
        
        phone_label = QLabel("Número de teléfono:")
        phone_label.setObjectName("form_label")
        form_layout.addWidget(phone_label)
        
        self.phone_edit = QLineEdit()
        self.phone_edit.setPlaceholderText("Ej: +57 300 8601128")
        form_layout.addWidget(self.phone_edit)
        
        date_label = QLabel("Fecha:")
        date_label.setObjectName("form_label")
        form_layout.addWidget(date_label)
        
        self.date_edit = QDateEdit()
        self.date_edit.setCalendarPopup(True)
        self.date_edit.setDate(QDate.currentDate())
        form_layout.addWidget(self.date_edit)
        
        time_label = QLabel("Hora:")
        time_label.setObjectName("form_label")
        form_layout.addWidget(time_label)
        
        self.time_edit = QTimeEdit()
        self.time_edit.setTime(QTime.currentTime())
        form_layout.addWidget(self.time_edit)
        
        duration_label = QLabel("Duración:")
        duration_label.setObjectName("form_label")
        form_layout.addWidget(duration_label)
        
        self.duration_edit = QLineEdit()
        self.duration_edit.setPlaceholderText("Ej: 5:23")
        form_layout.addWidget(self.duration_edit)
        
        type_label = QLabel("Tipo de llamada:")
        type_label.setObjectName("form_label")
        form_layout.addWidget(type_label)
        
        self.call_type_combo = QComboBox()
        self.call_type_combo.addItems(["Voz", "Video"])
        form_layout.addWidget(self.call_type_combo)
        
        direction_label = QLabel("Dirección:")
        direction_label.setObjectName("form_label")
        form_layout.addWidget(direction_label)
        
        self.call_direction_combo = QComboBox()
        self.call_direction_combo.addItems(["Saliente", "Entrante"])
        form_layout.addWidget(self.call_direction_combo)
        
        status_label = QLabel("Estado:")
        status_label.setObjectName("form_label")
        form_layout.addWidget(status_label)
        
        self.call_status_combo = QComboBox()
        self.call_status_combo.addItems(["Contestada", "Sin contestar", "Rechazada"])
        form_layout.addWidget(self.call_status_combo)
        
        # Botones
        buttons_layout = QHBoxLayout()
        
        self.cancel_button = QPushButton("Cancelar")
        self.cancel_button.setObjectName("action_button")
        self.cancel_button.clicked.connect(self.cancel_edit)
        self.cancel_button.setVisible(False)
        buttons_layout.addWidget(self.cancel_button)
        
        self.save_button = QPushButton("Guardar")
        self.save_button.setObjectName("whatsapp_button")
        self.save_button.clicked.connect(self.save_call)
        buttons_layout.addWidget(self.save_button)
        
        form_layout.addLayout(buttons_layout)
        
        scroll_area.setWidget(form_widget)
        layout.addWidget(scroll_area)
        
        self.setLayout(layout)
    
    def set_editing_call(self, call_data):
        self.editing_call = call_data
        self.title_label.setText("Editar llamada")
        
        self.contact_name_edit.setText(call_data["contact_name"])
        self.phone_edit.setText(call_data["phone_number"])
        
        date = QDate.fromString(call_data["date"], "yyyy-MM-dd")
        self.date_edit.setDate(date)
        
        time_parts = call_data["start_time"].split(":")
        time = QTime(int(time_parts[0]), int(time_parts[1]))
        self.time_edit.setTime(time)
        
        self.duration_edit.setText(call_data["duration"])
        
        type_index = 0 if call_data["call_type"] == "voice" else 1
        self.call_type_combo.setCurrentIndex(type_index)
        
        direction_index = 0 if call_data["call_direction"] == "outgoing" else 1
        self.call_direction_combo.setCurrentIndex(direction_index)
        
        status_map = {"answered": 0, "missed": 1, "declined": 2}
        status_index = status_map.get(call_data["call_status"], 0)
        self.call_status_combo.setCurrentIndex(status_index)
        
        self.cancel_button.setVisible(True)
    
    def clear_form(self):
        self.editing_call = None
        self.title_label.setText("Nueva llamada")
        
        self.contact_name_edit.clear()
        self.phone_edit.clear()
        self.date_edit.setDate(QDate.currentDate())
        self.time_edit.setTime(QTime.currentTime())
        self.duration_edit.clear()
        self.call_type_combo.setCurrentIndex(0)
        self.call_direction_combo.setCurrentIndex(0)
        self.call_status_combo.setCurrentIndex(0)
        
        self.cancel_button.setVisible(False)
    
    def cancel_edit(self):
        self.clear_form()
    
    def save_call(self):
        if not self.contact_name_edit.text() or not self.phone_edit.text():
            QMessageBox.warning(self, "Error", "Por favor complete todos los campos obligatorios.")
            return
        
        call_type = "voice" if self.call_type_combo.currentIndex() == 0 else "video"
        call_direction = "outgoing" if self.call_direction_combo.currentIndex() == 0 else "incoming"
        status_map = {0: "answered", 1: "missed", 2: "declined"}
        call_status = status_map[self.call_status_combo.currentIndex()]
        
        call_data = {
            "date": self.date_edit.date().toString("yyyy-MM-dd"),
            "start_time": self.time_edit.time().toString("hh:mm"),
            "duration": self.duration_edit.text(),
            "contact_name": self.contact_name_edit.text(),
            "phone_number": self.phone_edit.text(),
            "call_type": call_type,
            "call_direction": call_direction,
            "call_status": call_status,
            "avatar_path": "assets/default_avatar.png"
        }
        
        if self.editing_call:
            self.call_manager.update_call(self.editing_call["id"], call_data)
        else:
            self.call_manager.add_call(call_data)
        
        self.clear_form()
        self.parent().parent().call_list_widget.update_calls()
        self.parent().parent().stacked_widget.setCurrentIndex(0)

class WhatsAppCallApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.call_manager = WhatsAppCallManager()
        self.setup_ui()
        
    def setup_ui(self):
        self.setWindowTitle("WhatsApp - Llamadas")
        self.setStyleSheet(WhatsAppStyles.get_styles())
        self.resize(400, 700)
        
        # Configurar icono de la aplicación
        try:
            icon_path = resource_path("assets/whatsapp_icon.ico")
            if os.path.exists(icon_path):
                self.setWindowIcon(QIcon(icon_path))
        except:
            pass
        
        central_widget = QWidget()
        main_layout = QVBoxLayout(central_widget)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)
        
        self.stacked_widget = QStackedWidget()
        
        self.call_list_widget = WhatsAppCallListWidget(self.call_manager)
        self.stacked_widget.addWidget(self.call_list_widget)
        
        self.call_form_widget = WhatsAppCallFormWidget(self.call_manager)
        self.stacked_widget.addWidget(self.call_form_widget)
        
        main_layout.addWidget(self.stacked_widget)
        
        # Botón flotante
        add_button = QPushButton("+")
        add_button.setObjectName("whatsapp_button")
        add_button.setFixedSize(60, 60)
        add_button.clicked.connect(lambda: self.stacked_widget.setCurrentIndex(1))
        add_button.setStyleSheet("""
            QPushButton {
                background-color: #25d366;
                color: white;
                border-radius: 30px;
                font-size: 24px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #128c7e;
            }
        """)
        
        add_button.setParent(central_widget)
        add_button.move(320, 600)
        
        self.setCentralWidget(central_widget)
    
    def edit_call(self, call_data):
        self.call_form_widget.set_editing_call(call_data)
        self.stacked_widget.setCurrentIndex(1)

def main():
    app = QApplication(sys.argv)
    app.setApplicationName("WhatsApp Llamadas")
    app.setApplicationVersion("1.0")
    app.setOrganizationName("WhatsApp Simulator")
    
    window = WhatsAppCallApp()
    window.show()
    
    sys.exit(app.exec())

if __name__ == "__main__":
    main()
