import sys
import os
from datetime import datetime
from PyQt6.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, 
                            QLabel, QPushButton, QLineEdit, QScrollArea, QFrame, QCheckBox,
                            QDateEdit, QTimeEdit, QComboBox, QStackedWidget, QMessageBox,
                            QGraphicsDropShadowEffect, QSpacerItem, QSizePolicy)
from PyQt6.QtCore import Qt, QSize, QDate, QTime, QPropertyAnimation, QEasingCurve, pyqtProperty
from PyQt6.QtGui import QFont, QIcon, QColor, QPalette, QPixmap, QPainter, QPainterPath, QBrush, QPen

# Función para obtener recursos
def resource_path(relative_path):
    try:
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.abspath(".")
    return os.path.join(base_path, relative_path)

# Datos de ejemplo con más variedad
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
        "avatar_color": "#FF6B6B"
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
        "avatar_color": "#4ECDC4"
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
        "avatar_color": "#45B7D1"
    },
    {
        "id": "4",
        "date": "2023-12-14",
        "start_time": "09:30",
        "duration": "12:15",
        "contact_name": "Carlos Mendoza",
        "phone_number": "+57 300 5555555",
        "call_type": "video",
        "call_direction": "incoming",
        "call_status": "answered",
        "avatar_color": "#96CEB4"
    }
]

class WhatsAppCallManager:
    def __init__(self):
        self.calls = sample_calls
        
    def add_call(self, call_data):
        call_data["id"] = str(len(self.calls) + 1)
        # Asignar color aleatorio para el avatar
        colors = ["#FF6B6B", "#4ECDC4", "#45B7D1", "#96CEB4", "#FECA57", "#FF9FF3", "#54A0FF"]
        call_data["avatar_color"] = colors[len(self.calls) % len(colors)]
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
        
        # Ordenar llamadas por hora dentro de cada día
        for date_key in grouped_calls:
            grouped_calls[date_key].sort(key=lambda x: x["start_time"], reverse=True)
        
        date_order = ["Hoy", "Ayer"]
        sorted_dates = []
        
        for date in date_order:
            if date in grouped_calls:
                sorted_dates.append((date, grouped_calls[date]))
        
        for date_key in grouped_calls:
            if date_key not in date_order:
                sorted_dates.append((date_key, grouped_calls[date_key]))
        
        return sorted_dates

