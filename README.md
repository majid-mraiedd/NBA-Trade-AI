# The Blueprint Engine
### Autonomous NBA Roster Architecture & Financial Optimization

The Blueprint Engine is a constraint-based simulation framework designed to architect championship-caliber rotations under the strict financial constraints of the 2026-27 NBA Collective Bargaining Agreement (CBA). 

Unlike standard trade machines, this engine uses mathematical optimization to solve for **Skill Complementarity** while strictly adhering to second-apron hard caps and draft-capital liquidity rules.

## Core Logic
- **Constraint Programming:** Utilizes Google OR-Tools (CP-SAT) to iterate through roster combinations, maximizing aggregate "System Fit" scores.
- **Financial Guardrails:** Live calculation of 2026-27 tax tiers ($201M), first apron ($209M), and second apron ($222M).
- **Synergy Matrix:** Players are evaluated based on archetypal synergy with a core "System Anchor" (e.g., 3-and-D wings paired with high-usage playmakers).
- **Asset Validation:** Tracks outgoing draft capital and original core players to ensure trade feasibility.

## Technical Stack
- **Language:** Python 3.11+
- **Optimization:** Google OR-Tools
- **Analytics & Viz:** Matplotlib, Seaborn, Pandas
- **Data:** 2026-27 CBA Financial Projections & NBA API Integration

## Installation
```bash
pip install -r requirements.txt
```

## Usage
Run the main simulation engine to select a franchise and generate a championship blueprint:
```bash
python main.py
```

## Example Output: The Championship Blueprint
The engine generates a high-fidelity infographic (`championship_blueprint.png`) containing:
1. **Skill Complementarity Heatmap:** Visualizing individual system fit across the 15-man rotation.
2. **Financial Guardrails Chart:** Real-time tracking of salary against tax and apron thresholds.
3. **Trade Board:** Mapping incoming targets to outgoing assets and their respective franchises.

---
*Developed for strategic roster analysis in the "Apron Era" of the NBA.*
