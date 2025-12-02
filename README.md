# 🧠 Project Hyperion

> A privacy-first "Neuro-Symbolic Operating Layer" for desktop computers using Hyperdimensional Computing (HDC).

## 🌟 Vision

Unlike standard chatbots, Hyperion is a **local, privacy-first "Grand Central Station"** that routes user intent to the correct tool (Scripts, LLMs, or OS actions) using pure vector mathematics - no neural networks required.

## 🏗️ Architecture

```
hyperion/
├── src/
│   ├── cortex/      # 🧠 The HDC Brain
│   │   ├── engine.py     # Core Vector Engine
│   │   ├── memory.py     # Persistence & Neuro-Surgery
│   │   └── encoders.py   # Compound Eye & N-Gram encoders
│   ├── senses/      # 👁️ Input Modules
│   │   ├── vision.py     # Active Window/Screen watchers
│   │   └── language.py   # Text normalization
│   ├── motor/       # 🤖 Output Modules
│   │   ├── scripts.py    # Local Python/Bash execution
│   │   └── api_client.py # External LLM connections
│   ├── ui/          # 💬 User Interface
│   │   └── neural_bar.py # Floating Spotlight-style bar
│   └── main.py      # Entry Point
├── data/brain_states/   # 💾 Persistent memory models
├── tests/               # 🧪 Unit tests
└── notebooks/           # 📓 Research experiments
```

## 🚀 Quick Start

### Prerequisites
- Python 3.11+
- Windows/macOS/Linux

### Installation

```bash
# Clone the repository
git clone https://github.com/CisnerosCodes/Hyperion.git
cd Hyperion

# Create and activate virtual environment
python -m venv .venv
.venv\Scripts\activate  # Windows
# source .venv/bin/activate  # macOS/Linux

# Install dependencies
pip install -r requirements.txt

# Configure environment (optional - for LLM-powered tool generation)
cp .env.example .env
# Edit .env and add your VERTEX_PROJECT_ID

# Run the Neural Bar (main GUI)
python run_gui.py
```

## 🔬 Key Technologies

### Hyperdimensional Computing (HDC)
- **10,000-dimensional** bipolar vectors
- **One-shot learning** - learn from single examples
- **Real-time self-correction** - "Neuro-Surgery" capability
- **Pure vector math** - no backpropagation, no gradients

### Core Capabilities
| Capability | Description |
|------------|-------------|
| **Multimodal Binding** | Combine vision + text into unified representations |
| **Intent Classification** | Route commands to appropriate handlers |
| **Contextual Memory** | Learn and recall based on environment context |
| **Self-Correction** | Adjust behavior in real-time when wrong |

## 📖 Usage

```python
from src.cortex import HyperionEngine
from src.senses import VisionSense, LanguageSense

# Initialize the brain
engine = HyperionEngine(dimensions=10000)

# Perceive and act
context = vision.capture_context()
action, confidence = engine.perceive("user_command", user_input)

# Learn from corrections
engine.learn("user_command", user_input, correct_action)
```

## 🧪 Testing

```bash
pytest tests/ -v
```

## 🔒 Privacy First

- **100% Local Processing** - No data leaves your machine
- **No Cloud Dependencies** - Works completely offline
- **Transparent Memory** - Inspect and modify stored patterns
- **User-Controlled Learning** - You decide what it remembers

## 📜 License

MIT License - See LICENSE file for details.

---

*Project Hyperion - Where Hyperdimensional Computing meets Human Intent*