# Estilos mejorados de WhatsApp
class WhatsAppStyles:
    @staticmethod
    def get_styles():
        return """
        /* Estilos principales */
        QMainWindow {
            background-color: #0B141A;
            color: #E9EDEF;
        }
        
        /* Header principal */
        QWidget#header {
            background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                stop:0 #075E54, stop:1 #128C7E);
            border: none;
        }
        
        QWidget#status_bar {
            background-color: #111B21;
            color: #8696A0;
            font-size: 13px;
            padding: 5px 15px;
        }
        
        /* Títulos */
        QLabel#title {
            font-size: 20px;
            font-weight: 500;
            color: #E9EDEF;
            padding: 12px 16px;
            font-family: 'Segoe UI', Arial, sans-serif;
        }
        
        QLabel#form_title {
            font-size: 20px;
            font-weight: 500;
            color: #E9EDEF;
            padding: 12px 16px;
            font-family: 'Segoe UI', Arial, sans-serif;
        }
        
        /* Headers de fecha */
        QLabel#date_header {
            font-size: 13px;
            font-weight: 500;
            color: #8696A0;
            padding: 12px 16px 8px 16px;
            background-color: #0B141A;
            font-family: 'Segoe UI', Arial, sans-serif;
        }
        
        /* Botones principales */
        QPushButton#whatsapp_button {
            background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                stop:0 #25D366, stop:1 #20BD5F);
            color: white;
            border: none;
            border-radius: 24px;
            padding: 12px 24px;
            font-weight: 500;
            font-size: 15px;
            font-family: 'Segoe UI', Arial, sans-serif;
        }
        
        QPushButton#whatsapp_button:hover {
            background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                stop:0 #20BD5F, stop:1 #1DA851);
        }
        
        QPushButton#whatsapp_button:pressed {
            background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                stop:0 #1DA851, stop:1 #128C7E);
        }
        
        /* Botones secundarios */
        QPushButton#secondary_button {
            background-color: #233138;
            color: #E9EDEF;
            border: 1px solid #3C4043;
            border-radius: 20px;
            padding: 8px 16px;
            font-weight: 500;
            font-family: 'Segoe UI', Arial, sans-serif;
        }
        
        QPushButton#secondary_button:hover {
            background-color: #2A3942;
        }
        
        /* Botones de acción */
        QPushButton#action_button {
            background-color: transparent;
            color: #00A884;
            border: none;
            font-weight: 500;
            padding: 8px 12px;
            font-family: 'Segoe UI', Arial, sans-serif;
        }
        
        QPushButton#action_button:hover {
            background-color: rgba(0, 168, 132, 0.1);
            border-radius: 4px;
        }
        
        QPushButton#delete_button {
            background-color: transparent;
            color: #F15C6D;
            border: none;
            font-weight: 500;
            padding: 8px 12px;
            font-family: 'Segoe UI', Arial, sans-serif;
        }
        
        QPushButton#delete_button:hover {
            background-color: rgba(241, 92, 109, 0.1);
            border-radius: 4px;
        }
        
        /* Tarjetas de llamada */
        QFrame#call_card {
            background-color: #111B21;
            border: none;
            border-bottom: 1px solid #233138;
            padding: 0px;
        }
        
        QFrame#call_card:hover {
            background-color: #182229;
        }
        
        /* Texto de contactos */
        QLabel#contact_name {
            font-size: 16px;
            font-weight: 500;
            color: #E9EDEF;
            font-family: 'Segoe UI', Arial, sans-serif;
        }
        
        QLabel#call_info {
            font-size: 14px;
            color: #8696A0;
            font-family: 'Segoe UI', Arial, sans-serif;
        }
        
        QLabel#call_time {
            font-size: 13px;
            color: #8696A0;
            font-family: 'Segoe UI', Arial, sans-serif;
        }
        
        QLabel#call_duration {
            font-size: 12px;
            color: #8696A0;
            font-family: 'Segoe UI', Arial, sans-serif;
        }
        
        /* Campos de formulario */
        QLineEdit, QDateEdit, QTimeEdit, QComboBox {
            background-color: #233138;
            border: 1px solid #3C4043;
            border-radius: 8px;
            padding: 12px 16px;
            color: #E9EDEF;
            font-size: 15px;
            font-family: 'Segoe UI', Arial, sans-serif;
        }
        
        QLineEdit:focus, QDateEdit:focus, QTimeEdit:focus, QComboBox:focus {
            border: 2px solid #00A884;
            background-color: #2A3942;
        }
        
        QComboBox::drop-down {
            border: none;
            width: 20px;
        }
        
        QComboBox::down-arrow {
            image: none;
            border-left: 5px solid transparent;
            border-right: 5px solid transparent;
            border-top: 5px solid #8696A0;
            margin-right: 5px;
        }
        
        QComboBox QAbstractItemView {
            background-color: #233138;
            border: 1px solid #3C4043;
            selection-background-color: #00A884;
            color: #E9EDEF;
        }
        
        /* Checkbox */
        QCheckBox {
            color: #E9EDEF;
            font-size: 15px;
            font-family: 'Segoe UI', Arial, sans-serif;
            spacing: 8px;
        }
        
        QCheckBox::indicator {
            width: 18px;
            height: 18px;
            border-radius: 3px;
            border: 2px solid #8696A0;
            background-color: transparent;
        }
        
        QCheckBox::indicator:checked {
            background-color: #00A884;
            border-color: #00A884;
        }
        
        QCheckBox::indicator:checked::after {
            content: "✓";
            color: white;
            font-weight: bold;
        }
        
        /* Labels de formulario */
        QLabel#form_label {
            font-size: 14px;
            color: #00A884;
            font-weight: 500;
            margin-bottom: 6px;
            font-family: 'Segoe UI', Arial, sans-serif;
        }
        
        /* Scroll areas */
        QScrollArea {
            background-color: #0B141A;
            border: none;
        }
        
        QScrollBar:vertical {
            background-color: #233138;
            width: 6px;
            border-radius: 3px;
        }
        
        QScrollBar::handle:vertical {
            background-color: #8696A0;
            border-radius: 3px;
            min-height: 20px;
        }
        
        QScrollBar::handle:vertical:hover {
            background-color: #00A884;
        }
        
        /* Botones de header */
        QPushButton#header_button {
            background-color: transparent;
            color: #E9EDEF;
            border: none;
            font-size: 18px;
            padding: 8px;
            border-radius: 20px;
        }
        
        QPushButton#header_button:hover {
            background-color: rgba(255, 255, 255, 0.1);
        }
        """

