# Project Hyperion 🧠

> ⚠️ **Note:** This is an ongoing research project. I'm sharing it to demonstrate my research and engineering skills for internship applications. Feedback and suggestions are welcome!

**A Human-Guided Adaptive System Using Hyperdimensional Computing**

[![Status](https://img.shields.io/badge/Status-In%20Progress-yellow)](https://github.com/CisnerosCodes/Hyperion)
[![Python](https://img.shields.io/badge/Python-3.11+-blue.svg)](https://www.python.org/downloads/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

## 🎯 Research Question

How can intelligent systems efficiently incorporate human feedback and experience to adapt in real-time—without requiring extensive retraining or large datasets?

## 📖 Background

Traditional machine learning systems require large amounts of situation-specific training data and struggle to adapt when conditions change. Humans, by contrast, can adjust to novel environments quickly and with minimal examples.

**Key Inspiration:**
- Hyperdimensional Computing (Kanerva, 2009)
- Human-in-the-loop machine learning
- One-shot learning paradigms
- Neuro-symbolic AI architectures

**The Innovation:** Implementing a **human-in-the-loop adaptation architecture** where:
- Users teach new behaviors through single demonstrations (one-shot learning)
- The system immediately incorporates corrections without retraining
- Adaptation happens locally and in real-time, reducing computational overhead

## 🧪 Core Approach: Hyperdimensional Computing

Unlike neural networks that require gradient descent and large datasets, Hyperion uses **Hyperdimensional Computing (HDC)**—a brain-inspired computational model based on high-dimensional vector algebra.

| Property | Traditional ML | Hyperion (HDC) |
|----------|----------------|----------------|
| Training Data Required | Thousands of examples | Single example |
| Adaptation Speed | Retraining needed | Immediate |
| Error Correction | Batch retraining | Real-time "neuro-surgery" |
| Computational Model | Gradient descent | Vector arithmetic |
| Memory Footprint | Large model weights | Compact vector prototypes |

### How It Works

1. **Encoding**: User commands and environmental context are encoded into 10,000-dimensional bipolar vectors
2. **Binding**: Multimodal inputs (vision + language) are combined through vector multiplication
3. **Association**: The system learns intent→action mappings through vector bundling
4. **Inference**: New inputs are matched against learned prototypes via cosine similarity
5. **Adaptation**: Human corrections instantly modify the vector space (add/subtract operations)

## 🏗️ Project Structure

```
hyperion/
├── src/
│   ├── cortex/           # 🧠 Cognitive Core (HDC Engine)
│   │   ├── engine.py         # Vector operations & inference
│   │   ├── memory.py         # Persistent knowledge storage
│   │   └── encoders.py       # Multimodal encoding (text, context)
│   ├── senses/           # 👁️ Input Processing
│   │   ├── vision.py         # Environmental context capture
│   │   └── language.py       # Natural language processing
│   ├── motor/            # 🤖 Action Execution
│   │   ├── scripts.py        # Local automation execution
│   │   ├── architect.py      # Dynamic tool generation
│   │   └── api_client.py     # External service integration
│   ├── ui/               # 💬 Human Interface
│   │   └── neural_bar.py     # Command input interface
│   └── main.py
├── data/brain_states/    # 💾 Persistent learned associations
├── tests/                # 🧪 Validation suite
└── notebooks/            # 📓 Research experiments
```

## 🔬 Key Capabilities

### One-Shot Learning
Users teach the system by providing a single example. No dataset collection, no training epochs—just demonstrate once.

```python
# User demonstrates: "In VS Code, when I say 'run tests', execute pytest"
engine.learn(context="vscode", command="run tests", action="EXECUTE_PYTEST")
# System immediately recognizes this pattern in future interactions
```

### Real-Time Correction ("Neuro-Surgery")
When the system makes a mistake, users can correct it instantly. The correction takes effect immediately without retraining.

```python
# System incorrectly triggers CLOSE_WINDOW
# User corrects: "No, that should be MINIMIZE_WINDOW"
engine.correct(context, command, wrong_action="CLOSE_WINDOW", correct_action="MINIMIZE_WINDOW")
# Correction is applied instantly via vector subtraction/addition
```

### Context-Aware Adaptation
The same command can trigger different actions based on environmental context, enabling intuitive adaptation across different situations.

```python
# "save" in VS Code → SAVE_FILE
# "save" in Photoshop → EXPORT_IMAGE
# "save" in Browser → BOOKMARK_PAGE
```

### Dynamic Skill Generation
For completely novel tasks, the system can generate new capabilities on-demand using LLM assistance, then learn to recognize when to use them.

## 🚀 Quick Start

### Prerequisites
- Python 3.11+
- Windows / macOS / Linux

### Installation

```bash
# Clone the repository
git clone https://github.com/CisnerosCodes/Hyperion.git
cd Hyperion

# Create virtual environment
python -m venv .venv
.venv\Scripts\activate      # Windows
# source .venv/bin/activate # macOS/Linux

# Install dependencies
pip install -r requirements.txt

# Launch the interface
python run_gui.py
```

### Interactive Demo

```bash
# Run the command-line interface
python src/main.py

# Example interaction:
# [HYPERION] > vscode: run tests
#    -> Perception: UNKNOWN (0.00)
#    [?] I am unsure. What should I do?
#    [TEACH] Action Name: RUN_PYTEST
#    [OK] Learned.

# Next time:
# [HYPERION] > vscode: execute tests
#    -> Perception: RUN_PYTEST (0.87)
#    [✓] Action executed successfully
```

## 🔧 Technical Details

### Vector Encoding
- **Dimensionality:** 10,000 bipolar components (-1, +1)
- **Text Encoding:** Trigram-based n-gram encoding with position binding
- **Context Encoding:** Stable SHA-256 hash mapping for environmental features
- **Multimodal Fusion:** Hadamard product (element-wise multiplication) for binding

### Similarity & Inference
- **Metric:** Cosine similarity between query and prototype vectors
- **Threshold:** Configurable confidence threshold (default: 0.15)
- **Disambiguation:** Highest similarity match above threshold

### Adaptation Operations
- **Learn:** `prototype += situation_vector` (bundling)
- **Unlearn:** `prototype -= situation_vector` (correction)
- **These operations happen in O(D) time** where D = dimensionality

## 🧪 Validation

```bash
# Run test suite
pytest tests/ -v

# Run with coverage
pytest tests/ --cov=src --cov-report=html
```

## 🔒 Privacy & Local Processing

All processing happens locally on the user's machine:
- No data sent to external servers (LLM integration is optional)
- Learned associations stored in local files
- Full user control over what the system learns and remembers
- Works completely offline

## 🎯 Future Directions

- [ ] Multimodal context expansion (audio, gesture recognition)
- [ ] Transfer learning across different users/environments
- [ ] Formal evaluation of adaptation efficiency vs. traditional approaches
- [ ] Integration with robotic systems for physical task adaptation
- [ ] Benchmarking against traditional ML adaptation approaches

## 📚 Key References

1. **Hyperdimensional Computing:** Kanerva, "Hyperdimensional Computing," Cognitive Computation, 2009
2. **NVSA Architecture:** Rahimi et al., "Neuro-Vector-Symbolic Architecture," Nature Machine Intelligence, 2022
3. **Human-in-the-Loop ML:** Amershi et al., "Power to the People: The Role of Humans in Interactive Machine Learning," AI Magazine, 2014

## 📄 License

MIT License - See [LICENSE](LICENSE) for details.

---

## 📊 Current Progress

| Component | Description | Status |
|-----------|-------------|--------|
| HDC Engine | Core vector operations & inference | ✅ Complete |
| One-Shot Learning | Learn from single examples | ✅ Complete |
| Neuro-Surgery | Real-time correction mechanism | ✅ Complete |
| Neural Bar UI | Floating command interface | ✅ Complete |
| Context Capture | Vision/environment sensing | 🔄 In Progress |
| Tool Architect | LLM-powered skill generation | 🔄 In Progress |
| Formal Evaluation | Benchmarking & metrics | 📋 Planned |

---

**Current Status:** 🟡 Active Development

**Last Updated:** January 2025

---

*Project Hyperion is an experimental research project exploring human-guided adaptation in intelligent systems.*

*Project Hyperion - Where Hyperdimensional Computing meets Human Intent*
