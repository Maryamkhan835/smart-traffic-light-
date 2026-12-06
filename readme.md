# Smart Traffic Light Controller Using AI Logic (OOP)

## Introduction
Traditional traffic lights work on fixed timers and cannot adapt to changing traffic or emergency vehicles. This project builds a **Smart Traffic Light Controller Using AI Logic** in Python using **Object-Oriented Programming (OOP)** for a 4-way intersection (`North`, `South`, `East`, `West`).

### Students & Course Details
* **Students:** Maryam Hafeez (F24-0915) & Muhammad Salman (F24-0471)
* **Course:** Programming for AI
* **Program:** B.Sc. Artificial Intelligence — Semester 5 (Section C)

### Main Classes & AI Logic
* **`Lane`:** Stores vehicle count, wait time, and emergency status, and calculates `priority_score()`.
* **`TrafficLight`:** Controls signal state (`RED` / `GREEN`) and green timer.
* **`SignalDecisionAgent`:** Picks the next lane and calculates adaptive green duration.
* **`IntersectionSimulation`:** Runs cycles, prints status, and plots Matplotlib bar charts.

**Formula:** `Priority Score = Emergency Bonus (1000) + (Vehicle Count × 2) + (Wait Time × 0.5)`

### How to Run
1. Install Matplotlib (if needed): `pip install matplotlib`
2. Run code: `python traffic_ai.py`
3.
