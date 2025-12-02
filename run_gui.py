"""
Hyperion GUI Launcher
The main entry point for the Neural Bar interface.
"""

import sys
import os
from PyQt6.QtWidgets import QApplication
from PyQt6.QtCore import QTimer

# Add project root to path so imports work
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

from ui.neural_bar import NeuralBar
from cortex.engine import HyperionEngine
from motor.scripts import execute_action
from motor.architect import HyperionArchitect

try:
    import pygetwindow as gw
except ImportError:
    gw = None


# Window title to ignore (our own window)
NEURAL_BAR_TITLE = "Hyperion Neural Bar"


class HyperionController:
    """
    The Controller: Connects the Brain, Eyes, and Hands.
    """
    
    def __init__(self):
        # 1. Initialize Components
        self.app = QApplication(sys.argv)
        self.brain = HyperionEngine()
        self.architect = HyperionArchitect()  # The tool generator
        self.view = NeuralBar(on_submit=self.handle_input)
        
        # 2. State Management
        self.learning_mode = False
        self.last_context = "desktop"
        self.last_command = ""
        self.captured_context = "desktop"  # Last known EXTERNAL window context (lowercase)
        self.target_window = None          # The actual window OBJECT for focus restoration
        
        # 3. Start "The Eye" (Window Watcher)
        # Continuously captures external window context every 100ms
        self.timer = QTimer()
        self.timer.timeout.connect(self.update_context)
        self.timer.start(100)
        
        # 4. Center and show
        self.view.center_on_screen()
        self.view.show()

    def update_context(self):
        """
        The Eye: Continuously watches for the active external window.
        Captures BOTH the context string AND the window object.
        """
        if not gw:
            return
            
        try:
            win = gw.getActiveWindow()
            if win and win.title:
                # Only capture if it's NOT our Neural Bar
                if win.title != NEURAL_BAR_TITLE:
                    self.captured_context = win.title.lower()
                    self.target_window = win  # Lock onto the target object
        except Exception:
            pass
        
        # Update status bar (unless in teaching mode)
        if not self.learning_mode:
            self.view.set_status(f"👁 Context: {self.captured_context[:50]}")
            
    def handle_input(self, text: str):
        """Main Loop: User hits Enter."""
        
        # A. TEACHING MODE
        if self.learning_mode:
            new_action = text.upper().strip()
            if new_action:
                self.brain.learn(self.last_context, self.last_command, new_action)
                self.view.set_status(f"✅ Learned: {self.last_command} → {new_action}")
            else:
                self.view.set_status("❌ Cancelled learning")
            
            self.view.input_field.setPlaceholderText("What would you like to do?")
            self.learning_mode = False
            return

        # B. NORMAL MODE
        context = self.captured_context  # Use the pre-captured context
        
        # 1. PERCEIVE
        action, confidence = self.brain.perceive(context, text)
        
        # 2. DECIDE
        if action in ("UNKNOWN", "UNCERTAIN"):
            # ===========================================
            # ARCHITECT MODE: Try to auto-generate a tool
            # ===========================================
            self.view.set_status("🏗️ Architecting solution...")
            self.app.processEvents()  # Update UI immediately
            
            # Ask the Architect to invent a tool
            new_action, code = self.architect.invent_tool(text, context)
            
            if new_action and code:
                # Save the generated tool
                tool_path = self.architect.save_tool(new_action, code)
                
                if tool_path:
                    self.view.set_status(f"⚡ Generated: {new_action}")
                    self.app.processEvents()
                    
                    # Execute immediately
                    self.view.hide()
                    success = execute_action(new_action, target_window=self.target_window)
                    self.view.show()
                    self.view.center_on_screen()
                    
                    if success:
                        # Auto-teach the brain for next time
                        self.brain.learn(context, text, new_action)
                        self.view.set_status(f"🧠 Auto-Learned: {new_action}")
                    else:
                        self.view.set_status(f"⚠️ Tool failed: {new_action}")
                else:
                    self.view.set_status("❌ Failed to save tool")
            else:
                # Architect couldn't generate - fall back to manual teaching
                self.learning_mode = True
                self.last_context = context
                self.last_command = text
                
                self.view.set_status(f"❓ Unknown. Type ACTION NAME to teach:")
                self.view.input_field.setPlaceholderText("e.g. REFRESH_PAGE, LAUNCH_SPOTIFY")
            
        else:
            # 3. ACT
            self.view.set_status(f"🚀 Executing: {action}...")
            
            # HIDE the Neural Bar first - this often restores focus naturally
            self.view.hide()
            
            # Execute with the target window object
            success = execute_action(action, target_window=self.target_window)
            
            # Show again after execution
            self.view.show()
            self.view.center_on_screen()
            
            if success:
                self.view.set_status(f"✅ {action} ({confidence:.2f})")
            else:
                self.view.set_status(f"⚠️ No handler for: {action}")

    def run(self) -> int:
        """Start the application event loop."""
        return self.app.exec()


if __name__ == "__main__":
    print("--- HYPERION NEURAL BAR ---")
    controller = HyperionController()
    sys.exit(controller.run())
