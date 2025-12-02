"""
Encoders - HDC encoding strategies for different input modalities.

Implements "Compound Eye" vision encoding and N-Gram text encoding
for converting raw inputs into hyperdimensional vectors.
"""

import torch
import numpy as np
from typing import List, Optional


class CompoundEncoder:
    """
    Compound Eye Encoder for visual/spatial information.
    
    Encodes spatial layouts (like window positions, screen regions)
    into hypervectors using position-based binding.
    """
    
    def __init__(self, dimensions: int = 10000, 
                 grid_size: tuple = (10, 10),
                 device: str = "cpu"):
        """
        Initialize the Compound Eye encoder.
        
        Args:
            dimensions: Hypervector dimensionality
            grid_size: (rows, cols) grid resolution for spatial encoding
            device: Compute device
        """
        self.dimensions = dimensions
        self.grid_size = grid_size
        self.device = torch.device(device)
        
        # Pre-generate random position vectors for each grid cell
        self.position_vectors = self._generate_position_codebook()
    
    def _generate_position_codebook(self) -> torch.Tensor:
        """Generate random hypervectors for each grid position."""
        rows, cols = self.grid_size
        codebook = torch.randint(
            0, 2, 
            (rows * cols, self.dimensions),
            device=self.device
        ).float() * 2 - 1  # Convert to bipolar (-1, +1)
        return codebook
    
    def encode(self, spatial_data: np.ndarray) -> torch.Tensor:
        """
        Encode spatial data into a hypervector.
        
        Args:
            spatial_data: 2D array representing spatial features
            
        Returns:
            Bundled hypervector representing the spatial layout
        """
        # TODO: Implement spatial encoding
        # 1. Map spatial_data to grid positions
        # 2. Bind feature values with position vectors
        # 3. Bundle all bound vectors
        
        raise NotImplementedError("Paste your compound eye encoding here")


class NGramEncoder:
    """
    N-Gram Encoder for text/sequence information.
    
    Encodes text into hypervectors using character-level n-grams
    with position encoding.
    """
    
    def __init__(self, dimensions: int = 10000,
                 n: int = 3,
                 device: str = "cpu"):
        """
        Initialize the N-Gram encoder.
        
        Args:
            dimensions: Hypervector dimensionality
            n: N-gram size (default trigrams)
            device: Compute device
        """
        self.dimensions = dimensions
        self.n = n
        self.device = torch.device(device)
        
        # Character codebook (ASCII printable range)
        self.char_vectors = self._generate_char_codebook()
    
    def _generate_char_codebook(self) -> dict:
        """Generate random hypervectors for each character."""
        codebook = {}
        for i in range(32, 127):  # Printable ASCII
            char = chr(i)
            codebook[char] = torch.randint(
                0, 2,
                (self.dimensions,),
                device=self.device
            ).float() * 2 - 1
        return codebook
    
    def _permute(self, vector: torch.Tensor, shifts: int) -> torch.Tensor:
        """Circular permutation for position encoding."""
        return torch.roll(vector, shifts=shifts)
    
    def encode(self, text: str) -> torch.Tensor:
        """
        Encode text into a hypervector using n-grams.
        
        Args:
            text: Input text string
            
        Returns:
            Bundled hypervector representing the text
        """
        # TODO: Implement n-gram encoding
        # 1. Extract n-grams from text
        # 2. For each n-gram: bind character vectors with position shifts
        # 3. Bundle all n-gram vectors
        
        raise NotImplementedError("Paste your n-gram encoding here")
    
    def encode_batch(self, texts: List[str]) -> torch.Tensor:
        """Encode multiple texts into a batch of hypervectors."""
        return torch.stack([self.encode(t) for t in texts])
