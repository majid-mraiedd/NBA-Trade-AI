import sys
from engine.solver import RosterSolver
from engine.constants import SECOND_APRON
from data.loader import get_team_core, get_free_agent_pool
from viz.plots import plot_comprehensive_blueprint

TEAMS = ["Philadelphia 76ers", "San Antonio Spurs", "Dallas Mavericks", "LA Lakers"]

def run_optimization(team_name):
    data = get_team_core(team_name)
    if not data: return
    
    anchor, core, assets = data["anchor"], data["core"], data["tradable_assets"]
    for p in [anchor] + core: p.is_original = True
    
    salary_in = sum(p.salary for p in [anchor] + core)
    fa_pool = get_free_agent_pool()
    
    solver = RosterSolver(anchor, fa_pool, budget=SECOND_APRON - salary_in)
    bench = solver.solve(roster_size=15 - (len(core) + 1))
    
    if bench:
        full_roster = [anchor] + core + bench
        plot_comprehensive_blueprint(team_name, anchor, full_roster, assets)
        print(f"Optimization complete. Saved to championship_blueprint.png")
    else:
        print("No feasible roster found.")

def main():
    print("="*40)
    print(" THE BLUEPRINT ENGINE | 2026-27 ")
    print("="*40)
    for i, t in enumerate(TEAMS, 1): print(f" [{i}] {t}")
    print("="*40)
    
    try:
        user_input = input("\nSelect team (number or name): ").strip()
    except (EOFError, KeyboardInterrupt):
        return

    if user_input.isdigit():
        idx = int(user_input) - 1
        team = TEAMS[idx] if 0 <= idx < len(TEAMS) else TEAMS[0]
    else:
        matches = [t for t in TEAMS if user_input.lower() in t.lower()]
        team = matches[0] if matches else TEAMS[0]
        
    run_optimization(team)

if __name__ == "__main__":
    main()
