"""
HyperionArchitect - Just-in-Time Skill Generation

The "Architect" module that generates new tools on-demand using LLM.
When the Brain doesn't know how to handle a command, the Architect
writes Python code to solve it, saves it as a reusable tool, and
teaches the Brain to recognize it in the future.

Uses Google Vertex AI with Claude claude-opus-4-5 for code generation.
"""

import os
import re
from pathlib import Path
from typing import Tuple, Optional
from datetime import datetime

# Vertex AI Claude client
try:
    from anthropic import AnthropicVertex
    VERTEX_AVAILABLE = True
except ImportError:
    VERTEX_AVAILABLE = False
    print("[Architect] Warning: anthropic[vertex] not installed. Run: pip install anthropic[vertex] google-cloud-aiplatform")


# =============================================================================
# CONFIGURATION - Set via environment variables or .env file
# =============================================================================
# Required: Set VERTEX_PROJECT_ID environment variable with your Google Cloud Project ID
# To find your Project ID:
# 1. Go to https://console.cloud.google.com/
# 2. Click the project dropdown at the top of the page
# 3. Your Project ID is shown in the "ID" column (e.g., "my-project-123456")
# 4. Or run: gcloud config get-value project
# =============================================================================
VERTEX_PROJECT_ID = os.environ.get("VERTEX_PROJECT_ID", "")  # Set via environment variable
VERTEX_REGION = os.environ.get("VERTEX_REGION", "us-east5")  # Claude is available in us-east5
VERTEX_MODEL = os.environ.get("VERTEX_MODEL", "claude-opus-4-5@20251101")  # Claude claude-opus-4-5 on Vertex


