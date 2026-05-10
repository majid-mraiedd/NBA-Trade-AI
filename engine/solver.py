from ortools.sat.python import cp_model
from typing import List
from models.player import Player
from engine.constants import SECOND_APRON

class RosterSolver:
    def __init__(self, anchor: Player, player_pool: List[Player], budget: int = SECOND_APRON):
        self.anchor = anchor
        self.player_pool = player_pool
        self.budget = budget
        self.model = cp_model.CpModel()
        
    def solve(self, roster_size: int = 15):
        # Selection booleans
        x = [self.model.NewBoolVar(f'p_{i}') for i in range(len(self.player_pool))]
        
        # Hard constraints
        self.model.Add(sum(x[i] * self.player_pool[i].salary for i in range(len(self.player_pool))) <= self.budget)
        self.model.Add(sum(x) == roster_size)
        
        # Objective: Maximize aggregate fit score
        # Scaled to integer for CP-SAT compatibility
        obj = sum(
            x[i] * int(self.player_pool[i].calculate_fit(self.anchor) * 100) 
            for i in range(len(self.player_pool))
        )
        self.model.Maximize(obj)
        
        solver = cp_model.CpSolver()
        status = solver.Solve(self.model)
        
        if status in (cp_model.OPTIMAL, cp_model.FEASIBLE):
            return [self.player_pool[i] for i in range(len(self.player_pool)) if solver.Value(x[i])]
        return None
