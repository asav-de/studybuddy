from dataclasses import dataclass, field

class EmptyInputError(Exception):
    pass

@dataclass
class CardStats:
    attempts: int = 0
    correct: int = 0
    last_seen: str | None = None
    
    def percent(self) -> float:
        return 0.0 if self.attempts == 0 else self.correct/self.attempts * 100
    
@dataclass
class Card:
    id: int
    front: str
    back: str
    added_at: str = ""
    source: str = ""
    stats: CardStats = field(default_factory=CardStats)
    
    def score_str(self) -> str:
        return f"{self.stats.correct}/{self.stats.attempts}"
    
@dataclass
class DiaryEntry:
    date: str
    text: str
    used_card_ids: list[int] = field(default_factory=list)