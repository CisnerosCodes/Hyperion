<!-- Project Hyperion - Neuro-Symbolic Operating Layer -->
# Project Hyperion

A privacy-first "Neuro-Symbolic Operating Layer" for desktop computers using Hyperdimensional Computing (HDC).

## Architecture
- **Cortex**: HDC Vector Engine (brain logic)
- **Senses**: Input modules (vision, language)
- **Motor**: Output modules (scripts, API clients)
- **UI**: Neural Bar (PyQt6 floating interface)

## Development Guidelines
- Use pure vector math for HDC operations (no neural nets)
- Follow biological naming conventions for modules
- Prioritize privacy and local processing
- Support one-shot learning and real-time self-correction

## Tech Stack
- Python 3.11+
- PyTorch (for tensor operations)
- PyQt6 (UI framework)
- NumPy (numerical computing)

## Project Structure
```
hyperion/
├── src/
│   ├── cortex/      # HDC Logic (The "Brain")
│   ├── senses/      # Input Modules (The "Eyes/Ears")
│   ├── motor/       # Output Modules (The "Hands")
│   ├── ui/          # User Interface (The "Face")
│   └── main.py      # Entry Point
├── data/brain_states/  # Memory persistence
├── tests/           # Unit tests
└── notebooks/       # Research experiments
```