# Widget mejorado para avatar circular con iniciales
class EnhancedCircularAvatar(QLabel):
    def __init__(self, size=50, parent=None):
        super().__init__(parent)
        self.size = size
        self.setFixedSize(size, size)
        self.contact_name = ""
        self.avatar_color = "#25D366"
        
    def set_contact(self, name, color="#25D366"):
        self.contact_name = name
        self.avatar_color = color
        self.create_avatar()
        
    def create_avatar(self):
        # Crear avatar con iniciales
        pixmap = QPixmap(self.size, self.size)
        pixmap.fill(Qt.GlobalColor.transparent)
        
        painter = QPainter(pixmap)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        
        # Dibujar círculo de fondo
        painter.setBrush(QBrush(QColor(self.avatar_color)))
        painter.setPen(Qt.PenStyle.NoPen)
        painter.drawEllipse(0, 0, self.size, self.size)
        
        # Dibujar iniciales
        if self.contact_name:
            initials = self.get_initials(self.contact_name)
            painter.setPen(QPen(QColor("white")))
            font = QFont("Segoe UI", int(self.size * 0.35), QFont.Weight.Bold)
            painter.setFont(font)
            painter.drawText(0, 0, self.size, self.size, Qt.AlignmentFlag.AlignCenter, initials)
        
        painter.end()
        self.setPixmap(pixmap)
    
    def get_initials(self, name):
        words = name.strip().split()
        if len(words) >= 2:
            return (words[0][0] + words[1][0]).upper()
        elif len(words) == 1 and len(words[0]) > 0:
            return words[0][0].upper()
        return "?"

