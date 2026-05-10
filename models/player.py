from dataclasses import dataclass, field
from typing import List, Dict

@dataclass
class Player:
    name: str
    salary: int
    archetype: str
    impact_score: float
    is_anchor: bool = False
    partner_team: str = "Free Agent"
    is_original: bool = False
    
    def calculate_fit(self, anchor: 'Player') -> float:
        # Archetypal synergy matrix for 2026-27 roster construction
        synergy_matrix = {
            "HIGH_USAGE_ANCHOR": {
                "3_AND_D": 1.5,
                "RIM_PROTECTOR": 1.3,
                "SECONDARY_PLAYMAKER": 1.1,
                "VERTICAL_SPACER": 1.2
            },
            "TWO_WAY_HYBRID": {
                "SECONDARY_PLAYMAKER": 1.4,
                "VERTICAL_SPACER": 1.4,
                "3_AND_D": 1.2,
                "RIM_PROTECTOR": 1.1
            }
        }
        
        if not anchor.is_anchor:
            return 1.0
            
        multiplier = synergy_matrix.get(anchor.archetype, {}).get(self.archetype, 1.0)
        return self.impact_score * multiplier

@dataclass
class DraftPick:
    year: int
    round: int
    is_tradable: bool = True
