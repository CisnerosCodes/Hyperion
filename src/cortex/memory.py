"""
MemoryStore - Persistence and Neuro-Surgery logic for HDC memory.

Handles saving, loading, and surgical modifications to the
hypervector memory space.
"""

import torch
from pathlib import Path
from typing import Dict, Optional
from datetime import datetime


class MemoryStore:
    """
    Persistent storage for HDC memory states.
    
    Manages brain states stored as .pt files in the data/brain_states directory.
    """
    
    def __init__(self, storage_path: str = "data/brain_states"):
        """
        Initialize the memory store.
        
        Args:
            storage_path: Directory path for storing brain states
        """
        self.storage_path = Path(storage_path)
        self.storage_path.mkdir(parents=True, exist_ok=True)
        self.current_state: Optional[str] = None
    
    def save(self, memory: Dict[str, torch.Tensor], 
             name: Optional[str] = None) -> str:
        """
        Save a memory state to disk.
        
        Args:
            memory: Dictionary of prototype vectors
            name: Optional name for the state (auto-generated if None)
            
        Returns:
            The filepath where the state was saved
        """
        if name is None:
            name = f"brain_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
        
        filepath = self.storage_path / f"{name}.pt"
        torch.save(memory, filepath)
        self.current_state = str(filepath)
        
        print(f"[Memory] Saved state: {filepath}")
        return str(filepath)
    
    def load(self, name: str) -> Dict[str, torch.Tensor]:
        """
        Load a memory state from disk.
        
        Args:
            name: Name of the state to load (without .pt extension)
            
        Returns:
            Dictionary of prototype vectors
        """
        filepath = self.storage_path / f"{name}.pt"
        if not filepath.exists():
            raise FileNotFoundError(f"Brain state not found: {filepath}")
        
        memory = torch.load(filepath)
        self.current_state = str(filepath)
        
        print(f"[Memory] Loaded state: {filepath}")
        return memory
    
    def list_states(self) -> list:
        """List all available brain states."""
        return [f.stem for f in self.storage_path.glob("*.pt")]
    
    def delete_state(self, name: str) -> bool:
        """Delete a brain state from disk."""
        filepath = self.storage_path / f"{name}.pt"
        if filepath.exists():
            filepath.unlink()
            print(f"[Memory] Deleted state: {name}")
            return True
        return False