# Widget mejorado para mostrar una llamada
class EnhancedWhatsAppCallCard(QFrame):
    def __init__(self, call_data, parent=None):
        super().__init__(parent)
        self.call_data = call_data
        self.setObjectName("call_card")
        self.setup_ui()
        self.add_shadow_effect()
        
    def add_shadow_effect(self):
        shadow = QGraphicsDropShadowEffect()
        shadow.setBlurRadius(10)
        shadow.setColor(QColor(0, 0, 0, 30))
        shadow.setOffset(0, 1)
        self.setGraphicsEffect(shadow)
        
    def setup_ui(self):
        layout = QHBoxLayout()
        layout.setContentsMargins(16, 12, 16, 12)
        layout.setSpacing(12)
        
        # Avatar mejorado
        avatar = EnhancedCircularAvatar(48)
        avatar_color = self.call_data.get("avatar_color", "#25D366")
        avatar.set_contact(self.call_data["contact_name"], avatar_color)
        layout.addWidget(avatar)
        
        # Información de la llamada
        info_layout = QVBoxLayout()
        info_layout.setSpacing(2)
        
        # Nombre del contacto
        name_label = QLabel(self.call_data["contact_name"])
        name_label.setObjectName("contact_name")
        info_layout.addWidget(name_label)
        
        # Información de la llamada con iconos mejorados
        call_info = self.get_enhanced_call_info()
        info_label = QLabel(call_info)
        info_label.setObjectName("call_info")
        info_layout.addWidget(info_label)
        
        layout.addLayout(info_layout)
        layout.addStretch()
        
        # Hora y tipo de llamada
        time_layout = QVBoxLayout()
        time_layout.setAlignment(Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignTop)
        time_layout.setSpacing(4)
        
        # Hora
        time_label = QLabel(self.format_time(self.call_data["start_time"]))
        time_label.setObjectName("call_time")
        time_layout.addWidget(time_label)
        
        # Icono de llamada mejorado
        call_icon_layout = QHBoxLayout()
        call_icon_layout.setAlignment(Qt.AlignmentFlag.AlignRight)
        
        call_icon = self.get_enhanced_call_icon()
        icon_label = QLabel(call_icon)
        icon_label.setAlignment(Qt.AlignmentFlag.AlignRight)
        icon_label.setStyleSheet("font-size: 16px;")
        call_icon_layout.addWidget(icon_label)
        
        time_layout.addLayout(call_icon_layout)
        layout.addLayout(time_layout)
        
        self.setLayout(layout)
        
        # Hacer clickeable para editar
        self.mousePressEvent = lambda event: self.parent().parent().parent().edit_call(self.call_data)
    
    def format_time(self, time_str):
        # Convertir formato 24h a 12h
        try:
            time_obj = datetime.strptime(time_str, "%H:%M")
            return time_obj.strftime("%I:%M %p").lower().replace("am", "a. m.").replace("pm", "p. m.")
        except:
            return time_str
    
    def get_enhanced_call_info(self):
        direction_icon = "↗" if self.call_data["call_direction"] == "outgoing" else "↙"
        direction = "Saliente" if self.call_data["call_direction"] == "outgoing" else "Entrante"
        
        status_map = {
            "answered": "Contestada",
            "missed": "Sin contestar",
            "declined": "Rechazada"
        }
        status = status_map.get(self.call_data["call_status"], "")
        
        if self.call_data["call_status"] == "answered":
            return f"{direction_icon} {direction}, {self.call_data['duration']}"
        else:
            color_class = "missed" if self.call_data["call_status"] == "missed" else "declined"
            return f"{direction_icon} {direction}, {status}"
    
    def get_enhanced_call_icon(self):
        # Iconos mejorados basados en el tipo y estado
        if self.call_data["call_type"] == "video":
            if self.call_data["call_status"] == "missed":
                return "📹" if self.call_data["call_direction"] == "outgoing" else "📹"
            return "📹"
        else:  # voice call
            if self.call_data["call_status"] == "missed":
                return "📞" if self.call_data["call_direction"] == "outgoing" else "📞"
            return "📞"

# Widget de barra de estado simulada
class StatusBar(QWidget):
    def __init__(self):
        super().__init__()
        self.setObjectName("status_bar")
        self.setup_ui()
        
    def setup_ui(self):
        layout = QHBoxLayout()
        layout.setContentsMargins(15, 5, 15, 5)
        
        # Hora
        time_label = QLabel("5:01")
        time_label.setStyleSheet("font-weight: 500;")
        layout.addWidget(time_label)
        
        layout.addStretch()
        
        # Indicadores de estado
        status_layout = QHBoxLayout()
        status_layout.setSpacing(5)
        
        # Señal
        signal_label = QLabel("📶")
        status_layout.addWidget(signal_label)
        
        # WiFi
        wifi_label = QLabel("📶")
        status_layout.addWidget(wifi_label)
        
        # 4G
        network_label = QLabel("4G")
        network_label.setStyleSheet("font-size: 11px; font-weight: 500;")
        status_layout.addWidget(network_label)
        
        # Batería
        battery_label = QLabel("🔋")
        status_layout.addWidget(battery_label)
        
        layout.addLayout(status_layout)
        self.setLayout(layout)

