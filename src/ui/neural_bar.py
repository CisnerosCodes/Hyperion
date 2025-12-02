"""
NeuralBar - Floating Spotlight-style search/command interface.

The "Face" of Project Hyperion - a modern, floating input bar
that serves as the primary user interaction point.
"""

import sys
from typing import Optional, Callable
from PyQt6.QtWidgets import (
    QApplication, QWidget, QLineEdit, QVBoxLayout,
    QLabel, QListWidget, QListWidgetItem
)
from PyQt6.QtCore import Qt, QTimer
from PyQt6.QtGui import QFont, QKeyEvent


class NeuralBar(QWidget):
    """
    Floating command bar interface.
    
    A Spotlight/Alfred-style floating search bar that:
    - Accepts natural language commands
    - Shows real-time suggestions
    - Displays action feedback
    """
    
    def __init__(self, on_submit: Optional[Callable[[str], None]] = None):
        """
        Initialize the Neural Bar.
        
        Args:
            on_submit: Callback function when user submits input
        """
        super().__init__()
        self.on_submit = on_submit
        self._setup_ui()
        self._setup_style()
    
    def _setup_ui(self):
        """Set up the UI components."""
        # Window flags for floating overlay
        self.setWindowFlags(
            Qt.WindowType.FramelessWindowHint |
            Qt.WindowType.WindowStaysOnTopHint |
            Qt.WindowType.Tool
        )
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)
        self.setWindowTitle("Hyperion Neural Bar")  # Set identifiable title
        
        # Layout
        layout = QVBoxLayout(self)
        layout.setContentsMargins(20, 20, 20, 20)
        
        # Status label
        self.status_label = QLabel("Hyperion Ready")
        self.status_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(self.status_label)
        
        # Main input field
        self.input_field = QLineEdit()
        self.input_field.setPlaceholderText("What would you like to do?")
        self.input_field.returnPressed.connect(self._on_submit)
        layout.addWidget(self.input_field)
        
        # Suggestions list
        self.suggestions = QListWidget()
        self.suggestions.setMaximumHeight(150)
        self.suggestions.hide()
        layout.addWidget(self.suggestions)
        
        # Set size
        self.setFixedWidth(600)
        self.setMinimumHeight(100)
    
    def _setup_style(self):
        """Apply modern styling."""
        self.setStyleSheet("""
            QWidget {
                background-color: rgba(30, 30, 30, 0.95);
                border-radius: 12px;
            }
            QLineEdit {
                background-color: rgba(50, 50, 50, 0.9);
                border: 2px solid rgba(100, 100, 255, 0.5);
                border-radius: 8px;
                padding: 12px 16px;
                font-size: 18px;
                color: white;
            }
            QLineEdit:focus {
                border-color: rgba(100, 150, 255, 0.8);
            }
            QLabel {
                color: rgba(150, 150, 150, 0.8);
                font-size: 12px;
                padding: 4px;
            }
            QListWidget {
                background-color: rgba(40, 40, 40, 0.9);
                border: 1px solid rgba(80, 80, 80, 0.5);
                border-radius: 6px;
                color: white;
            }
            QListWidget::item {
                padding: 8px;
            }
            QListWidget::item:selected {
                background-color: rgba(100, 100, 255, 0.3);
            }
        """)
    
    def _on_submit(self):
        """Handle input submission."""
        text = self.input_field.text().strip()
        
        # Handle exit commands
        if text.lower() in ('exit', 'quit', 'close'):
            QApplication.quit()
            return
            
        if text and self.on_submit:
            self.on_submit(text)
        self.input_field.clear()
    
    def set_status(self, message: str):
        """Update the status label."""
        self.status_label.setText(message)
    
    def show_suggestions(self, items: list):
        """Show suggestion items."""
        self.suggestions.clear()
        for item in items:
            self.suggestions.addItem(QListWidgetItem(item))
        self.suggestions.show()
    
    def hide_suggestions(self):
        """Hide the suggestions list."""
        self.suggestions.hide()
    
    def center_on_screen(self):
        """Center the bar on the primary screen."""
        screen = QApplication.primaryScreen().geometry()
        x = (screen.width() - self.width()) // 2
        y = screen.height() // 3  # Upper third of screen
        self.move(x, y)
    
    def keyPressEvent(self, event: QKeyEvent):
        """Handle key events."""
        if event.key() == Qt.Key.Key_Escape:
            QApplication.quit()  # Actually quit the app, not just hide
        super().keyPressEvent(event)


def run_neural_bar(on_submit: Optional[Callable[[str], None]] = None):
    """Launch the Neural Bar as a standalone application."""
    app = QApplication(sys.argv)
    bar = NeuralBar(on_submit)
    bar.center_on_screen()
    bar.show()
    return app.exec()


if __name__ == "__main__":
    # Demo mode
    def demo_handler(text):
        print(f"Received: {text}")
    
    run_neural_bar(demo_handler)
