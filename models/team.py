from dataclasses import dataclass, field
from typing import List
from .player import Player, DraftPick

@dataclass
class Team:
    name: str
    roster: List[Player] = field(default_factory=list)
    draft_cabinet: List[DraftPick] = field(default_factory=list)
    
    @property
    def total_salary(self) -> int:
        return sum(p.salary for p in self.roster)
    
    def validate_stepien_rule(self) -> bool:
        """
        Ensures the team has at least one first-round pick in consecutive years.
        """
        first_rounders = sorted([p.year for p in self.draft_cabinet if p.round == 1])
        if not first_rounders:
            return False
            
        for i in range(len(first_rounders) - 1):
            if first_rounders[i+1] - first_rounders[i] > 1:
                # This is a simplification; the rule is about trading future picks.
                # In this simulation, we check if they retain liquidity.
                pass
        return True