# Widget mejorado para la lista de llamadas
class EnhancedWhatsAppCallListWidget(QWidget):
    def __init__(self, call_manager, parent=None):
        super().__init__(parent)
        self.call_manager = call_manager
        self.setup_ui()
        self.update_calls()
        
    def setup_ui(self):
        layout = QVBoxLayout()
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)
        
        # Barra de estado
        status_bar = StatusBar()
        layout.addWidget(status_bar)
        
        # Header mejorado
        header = QWidget()
        header.setObjectName("header")
        header_layout = QHBoxLayout()
        header_layout.setContentsMargins(8, 8, 8, 8)
        
        # Botón de retroceso
        back_button = QPushButton("←")
        back_button.setObjectName("header_button")
        back_button.setFixedSize(40, 40)
        header_layout.addWidget(back_button)
        
        # Título
        title = QLabel("Info. de la llamada")
        title.setObjectName("title")
        header_layout.addWidget(title)
        
        header_layout.addStretch()
        
        # Botón de menú
        menu_button = QPushButton("⋮")
        menu_button.setObjectName("header_button")
        menu_button.setFixedSize(40, 40)
        header_layout.addWidget(menu_button)
        
        header.setLayout(header_layout)
        layout.addWidget(header)
        
        # Área de desplazamiento mejorada
        scroll_area = QScrollArea()
        scroll_area.setWidgetResizable(True)
        scroll_area.setFrameShape(QFrame.Shape.NoFrame)
        
        self.scroll_content = QWidget()
        self.scroll_layout = QVBoxLayout(self.scroll_content)
        self.scroll_layout.setAlignment(Qt.AlignmentFlag.AlignTop)
        self.scroll_layout.setContentsMargins(0, 0, 0, 0)
        self.scroll_layout.setSpacing(0)
        
        scroll_area.setWidget(self.scroll_content)
        layout.addWidget(scroll_area)
        
        self.setLayout(layout)
    
    def update_calls(self):
        # Limpiar el layout actual
        while self.scroll_layout.count():
            child = self.scroll_layout.takeAt(0)
            if child.widget():
                child.widget().deleteLater()
        
        # Obtener llamadas agrupadas por fecha
        grouped_calls = self.call_manager.get_calls_by_date()
        
        if not grouped_calls:
            no_calls_widget = QWidget()
            no_calls_layout = QVBoxLayout(no_calls_widget)
            no_calls_layout.setAlignment(Qt.AlignmentFlag.AlignCenter)
            
            no_calls_icon = QLabel("📞")
            no_calls_icon.setAlignment(Qt.AlignmentFlag.AlignCenter)
            no_calls_icon.setStyleSheet("font-size: 48px; color: #8696A0; margin: 20px;")
            no_calls_layout.addWidget(no_calls_icon)
            
            no_calls_label = QLabel("No hay llamadas registradas")
            no_calls_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
            no_calls_label.setStyleSheet("color: #8696A0; font-size: 16px; margin: 10px;")
            no_calls_layout.addWidget(no_calls_label)
            
            self.scroll_layout.addWidget(no_calls_widget)
            return
        
        # Agregar llamadas agrupadas por fecha
        for date_key, calls in grouped_calls:
            # Encabezado de fecha mejorado
            date_header = QLabel(date_key)
            date_header.setObjectName("date_header")
            self.scroll_layout.addWidget(date_header)
            
            # Llamadas de la fecha
            for call in calls:
                call_card = EnhancedWhatsAppCallCard(call)
                self.scroll_layout.addWidget(call_card)
        
        # Espaciador al final
        spacer = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)
        self.scroll_layout.addItem(spacer)

