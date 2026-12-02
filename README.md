# DIce-Simulation
# Dice Roll & Probability Simulator

A command-line Python project that simulates dice rolls, tracks outcomes, and calculates empirical probabilities across multiple runs using a modular multi-file structure.

## Project Structure

- `main.py` — Entry point that handles user input, runs simulations, and displays results.
- `roller.py` — Core dice-rolling logic using Python's `random` module.
- `simulator.py` — Runs repeated trials, aggregates roll counts, and computes probabilities.

## Key Concepts Practiced

- **Multi-File Modularity:** Separated CLI interaction (`main.py`), dice rolling (`roller.py`), and probability simulation (`simulator.py`) into focused modules.
- **Randomness & Probability Modeling:** Simulated repeated dice rolls and compared observed outcomes against expected probability distributions.
- **Input Handling & Control Flow:** Validated user choices (such as number of dice, sides, or simulation trials) and formatted summary outputs cleanly in the terminal.

## Requirements

- **Python 3.10+** (uses Python standard library modules—no external packages required)

## How to Run

1. Open Command Prompt or your terminal in the project folder:
   ```bash
   cd /d D:\AllAboutPython\To-do-List\..\Dice Simulation
