"""Thu go sample. o dong cuoi, roi nhan Ctrl+Space."""

from dataclasses import dataclass


@dataclass
class PracticeCard:
    pattern: str
    exercise_count: int = 3

    def summary(self) -> str:
        return f"{self.pattern}: {self.exercise_count} exercises"


sample = PracticeCard("Strategy")

# sample.pattern, sample.exercise_count, sample.summary()
# Go dau cham sau bien sample de thu IntelliSense.
sample