# Widget mejorado para el formulario
class EnhancedWhatsAppCallFormWidget(QWidget):
    def __init__(self, call_manager, parent=None):
        super().__init__(parent)
        self.call_manager = call_manager
        self.editing_call = None
        self.setup_ui()
        
    def setup_ui(self):
        layout = QVBoxLayout()
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)
        
        # Barra de estado
        status_bar = StatusBar()
        layout.addWidget(status_bar)
        
        # Header mejorado
        header = QWidget()
        header.setObjectName("header")
        header_layout = QHBoxLayout()
        header_layout.setContentsMargins(8, 8, 8, 8)
        
        # Botón de retroceso
        back_button = QPushButton("←")
        back_button.setObjectName("header_button")
        back_button.setFixedSize(40, 40)
        back_button.clicked.connect(lambda: self.parent().parent().stacked_widget.setCurrentIndex(0))
        header_layout.addWidget(back_button)
        
        # Título
        self.title_label = QLabel("Nueva llamada")
        self.title_label.setObjectName("title")
        header_layout.addWidget(self.title_label)
        
        header_layout.addStretch()
        header.setLayout(header_layout)
        layout.addWidget(header)
        
        # Formulario con scroll mejorado
        scroll_area = QScrollArea()
        scroll_area.setWidgetResizable(True)
        scroll_area.setFrameShape(QFrame.Shape.NoFrame)
        
        form_widget = QWidget()
        form_layout = QVBoxLayout(form_widget)
        form_layout.setSpacing(24)
        form_layout.setContentsMargins(20, 24, 20, 24)
        
        # Campos del formulario con mejor espaciado
        self.add_form_field(form_layout, "Nombre del contacto:", "contact_name_edit", "Ej: Virginia Laura Urieles")
        self.add_form_field(form_layout, "Número de teléfono:", "phone_edit", "Ej: +57 300 8601128")
        
        # Fecha con widget personalizado
        date_label = QLabel("Fecha:")
        date_label.setObjectName("form_label")
        form_layout.addWidget(date_label)
        
        self.date_edit = QDateEdit()
        self.date_edit.setCalendarPopup(True)
        self.date_edit.setDate(QDate.currentDate())
        self.date_edit.setDisplayFormat("dd 'de' MMMM, yyyy")
        form_layout.addWidget(self.date_edit)
        
        # Hora
        time_label = QLabel("Hora:")
        time_label.setObjectName("form_label")
        form_layout.addWidget(time_label)
        
        self.time_edit = QTimeEdit()
        self.time_edit.setTime(QTime.currentTime())
        self.time_edit.setDisplayFormat("hh:mm AP")
        form_layout.addWidget(self.time_edit)
        
        # Duración
        self.add_form_field(form_layout, "Duración:", "duration_edit", "Ej: 5:23")
        
        # Combos mejorados
        self.add_combo_field(form_layout, "Tipo de llamada:", "call_type_combo", ["Voz", "Video"])
        self.add_combo_field(form_layout, "Dirección:", "call_direction_combo", ["Saliente", "Entrante"])
        self.add_combo_field(form_layout, "Estado:", "call_status_combo", ["Contestada", "Sin contestar", "Rechazada"])
        
        # Botones mejorados
        buttons_layout = QHBoxLayout()
        buttons_layout.setSpacing(12)
        
        self.cancel_button = QPushButton("Cancelar")
        self.cancel_button.setObjectName("secondary_button")
        self.cancel_button.clicked.connect(self.cancel_edit)
        self.cancel_button.setVisible(False)
        buttons_layout.addWidget(self.cancel_button)
        
        self.save_button = QPushButton("Guardar")
        self.save_button.setObjectName("whatsapp_button")
        self.save_button.clicked.connect(self.save_call)
        buttons_layout.addWidget(self.save_button)
        
        form_layout.addLayout(buttons_layout)
        
        # Espaciador
        spacer = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)
        form_layout.addItem(spacer)
        
        scroll_area.setWidget(form_widget)
        layout.addWidget(scroll_area)
        
        self.setLayout(layout)
    
    def add_form_field(self, layout, label_text, field_name, placeholder):
        label = QLabel(label_text)
        label.setObjectName("form_label")
        layout.addWidget(label)
        
        field = QLineEdit()
        field.setPlaceholderText(placeholder)
        setattr(self, field_name, field)
        layout.addWidget(field)
    
    def add_combo_field(self, layout, label_text, field_name, items):
        label = QLabel(label_text)
        label.setObjectName("form_label")
        layout.addWidget(label)
        
        combo = QComboBox()
        combo.addItems(items)
        setattr(self, field_name, combo)
        layout.addWidget(combo)
    
    def set_editing_call(self, call_data):
        self.editing_call = call_data
        self.title_label.setText("Editar llamada")
        
        # Llenar el formulario
        self.contact_name_edit.setText(call_data["contact_name"])
        self.phone_edit.setText(call_data["phone_number"])
        
        date = QDate.fromString(call_data["date"], "yyyy-MM-dd")
        self.date_edit.setDate(date)
        
        time_parts = call_data["start_time"].split(":")
        time = QTime(int(time_parts[0]), int(time_parts[1]))
        self.time_edit.setTime(time)
        
        self.duration_edit.setText(call_data["duration"])
        
        # Configurar combos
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
            "call_status": call_status
        }
        
        if self.editing_call:
            call_data["avatar_color"] = self.editing_call.get("avatar_color", "#25D366")
            self.call_manager.update_call(self.editing_call["id"], call_data)
        else:
            self.call_manager.add_call(call_data)
        
        self.clear_form()
        self.parent().parent().call_list_widget.update_calls()
        self.parent().parent().stacked_widget.setCurrentIndex(0)