class HyperionArchitect:
    """
    The Architect: Generates Python tools from natural language intent.
    
    Flow:
    1. User says "clean my desktop"
    2. Brain returns UNKNOWN
    3. Architect generates Python code to clean desktop
    4. Code is saved as a reusable tool
    5. Brain learns the association
    """
    
    def __init__(self, tools_dir: str = "src/motor/generated_tools"):
        """
        Initialize the Architect.
        
        Args:
            tools_dir: Directory where generated tools are saved
        """
        self.tools_dir = Path(tools_dir)
        self.tools_dir.mkdir(parents=True, exist_ok=True)
        
        # Create __init__.py if it doesn't exist
        init_file = self.tools_dir / "__init__.py"
        if not init_file.exists():
            init_file.write_text('"""Auto-generated tools by HyperionArchitect."""\n')
        
        print(f"[Architect] Initialized. Tools dir: {self.tools_dir}")
    
    def invent_tool(self, user_intent: str, context: str) -> Tuple[Optional[str], Optional[str]]:
        """
        Generate a new tool based on user intent using Claude on Vertex AI.
        
        Args:
            user_intent: What the user wants to do (e.g., "clean my desktop")
            context: The current context (e.g., window title)
            
        Returns:
            Tuple of (action_name, python_code) or (None, None) if cannot generate
        """
        
        # Check if Vertex AI is available
        if not VERTEX_AVAILABLE:
            print("[Architect] Vertex AI not available, falling back to mocks")
            return self._fallback_mock(user_intent, context)
        
        if VERTEX_PROJECT_ID == "YOUR_PROJECT_ID":
            print("[Architect] Project ID not configured, falling back to mocks")
            print("[Architect] Update VERTEX_PROJECT_ID in src/motor/architect.py")
            return self._fallback_mock(user_intent, context)
        
        try:
            # Initialize Vertex AI Claude client
            client = AnthropicVertex(
                region=VERTEX_REGION,
                project_id=VERTEX_PROJECT_ID
            )
            
            # System prompt for code generation
            system_prompt = """You are a Python code generator for a desktop automation system called Hyperion.

When given a user intent, generate a Python script that accomplishes the task.

RULES:
1. The script MUST have a function called `run_task()` as the entry point
2. Use only standard library modules when possible (os, shutil, pathlib, subprocess)
3. For GUI automation, you may use pyautogui (assume it's installed)
4. Include error handling with try/except
5. Print status messages prefixed with the action name
6. Return a dictionary with results

OUTPUT FORMAT:
First line: ACTION_NAME (e.g., CLEAN_DESKTOP, ORGANIZE_FILES)
Then: The complete Python code wrapped in ```python ... ```

Example output:
TAKE_SCREENSHOT
```python
\"\"\"Auto-generated tool: TAKE_SCREENSHOT\"\"\"
import pyautogui
from pathlib import Path
from datetime import datetime

def run_task():
    filepath = Path.home() / "Desktop" / f"screenshot_{datetime.now():%Y%m%d_%H%M%S}.png"
    pyautogui.screenshot(str(filepath))
    print(f"[TAKE_SCREENSHOT] Saved: {filepath}")
    return {"saved": str(filepath)}

if __name__ == "__main__":
    run_task()
```"""

            # Make the API call
            print(f"[Architect] Asking Claude to generate tool for: {user_intent}")
            
            message = client.messages.create(
                model=VERTEX_MODEL,
                max_tokens=2048,
                messages=[
                    {
                        "role": "user",
                        "content": f"Context: User is working in '{context}'\n\nUser intent: {user_intent}\n\nGenerate a Python tool to accomplish this task."
                    }
                ],
                system=system_prompt
            )
            
            # Extract response
            response_text = message.content[0].text
            
            # Parse action name (first line)
            lines = response_text.strip().split('\n')
            action_name = lines[0].strip().upper()
            action_name = re.sub(r'[^A-Z0-9_]', '', action_name)
            
            # Extract code from markdown block
            code_match = re.search(r'```python\s*(.*?)\s*```', response_text, re.DOTALL)
            if code_match:
                code = code_match.group(1).strip()
                print(f"[Architect] Generated: {action_name} ({len(code)} chars)")
                return action_name, code
            else:
                print("[Architect] Could not extract code from response")
                return None, None
                
        except Exception as e:
            print(f"[Architect] Vertex AI error: {e}")
            print("[Architect] Falling back to mock responses")
            return self._fallback_mock(user_intent, context)
    
    def _fallback_mock(self, user_intent: str, context: str) -> Tuple[Optional[str], Optional[str]]:
        """Fallback to mock responses when Vertex AI is unavailable."""
        intent_lower = user_intent.lower()
        
        # Mock: Clean Desktop
        if "clean" in intent_lower and "desktop" in intent_lower:
            return self._generate_clean_desktop_tool()
        
        # Mock: Organize Downloads
        if "organize" in intent_lower and "download" in intent_lower:
            return self._generate_organize_downloads_tool()
        
        # Mock: Take Screenshot
        if "screenshot" in intent_lower or ("screen" in intent_lower and "shot" in intent_lower):
            return self._generate_screenshot_tool()
        
        # Mock: Empty Trash/Recycle Bin
        if "empty" in intent_lower and ("trash" in intent_lower or "recycle" in intent_lower):
            return self._generate_empty_trash_tool()
        
        # Mock: List Running Processes
        if "process" in intent_lower or "running" in intent_lower:
            return self._generate_list_processes_tool()
        
        # No matching mock
        print(f"[Architect] No mock available for: {user_intent}")
        return None, None
    
    def _generate_clean_desktop_tool(self) -> Tuple[str, str]:
        """Generate a tool to clean the desktop by moving files to archive."""
        action_name = "CLEAN_DESKTOP"
        code = '''"""
Auto-generated tool: CLEAN_DESKTOP
Moves files from Desktop to an organized archive folder.
Generated by HyperionArchitect.
"""

import os
import shutil
from pathlib import Path
from datetime import datetime

def run_task():
    """
    Entry point for the tool.
    Moves all files (not folders) from Desktop to an Archive folder,
    organized by date.
    """
    # Get Desktop path
    desktop = Path.home() / "Desktop"
    
    # Create archive folder
    archive_base = Path.home() / "Desktop_Archive"
    today = datetime.now().strftime("%Y-%m-%d")
    archive = archive_base / today
    archive.mkdir(parents=True, exist_ok=True)
    
    moved_count = 0
    skipped = []
    
    # Move files (not directories)
    for item in desktop.iterdir():
        # Skip directories and hidden files
        if item.is_dir() or item.name.startswith("."):
            continue
        
        # Skip the archive folder itself if on desktop
        if "Archive" in item.name:
            continue
            
        try:
            dest = archive / item.name
            # Handle duplicates
            if dest.exists():
                stem = item.stem
                suffix = item.suffix
                counter = 1
                while dest.exists():
                    dest = archive / f"{stem}_{counter}{suffix}"
                    counter += 1
            
            shutil.move(str(item), str(dest))
            moved_count += 1
            print(f"   Moved: {item.name}")
        except Exception as e:
            skipped.append((item.name, str(e)))
    
    print(f"\\n[CLEAN_DESKTOP] Complete: {moved_count} files moved to {archive}")
    if skipped:
        print(f"[CLEAN_DESKTOP] Skipped {len(skipped)} files due to errors")
    
    return {"moved": moved_count, "archive": str(archive)}

if __name__ == "__main__":
    run_task()
'''
        return action_name, code
    
    def _generate_organize_downloads_tool(self) -> Tuple[str, str]:
        """Generate a tool to organize downloads by file type."""
        action_name = "ORGANIZE_DOWNLOADS"
        code = '''"""
Auto-generated tool: ORGANIZE_DOWNLOADS
Organizes Downloads folder by file type.
Generated by HyperionArchitect.
"""

import os
import shutil
from pathlib import Path

def run_task():
    """
    Organizes Downloads folder by moving files into type-based subfolders.
    """
    downloads = Path.home() / "Downloads"
    
    # File type categories
    categories = {
        "Images": [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".svg", ".webp"],
        "Documents": [".pdf", ".doc", ".docx", ".txt", ".xls", ".xlsx", ".ppt", ".pptx"],
        "Videos": [".mp4", ".avi", ".mkv", ".mov", ".wmv"],
        "Audio": [".mp3", ".wav", ".flac", ".aac", ".ogg"],
        "Archives": [".zip", ".rar", ".7z", ".tar", ".gz"],
        "Code": [".py", ".js", ".html", ".css", ".json", ".xml"],
        "Installers": [".exe", ".msi", ".dmg"],
    }
    
    moved_count = 0
    
    for item in downloads.iterdir():
        if item.is_dir():
            continue
            
        suffix = item.suffix.lower()
        
        # Find category
        target_folder = None
        for category, extensions in categories.items():
            if suffix in extensions:
                target_folder = downloads / category
                break
        
        if target_folder is None:
            target_folder = downloads / "Other"
        
        target_folder.mkdir(exist_ok=True)
        
        try:
            dest = target_folder / item.name
            if not dest.exists():
                shutil.move(str(item), str(dest))
                moved_count += 1
                print(f"   Moved: {item.name} -> {target_folder.name}/")
        except Exception as e:
            print(f"   Error moving {item.name}: {e}")
    
    print(f"\\n[ORGANIZE_DOWNLOADS] Complete: {moved_count} files organized")
    return {"moved": moved_count}

if __name__ == "__main__":
    run_task()
'''
        return action_name, code
    
    def _generate_screenshot_tool(self) -> Tuple[str, str]:
        """Generate a tool to take a screenshot."""
        action_name = "TAKE_SCREENSHOT"
        code = '''"""
Auto-generated tool: TAKE_SCREENSHOT
Takes a screenshot and saves it to Desktop.
Generated by HyperionArchitect.
"""

from pathlib import Path
from datetime import datetime

def run_task():
    """
    Takes a screenshot of the entire screen and saves to Desktop.
    """
    try:
        import pyautogui
        
        # Generate filename with timestamp
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"screenshot_{timestamp}.png"
        filepath = Path.home() / "Desktop" / filename
        
        # Take screenshot
        screenshot = pyautogui.screenshot()
        screenshot.save(str(filepath))
        
        print(f"[TAKE_SCREENSHOT] Saved: {filepath}")
        return {"saved": str(filepath)}
        
    except ImportError:
        print("[TAKE_SCREENSHOT] Error: pyautogui not installed")
        return {"error": "pyautogui required"}

if __name__ == "__main__":
    run_task()
'''
        return action_name, code
    
    def _generate_empty_trash_tool(self) -> Tuple[str, str]:
        """Generate a tool to empty the recycle bin."""
        action_name = "EMPTY_TRASH"
        code = '''"""
Auto-generated tool: EMPTY_TRASH
Empties the Windows Recycle Bin.
Generated by HyperionArchitect.
"""

import ctypes
from ctypes import wintypes

def run_task():
    """
    Empties the Windows Recycle Bin.
    """
    try:
        # Windows API call to empty recycle bin
        # Flags: SHERB_NOCONFIRMATION | SHERB_NOPROGRESSUI | SHERB_NOSOUND
        SHERB_NOCONFIRMATION = 0x00000001
        SHERB_NOPROGRESSUI = 0x00000002
        SHERB_NOSOUND = 0x00000004
        
        flags = SHERB_NOCONFIRMATION | SHERB_NOPROGRESSUI | SHERB_NOSOUND
        
        result = ctypes.windll.shell32.SHEmptyRecycleBinW(None, None, flags)
        
        if result == 0:
            print("[EMPTY_TRASH] Recycle Bin emptied successfully")
            return {"success": True}
        else:
            print(f"[EMPTY_TRASH] Already empty or error: {result}")
            return {"success": True, "note": "May have been empty"}
            
    except Exception as e:
        print(f"[EMPTY_TRASH] Error: {e}")
        return {"error": str(e)}

if __name__ == "__main__":
    run_task()
'''
        return action_name, code
    
    def _generate_list_processes_tool(self) -> Tuple[str, str]:
        """Generate a tool to list running processes."""
        action_name = "LIST_PROCESSES"
        code = '''"""
Auto-generated tool: LIST_PROCESSES
Lists top running processes by memory usage.
Generated by HyperionArchitect.
"""

import subprocess

def run_task():
    """
    Lists the top 10 running processes by memory usage.
    """
    try:
        # Use tasklist on Windows
        result = subprocess.run(
            ["tasklist", "/FO", "CSV", "/NH"],
            capture_output=True,
            text=True
        )
        
        lines = result.stdout.strip().split("\\n")
        processes = []
        
        for line in lines[:20]:  # Top 20
            parts = line.replace('"', '').split(',')
            if len(parts) >= 5:
                name = parts[0]
                mem = parts[4].replace(' K', '').replace(',', '')
                try:
                    processes.append((name, int(mem)))
                except:
                    pass
        
        # Sort by memory
        processes.sort(key=lambda x: x[1], reverse=True)
        
        print("\\n[LIST_PROCESSES] Top processes by memory:")
        print("-" * 40)
        for name, mem in processes[:10]:
            mem_mb = mem / 1024
            print(f"   {name:<30} {mem_mb:>8.1f} MB")
        
        return {"processes": processes[:10]}
        
    except Exception as e:
        print(f"[LIST_PROCESSES] Error: {e}")
        return {"error": str(e)}

if __name__ == "__main__":
    run_task()
'''
        return action_name, code
    
    def save_tool(self, action_name: str, code: str) -> Optional[str]:
        """
        Save generated code as a reusable tool.
        
        Args:
            action_name: The action name (e.g., CLEAN_DESKTOP)
            code: The Python code to save
            
        Returns:
            The file path where the tool was saved, or None on error
        """
        try:
            # Sanitize action name for filename
            safe_name = re.sub(r'[^A-Z0-9_]', '', action_name.upper())
            filename = f"{safe_name}.py"
            filepath = self.tools_dir / filename
            
            # Write the code
            filepath.write_text(code)
            
            print(f"[Architect] Saved tool: {filepath}")
            return str(filepath)
            
        except Exception as e:
            print(f"[Architect] Failed to save tool: {e}")
            return None
    
    def list_tools(self) -> list:
        """List all available generated tools."""
        tools = []
        for f in self.tools_dir.glob("*.py"):
            if f.name != "__init__.py":
                tools.append(f.stem)
        return tools
    
    def delete_tool(self, action_name: str) -> bool:
        """Delete a generated tool."""
        try:
            safe_name = re.sub(r'[^A-Z0-9_]', '', action_name.upper())
            filepath = self.tools_dir / f"{safe_name}.py"
            if filepath.exists():
                filepath.unlink()
                print(f"[Architect] Deleted tool: {action_name}")
                return True
            return False
        except Exception as e:
            print(f"[Architect] Failed to delete tool: {e}")
            return False
