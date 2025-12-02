import torch
import os
import hashlib

class HyperionEngine:
    """
    The Core Neuro-Symbolic Engine of Project Hyperion.
    Uses Hyperdimensional Computing (HDC) to route user intent.
    """
    def __init__(self, dimension=10000, model_path="data/brain_states/cortex.pt"):
        self.D = dimension
        self.model_path = model_path
        
        # Ensure data directory exists
        os.makedirs(os.path.dirname(self.model_path), exist_ok=True)
        
        # 1. FIXED ENCODERS (The DNA)
        # Random seed ensures consistency across restarts
        torch.manual_seed(42) 
        
        # Alphabet for Text Encoding (a-z + space)
        self.alphabet = {chr(i): self._generate_hv() for i in range(97, 123)}
        self.alphabet[' '] = self._generate_hv()
        
        # 2. PLASTIC MEMORY (The Synapses)
        # Maps ACTION_NAME -> Summed Context Vector
        self.memory = {}
        
        # Load existing brain state
        self.load()

    def _generate_hv(self):
        """Generates a random bipolar hypervector (-1, 1)."""
        return torch.randint(0, 2, (self.D,)).float() * 2 - 1

    def _encode_text(self, text):
        """Turns text string into a Hypervector using Trigrams."""
        text = str(text).lower().strip()
        hv = torch.zeros(self.D)
        if len(text) < 3: return hv # Too short to encode
        
        # Sliding window trigrams
        for i in range(len(text) - 2):
            c1 = self.alphabet.get(text[i], torch.zeros(self.D))
            c2 = self.alphabet.get(text[i+1], torch.zeros(self.D))
            c3 = self.alphabet.get(text[i+2], torch.zeros(self.D))
            
            # Binding: A * roll(B) * roll(roll(C))
            trigram = c1 * torch.roll(c2, 1) * torch.roll(c3, 2)
            hv += trigram
            
        return hv.sign()

    def _get_context_vector(self, visual_tag, text_command):
        """
        Binds Vision + Language into a Context Situation.
        Visual Tag is hashed to a stable random vector on the fly.
        """
        # 1. Vision Vector (Stable SHA-256 hash, NOT Python's randomized hash())
        # This ensures "vscode" always produces the same vector across restarts
        hash_bytes = hashlib.sha256(visual_tag.encode('utf-8')).digest()
        seed = int.from_bytes(hash_bytes[:4], 'big')  # First 4 bytes -> stable int
        local_gen = torch.Generator().manual_seed(seed)
        v_vec = (torch.randint(0, 2, (self.D,), generator=local_gen).float() * 2 - 1)
        
        # 2. Text Vector
        t_vec = self._encode_text(text_command)
        
        # 3. Binding (Vision * Text)
        return (v_vec * t_vec).sign()

    def perceive(self, visual_tag, text_command, threshold=0.15):
        """
        The 'Inference' step. 
        Returns: (Action_Name, Confidence_Score)
        """
        if not self.memory:
            return "UNKNOWN", 0.0
            
        situation = self._get_context_vector(visual_tag, text_command)
        
        # Stack memories for fast matrix multiplication (Vectorized Search)
        action_names = list(self.memory.keys())
        memory_matrix = torch.stack(list(self.memory.values()))
        
        # Cosine Similarity check
        sims = torch.nn.functional.cosine_similarity(situation.unsqueeze(0), memory_matrix)
        
        best_idx = torch.argmax(sims).item()
        confidence = sims[best_idx].item()
        
        if confidence < threshold:
            return "UNCERTAIN", confidence
            
        return action_names[best_idx], confidence

    def learn(self, visual_tag, text_command, action_name):
        """
        Learns a new association (One-Shot).
        Adds the situation vector to the Action Prototype.
        """
        situation = self._get_context_vector(visual_tag, text_command)
        
        if action_name not in self.memory:
            self.memory[action_name] = torch.zeros(self.D)
            
        # Bundling: Add to prototype
        self.memory[action_name] += situation
        self.save()
        return True

    def correct(self, visual_tag, text_command, wrong_action, correct_action):
        """
        The Neuro-Surgery. Instantly fixes a mistake by unlearning the bad and learning the good.
        """
        situation = self._get_context_vector(visual_tag, text_command)
        
        # 1. Unlearn Wrong (Subtract)
        if wrong_action in self.memory:
            self.memory[wrong_action] -= situation
            
        # 2. Learn Correct (Add)
        if correct_action not in self.memory:
            self.memory[correct_action] = torch.zeros(self.D)
        self.memory[correct_action] += situation
        
        self.save()
        return True

    def save(self):
        """Persists the brain to disk."""
        torch.save(self.memory, self.model_path)

    def load(self):
        """Loads the brain if it exists."""
        if os.path.exists(self.model_path):
            try:
                self.memory = torch.load(self.model_path)
                print(f"Hyperion Cortex loaded: {len(self.memory)} action prototypes.")
            except Exception as e:
                print(f"Warning: Could not load existing brain. Starting fresh. ({e})")