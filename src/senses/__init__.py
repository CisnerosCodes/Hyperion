"""
Senses Module - The Eyes and Ears of Project Hyperion.
Handles all input perception from the environment.
"""

from .vision import VisionSense
from .language import LanguageSense

__all__ = ["VisionSense", "LanguageSense"]
