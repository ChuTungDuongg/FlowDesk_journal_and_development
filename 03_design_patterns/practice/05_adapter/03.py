"""Dictionary sang chuỗi

Bộ cũ trả dictionary, client cần chuỗi tên báo cáo.
Thay dau ... co TODO B1, B2... bang phan trien khai cua ban.
"""

from abc import ABC, abstractmethod

class ReportView(ABC):
    @abstractmethod
    def render(self) -> str:
        raise NotImplementedError

class LegacyReport:
    def dump(self) -> dict[str, str]:
        return {"title": "Weekly report"}

class ReportAdapter(...):  # TODO B1
    def __init__(self, legacy: LegacyReport) -> None:
        ...  # TODO B2

    def render(self) -> str:
        data = ...  # TODO B3
        return ...  # TODO B4

if __name__ == "__main__":
    report: ReportView = ReportAdapter(LegacyReport())
    print(report.render())
