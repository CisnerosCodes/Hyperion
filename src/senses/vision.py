"""
VisionSense - Active window and screen monitoring.

The "Eyes" of Project Hyperion - watches the desktop environment
and encodes visual context for the Cortex.
"""

import pygetwindow as gw
import pyautogui
from typing import Dict, Any, Optional, Tuple


class VisionSense:
    """
    Vision input module for monitoring desktop state.
    
    Captures:
    - Active window information (title, position, size)
    - Screen regions and layouts
    - Mouse position context
    """
    
    def __init__(self):
        """Initialize the vision sense."""
        self._last_window: Optional[str] = None
        print("[Senses] VisionSense initialized")
    
    def get_active_window(self) -> Dict[str, Any]:
        """
        Get information about the currently active window.
        
        Returns:
            Dictionary with window title, position, and size
        """
        try:
            window = gw.getActiveWindow()
            if window is None:
                return {"title": "Desktop", "x": 0, "y": 0, "width": 0, "height": 0}
            
            return {
                "title": window.title,
                "x": window.left,
                "y": window.top,
                "width": window.width,
                "height": window.height
            }
        except Exception as e:
            return {"title": "Unknown", "error": str(e)}
    
    def get_mouse_position(self) -> Tuple[int, int]:
        """Get current mouse cursor position."""
        return pyautogui.position()
    
    def get_screen_size(self) -> Tuple[int, int]:
        """Get the primary screen resolution."""
        return pyautogui.size()
    
    def capture_context(self) -> Dict[str, Any]:
        """
        Capture complete visual context snapshot.
        
        Returns:
            Dictionary with all visual context information
        """
        window = self.get_active_window()
        mouse = self.get_mouse_position()
        screen = self.get_screen_size()
        
        # Detect window change
        window_changed = window.get("title") != self._last_window
        self._last_window = window.get("title")
        
        return {
            "active_window": window,
            "mouse_position": {"x": mouse[0], "y": mouse[1]},
            "screen_size": {"width": screen[0], "height": screen[1]},
            "window_changed": window_changed
        }
