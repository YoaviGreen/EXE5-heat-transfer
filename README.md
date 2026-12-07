# Heat Transfer Simulator

An interactive PySide6 desktop simulator demonstrating conductive heat transfer between two physical bodies in thermal contact. Built for the *Practical Programming* course (Dr. Tal Alon).

![Main window](screenshot.png)

## Features
- **Real-time physical simulation:** Adjust initial temperatures (0–200 °C), masses, heat capacities, thermal conductivity (σ), and time step (Δt).
- **Dynamic visual feedback:** Body colors update continuously across the full red spectrum (black at 0 °C to full red at 200 °C), alongside 3-decimal temperature readouts.
- **Material presets:** Choose real-world materials (Water, Aluminum, Iron, Copper) to auto-fill heat capacity, or edit manually (resets to `Custom`).
- **Stability & input protection:** Automatically checks numerical stability ($k \le 1$) before starting, locks controls while running, and handles locked CSV files (`PermissionError`) without crashing.
- **Automatic equilibrium stop:** Stops automatically once the temperature difference drops below 0.0005 °C.
- **Heaters (bonus):** Set a heating power (W) for each body. The simulation stops automatically when a body reaches 200 °C, and the equilibrium stop works only when both heaters are off.
- **Graphs & Excel export:** Plot and compare multiple runs in an interactive Matplotlib window and export experiment data to a CSV file of your choice, which opens automatically in Excel.
- **One-click reset:** Restores all inputs, sliders, and material presets to default values without clearing existing graphs or recorded history.

> **Tip:** The simulation runs in real time. When using real materials with high heat capacity (such as Water, c = 4186 J/kg°C), use a high conductivity σ (e.g., 1000–5000 W/°C) to observe temperature changes quickly.

## How to Run
```bash
uv sync
uv run Main.py
```

## Physics
Each time step:
- $I_1 = \sigma \cdot (T_2 - T_1)$, $\quad I_2 = \sigma \cdot (T_1 - T_2)$
- $\Delta Q_1 = (I_1 + P_1) \cdot \Delta t$, $\quad \Delta Q_2 = (I_2 + P_2) \cdot \Delta t$ (where $P$ is the heater power)
- $\Delta T_1 = \dfrac{\Delta Q_1}{m_1 \cdot c_1}$, $\quad \Delta T_2 = \dfrac{\Delta Q_2}{m_2 \cdot c_2}$

## Project Structure
| File | Role |
|---|---|
| `Main.py` | Main window: bodies, sliders, inputs, simulation timer |
| `Body.py` | `Body` class: mass, heat capacity, temperature, `heat_add` |
| `Graph.py` | Graph window: plot, clear, CSV export |
| `About.py` | About window with picture and GitHub link |
| `style.qss` | Shared style sheet for all windows |
| `Bonus.txt` | Summary of bonus features |

## Author
Yoav Grunstein · yoav10g@gmail.com