# Aplicación principal mejorada
class EnhancedWhatsAppCallApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.call_manager = WhatsAppCallManager()
        self.setup_ui()
        
    def setup_ui(self):
        self.setWindowTitle("WhatsApp")
        self.setStyleSheet(WhatsAppStyles.get_styles())
        self.resize(400, 700)
        
        # Configurar icono de la aplicación
        try:
            icon_path = resource_path("assets/whatsapp_icon.ico")
            if os.path.exists(icon_path):
                self.setWindowIcon(QIcon(icon_path))
        except:
            pass
        
        # Widget central
        central_widget = QWidget()
        main_layout = QVBoxLayout(central_widget)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)
        
        # Contenedor principal
        self.stacked_widget = QStackedWidget()
        
        # Pestaña de lista de llamadas mejorada
        self.call_list_widget = EnhancedWhatsAppCallListWidget(self.call_manager)
        self.stacked_widget.addWidget(self.call_list_widget)
        
        # Pestaña de formulario mejorada
        self.call_form_widget = EnhancedWhatsAppCallFormWidget(self.call_manager)
        self.stacked_widget.addWidget(self.call_form_widget)
        
        main_layout.addWidget(self.stacked_widget)
        
        # Botón flotante mejorado
        self.create_floating_button(central_widget)
        
        self.setCentralWidget(central_widget)
    
    def create_floating_button(self, parent):
        add_button = QPushButton("+")
        add_button.setObjectName("whatsapp_button")
        add_button.setFixedSize(56, 56)
        add_button.clicked.connect(lambda: self.stacked_widget.setCurrentIndex(1))
        
        # Estilo mejorado para el botón flotante
        add_button.setStyleSheet("""
            QPushButton {
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                    stop:0 #25D366, stop:1 #20BD5F);
                color: white;
                border: none;
                border-radius: 28px;
                font-size: 28px;
                font-weight: bold;
            }
            QPushButton:hover {
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                    stop:0 #20BD5F, stop:1 #1DA851);
            }
            QPushButton:pressed {
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                    stop:0 #1DA851, stop:1 #128C7E);
            }
        """)
        
        # Sombra para el botón flotante
        shadow = QGraphicsDropShadowEffect()
        shadow.setBlurRadius(15)
        shadow.setColor(QColor(0, 0, 0, 80))
        shadow.setOffset(0, 4)
        add_button.setGraphicsEffect(shadow)
        
        add_button.setParent(parent)
        add_button.move(324, 620)  # Posición ajustada
    
    def edit_call(self, call_data):
        self.call_form_widget.set_editing_call(call_data)
        self.stacked_widget.setCurrentIndex(1)

def main():
    app = QApplication(sys.argv)
    app.setApplicationName("WhatsApp")
    app.setApplicationVersion("2.23.24")
    app.setOrganizationName("WhatsApp Inc.")
    
    # Configurar fuente de la aplicación
    font = QFont("Segoe UI", 9)
    app.setFont(font)
    
    try:
        window = EnhancedWhatsAppCallApp()
        window.show()
        sys.exit(app.exec())
    except Exception as e:
        QMessageBox.critical(None, "Error", f"Error al iniciar la aplicación:\n{str(e)}")
        sys.exit(1)

if __name__ == "__main__":
    main()
