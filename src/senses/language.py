"""
LanguageSense - Text normalization and processing.

The "Ears" of Project Hyperion - processes natural language input
for encoding by the Cortex.
"""

import re
from typing import List, Optional


class LanguageSense:
    """
    Language input module for text processing.
    
    Handles:
    - Text normalization
    - Tokenization
    - Intent signal extraction
    """
    
    def __init__(self):
        """Initialize the language sense."""
        self._command_patterns = self._load_command_patterns()
        print("[Senses] LanguageSense initialized")
    
    def _load_command_patterns(self) -> dict:
        """Load common command pattern templates."""
        return {
            "open": r"(?:open|launch|start|run)\s+(.+)",
            "search": r"(?:search|find|look for)\s+(.+)",
            "create": r"(?:create|make|new)\s+(.+)",
            "close": r"(?:close|exit|quit)\s+(.+)",
        }
    
    def normalize(self, text: str) -> str:
        """
        Normalize text for consistent encoding.
        
        Args:
            text: Raw input text
            
        Returns:
            Normalized text (lowercase, trimmed, cleaned)
        """
        # Lowercase
        text = text.lower().strip()
        
        # Remove extra whitespace
        text = re.sub(r'\s+', ' ', text)
        
        # Remove special characters (keep alphanumeric and spaces)
        text = re.sub(r'[^\w\s]', '', text)
        
        return text
    
    def tokenize(self, text: str) -> List[str]:
        """Split text into tokens."""
        return self.normalize(text).split()
    
    def extract_intent_signals(self, text: str) -> dict:
        """
        Extract intent signals from text.
        
        Returns:
            Dictionary with detected intent type and extracted entities
        """
        normalized = self.normalize(text)
        
        for intent_type, pattern in self._command_patterns.items():
            match = re.search(pattern, normalized)
            if match:
                return {
                    "intent": intent_type,
                    "entity": match.group(1).strip(),
                    "confidence": 0.8  # Pattern match confidence
                }
        
        return {
            "intent": "unknown",
            "entity": normalized,
            "confidence": 0.0
        }
