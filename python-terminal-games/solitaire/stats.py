"""Small persistent win and high-score record for Solitaire."""

from __future__ import annotations

import json
from dataclasses import dataclass
from pathlib import Path


@dataclass
class StatsStore:
    """Read and update the user's local Solitaire record."""

    path: Path = Path.home() / ".local" / "share" / "python-terminal-games" / "solitaire.json"

    def load(self) -> dict[str, int]:
        """Load the record, returning a fresh record when none exists."""
        if not self.path.exists():
            return {"wins": 0, "best_score": 0}
        try:
            data = json.loads(self.path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as error:
            raise RuntimeError(f"Could not read Solitaire stats at {self.path}: {error}") from error
        if not isinstance(data, dict):
            raise RuntimeError(f"Solitaire stats at {self.path} are not a JSON object.")
        wins = data.get("wins", 0)
        best_score = data.get("best_score", 0)
        if not isinstance(wins, int) or not isinstance(best_score, int):
            raise RuntimeError(f"Solitaire stats at {self.path} contain invalid values.")
        return {"wins": wins, "best_score": best_score}

    def record_win(self, score: int) -> dict[str, int]:
        """Persist a win and update the best winning score."""
        record = self.load()
        record["wins"] += 1
        record["best_score"] = max(record["best_score"], score)
        try:
            self.path.parent.mkdir(parents=True, exist_ok=True)
            self.path.write_text(json.dumps(record, indent=2) + "\n", encoding="utf-8")
        except OSError as error:
            raise RuntimeError(f"Could not save Solitaire stats at {self.path}: {error}") from error
        return record
