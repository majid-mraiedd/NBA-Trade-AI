import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
import numpy as np
from typing import List
from models.player import Player
from engine.constants import SECOND_APRON, SALARY_CAP, LUXURY_TAX_LEVEL, FIRST_APRON
from matplotlib.patches import FancyBboxPatch

def _get_tax_label(salary):
    if salary > SECOND_APRON: return "OVER SECOND APRON", "#ef4444"
    if salary > FIRST_APRON: return "FIRST APRON ACTIVE", "#f97316"
    if salary > LUXURY_TAX_LEVEL: return "LUXURY TAXPAYER", "#fbbf24"
    return "UNDER TAX THRESHOLD", "#34d399"

def plot_comprehensive_blueprint(team_name: str, anchor: Player, roster: List[Player], tradable_assets: List[str]):
    total_salary = sum(p.salary for p in roster)
    label, color = _get_tax_label(total_salary)
    
    # Prep data
    rows = []
    for p in roster:
        fit = p.calculate_fit(anchor)
        synergy = min(100.0, (fit / 120) * 100) if p.is_anchor else min(100.0, (fit / (p.impact_score * 1.5)) * 100)
        rows.append({
            "Player": p.name,
            "Role": p.archetype.replace("_", " ").title(),
            "Synergy": round(synergy, 1),
            "Salary": p.salary,
            "Partner": p.partner_team,
            "Original": getattr(p, "is_original", False)
        })
    df = pd.DataFrame(rows).sort_values("Synergy", ascending=False)

    fig = plt.figure(figsize=(24, 16), facecolor="#080c13")
    
    # Header
    ax_head = fig.add_axes([0, 0.92, 1, 0.08], facecolor="#080c13")
    ax_head.axis("off")
    ax_head.text(0.5, 0.7, f"{team_name.upper()} BLUEPRINT", color="white", fontsize=34, fontweight="bold", ha="center")
    
    # Financial Badge
    plt.figtext(0.5, 0.90, f" {label} ", color="black", fontsize=14, ha="center", 
                fontweight="bold", bbox=dict(boxstyle="round,pad=0.4", fc=color, ec="none"))

    # 1. Heatmap
    ax_heat = fig.add_axes([0.08, 0.08, 0.30, 0.80], facecolor="#080c13")
    sns.heatmap(df.set_index("Player")[["Synergy"]], annot=True, fmt=".1f", cmap="mako", 
                ax=ax_heat, cbar=False, linewidths=1, linecolor="#1f2937", 
                annot_kws={"size": 14, "weight": "bold"})
    
    for t, v in zip(ax_heat.texts, df["Synergy"]):
        t.set_color("white" if v < 85 else "#0d1117")
    
    ax_heat.set_title("SKILL COMPLEMENTARITY", color="white", fontsize=20, fontweight="bold", pad=30)
    ax_heat.tick_params(colors="white", labelsize=12)
    plt.setp(ax_heat.get_yticklabels(), rotation=0, color="white", fontweight="bold")

    # 2. Cap Positioning
    ax_cap = fig.add_axes([0.45, 0.78, 0.50, 0.12], facecolor="#080c13")
    ax_cap.axis("off")
    
    thresholds = [SALARY_CAP, LUXURY_TAX_LEVEL, FIRST_APRON, SECOND_APRON]
    t_colors = ["#34d399", "#fbbf24", "#f97316", "#ef4444"]
    t_labels = ["Cap", "Tax", "1st Apron", "2nd Apron"]
    
    ax_cap.barh(-0.5, total_salary, color="#1d428a", height=0.4, zorder=3)
    for i, (t, l, c) in enumerate(zip(thresholds, t_labels, t_colors)):
        ax_cap.axvline(t, color=c, lw=2, ls="--", alpha=0.8)
        y_off = 0.1 if i % 2 == 0 else 0.5
        ax_cap.text(t, y_off, f"{l}\n${t//1_000_000}M", color=c, fontsize=11, ha="center", fontweight="bold")

    ax_cap.set_xlim(0, SECOND_APRON * 1.05)
    ax_cap.set_ylim(-1, 1)

    # 3. Trades
    ax_trade = fig.add_axes([0.45, 0.40, 0.50, 0.32], facecolor="#080c13")
    ax_trade.axis("off")
    ax_trade.text(0, 1.0, "TRADE BOARD", color="#fbbf24", fontsize=20, fontweight="bold", va="top")
    
    trade_df = df[(df["Partner"] != "Free Agent") & (~df["Original"])]
    y = 0.88
    for i, (_, r) in enumerate(trade_df.iterrows()):
        asset = tradable_assets[i % len(tradable_assets)]
        ax_trade.add_patch(FancyBboxPatch((0, y-0.05), 1.0, 0.08, boxstyle="round,pad=0.01", fc="#111827"))
        ax_trade.text(0.01, y, f"IN: {r['Player']}", color="white", fontsize=14, fontweight="bold")
        ax_trade.text(0.35, y, f"FROM: {r['Partner']}", color="#60a5fa", fontsize=13)
        ax_trade.text(0.70, y, f"OUT: {asset}", color="#ef4444", fontsize=12, fontweight="bold")
        y -= 0.12

    # 4. Free Agency
    ax_fa = fig.add_axes([0.45, 0.20, 0.50, 0.15], facecolor="#080c13")
    ax_fa.axis("off")
    ax_fa.text(0, 1.0, "FREE AGENCY", color="#34d399", fontsize=20, fontweight="bold", va="top")
    
    fa_df = df[(df["Partner"] == "Free Agent") & (~df["Original"])]
    y = 0.80
    for _, r in fa_df.iterrows():
        ax_fa.text(0.01, y, f"SIGNED: {r['Player']}", color="white", fontsize=14)
        ax_fa.text(0.40, y, r["Role"], color="#9ca3af", fontsize=12)
        ax_fa.text(0.75, y, f"${r['Salary']:,}", color="#34d399", fontsize=12, fontweight="bold")
        y -= 0.20

    plt.savefig("championship_blueprint.png", dpi=300, facecolor="#080c13")
