"""Gửi thông báo

Hoàn thiện factory method do lớp con ghi đè; giữ nguyên run trong Creator.
Thay dau ... co TODO B1, B2... bang phan trien khai cua ban.
"""

from abc import ABC, abstractmethod

class Notifier(ABC):
    @abstractmethod
    def work(self) -> str:
        raise NotImplementedError

class Email(Notifier):
    def work(self) -> str:
        return "Email sent"

class Sms(Notifier):
    def work(self) -> str:
        return "SMS sent"

class NotificationJob(ABC):
    ...  # TODO B1
    def create(self) -> Notifier:
        raise NotImplementedError

    def run(self) -> str:
        product = ...  # TODO B2
        return ...  # TODO B3

class EmailJob(NotificationJob):
    def create(self) -> Notifier:
        return ...  # TODO B4

class SmsJob(...):  # TODO B5
    def create(self) -> Notifier:
        return ...  # TODO B6

if __name__ == "__main__":
    print(EmailJob().run())
    print(SmsJob().run())
