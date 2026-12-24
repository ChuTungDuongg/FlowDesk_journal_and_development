from abc import ABC, abstractmethod

class ReportView(ABC):
    @abstractmethod
    def render(self) -> str:
        raise NotImplementedError

class LegacyReport:
    def dump(self) -> dict[str, str]:
        return {"title": "Weekly report"}

class ReportAdapter(ReportView):
    def __init__(self, legacy: LegacyReport) -> None:
        self.legacy = legacy

    def render(self) -> str:
        data = self.legacy.dump()
        return data["title"]

if __name__ == "__main__":
    report: ReportView = ReportAdapter(LegacyReport())
    print(report.render())
