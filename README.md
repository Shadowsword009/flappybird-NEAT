🐦 Flappy Bird AI — NEAT + Pygame

An AI-powered version of **Flappy Bird** built using **Python**, **Pygame**, and the **NEAT (NeuroEvolution of Augmenting Topologies)** algorithm.
The AI learns to play the game by evolving neural networks through generations — improving its strategy with every attempt 🧠.

-----

## 📖 Table of Contents

  - [🎮 Overview](https://www.google.com/search?q=%23-overview)
  - [✨ Features](https://www.google.com/search?q=%23-features)
  - [🧠 NEAT Algorithm Explained](https://www.google.com/search?q=%23-neat-algorithm-explained)
  - [⚙️ Tech Stack](https://www.google.com/search?q=%23%25EF%25B8%258F-tech-stack)
  - [📁 Project Structure](https://www.google.com/search?q=%23-project-structure)
  - [🚀 How to Clone & Run](https://www.google.com/search?q=%23-how-to-clone--run)
  - [📊 Example HUD Display](https://www.google.com/search?q=%23-example-hud-display)
  - [🏆 Results](https://www.google.com/search?q=%23-results)
  - [📸 Screenshots](https://www.google.com/search?q=%23-screenshots)
  - [💡 Inspiration](https://www.google.com/search?q=%23-inspiration)
  - [👨‍💻 Author](https://www.google.com/search?q=%23-author)
  - [🧾 License](https://www.google.com/search?q=%23-license)

-----

## 🎮 Overview

This project demonstrates how AI can learn to play a game completely autonomously.
The bird in this version of Flappy Bird is controlled by a **neural network** evolved using the **NEAT algorithm**.
The network takes simple inputs (bird position and pipe gaps) and decides **when to jump** — with fitness increasing the longer it survives.

Over multiple generations, the bird learns to navigate pipes more efficiently and achieve higher scores.

-----

## ✨ Features

  - 🧩 **AI learning via NEAT (NeuroEvolution of Augmenting Topologies)**
  - ⚡ **Fast-forward training** with adjustable speed multiplier
  - 🎮 **Real-time game visualization** using Pygame
  - 💾 **Auto-saving best model** every generation (`best_model.pkl`)
  - 🧮 **Dynamic HUD overlay** showing:
      - Generation number
      - Alive birds
      - Current score
      - Previous generation high score
      - All-time high score
  - 🔁 **Replay mode** to visualize the best AI bird playing autonomously

-----

## 🧠 NEAT Algorithm Explained

**NEAT (NeuroEvolution of Augmenting Topologies)** evolves neural networks using genetic algorithms.
It optimizes both:

  - 🧩 **Structure** — adding/removing neurons and connections
  - ⚙️ **Weights** — adjusting connection strengths

Each bird is a genome.
After each generation:

  - Birds that survive longer or score higher get better **fitness scores**
  - Fittest genomes reproduce and mutate
  - New generations gradually become smarter and score higher 🎯

-----

## ⚙️ Tech Stack

| Component | Technology |
|:---|:---|
| **Language** | Python 3.13 |
| **Game Engine** | Pygame |
| **AI Framework** | NEAT-Python |
| **Visualization** | Pygame Window + HUD |
| **Model Saving** | Pickle (`best_model.pkl`) |

-----

## 📁 Project Structure

```
flappybird-NEAT/
├── assets/ # Game sprites and images
│   ├── yellowbird-upflap.png
│   ├── yellowbird-midflap.png
│   ├── yellowbird-downflap.png
│   ├── pipe-green.png
│   ├── base.png
│   └── background-day.png
│
├── flappy.py              # Main AI training file
├── replay_best.py         # Replay the best trained bird
├── config-feedforward.txt # NEAT configuration file
├── requirements.txt       # Dependencies
├── README.md              # Project documentation
└── .gitignore             # Files to ignore (e.g., venv, cache)
```

-----

## 🚀 How to Clone & Run

Follow these steps to set up and run the project locally 👇

### 🧩 Step 1: Clone the Repository

```bash
git clone https://github.com/Shadowsword009/flappybird-NEAT.git
cd flappybird-NEAT
```

### 🧩 Step 2: Set up Virtual Environment & Install Dependencies

```bash
# Create a virtual environment
python -m venv venv

# Activate it
# On Windows
venv\Scripts\activate
# On macOS / Linux
source venv/bin/activate

# Install requirements
pip install -r requirements.txt
```

### 🧩 Step 3: Run the AI Training

```bash
python flappy.py
```

### 🧩 Step 4: Replay the Best Bird

(This will load the auto-saved `best_model.pkl`)

```bash
python replay_best.py
```

-----

## 🏆 Results

✅ The AI successfully learns to:

  - Avoid pipes efficiently
  - Time jumps accurately
  - Maintain altitude balance

🏁 Over generations, it achieves increasingly higher scores — demonstrating the power of neuroevolution.

-----

## 💡 Inspiration

Inspired by Tech With Tim’s NEAT tutorial, then enhanced with:

  - Real-time HUD visualization
  - Model auto-save & replay
  - Smoother physics and faster training
  - Improved NEAT configuration and score tracking

This project merges AI learning and interactive gameplay, showing how evolutionary algorithms can make machines learn complex tasks intuitively.

-----

## 👨‍💻 Author

**Siva Charan**

  - 🎓 B.Tech — Artificial Intelligence & Machine Learning
  - 🏫 Pragati Engineering College
  - 📧 charansiva287@gmail.com
  - 💻 GitHub: [Shadowsword009](https://www.google.com/search?q=https://github.com/Shadowsword009)