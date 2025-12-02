"""
Tests for the Cortex (HDC Brain) module.
"""

import pytest
import torch
from src.cortex import HyperionEngine, MemoryStore, CompoundEncoder, NGramEncoder


class TestHyperionEngine:
    """Tests for the HyperionEngine class."""
    
    def test_engine_initialization(self):
        """Test that the engine initializes with correct dimensions."""
        engine = HyperionEngine(dimensions=10000)
        assert engine.dimensions == 10000
        assert engine._initialized is True
        assert len(engine.memory) == 0
    
    def test_engine_custom_dimensions(self):
        """Test engine with custom dimensions."""
        engine = HyperionEngine(dimensions=5000)
        assert engine.dimensions == 5000
    
    def test_forget_nonexistent_action(self):
        """Test forgetting an action that doesn't exist."""
        engine = HyperionEngine()
        result = engine.forget("nonexistent_action")
        assert result is False
    
    def test_forget_existing_action(self):
        """Test forgetting an action that exists."""
        engine = HyperionEngine()
        # Manually add an action to memory
        engine.memory["test_action"] = torch.randn(engine.dimensions)
        
        result = engine.forget("test_action")
        assert result is True
        assert "test_action" not in engine.memory


class TestMemoryStore:
    """Tests for the MemoryStore class."""
    
    def test_memory_store_initialization(self, tmp_path):
        """Test memory store initializes correctly."""
        store = MemoryStore(storage_path=str(tmp_path / "brain_states"))
        assert store.storage_path.exists()
    
    def test_save_and_load_memory(self, tmp_path):
        """Test saving and loading memory states."""
        store = MemoryStore(storage_path=str(tmp_path / "brain_states"))
        
        # Create test memory
        test_memory = {
            "action1": torch.randn(100),
            "action2": torch.randn(100)
        }
        
        # Save
        filepath = store.save(test_memory, name="test_state")
        assert "test_state.pt" in filepath
        
        # Load
        loaded = store.load("test_state")
        assert "action1" in loaded
        assert "action2" in loaded
    
    def test_list_states(self, tmp_path):
        """Test listing available states."""
        store = MemoryStore(storage_path=str(tmp_path / "brain_states"))
        
        # Save a few states
        store.save({"a": torch.randn(10)}, name="state1")
        store.save({"b": torch.randn(10)}, name="state2")
        
        states = store.list_states()
        assert "state1" in states
        assert "state2" in states


class TestEncoders:
    """Tests for the encoder classes."""
    
    def test_compound_encoder_initialization(self):
        """Test CompoundEncoder initializes correctly."""
        encoder = CompoundEncoder(dimensions=10000, grid_size=(10, 10))
        assert encoder.dimensions == 10000
        assert encoder.grid_size == (10, 10)
        assert encoder.position_vectors.shape == (100, 10000)
    
    def test_ngram_encoder_initialization(self):
        """Test NGramEncoder initializes correctly."""
        encoder = NGramEncoder(dimensions=10000, n=3)
        assert encoder.dimensions == 10000
        assert encoder.n == 3
        assert len(encoder.char_vectors) > 0
    
    def test_ngram_permute(self):
        """Test the permutation operation."""
        encoder = NGramEncoder(dimensions=100)
        vector = torch.ones(100)
        vector[0] = 5.0  # Mark first position
        
        permuted = encoder._permute(vector, shifts=1)
        assert permuted[-1] == 5.0  # Should have shifted


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
