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
    @abstractmethod
    def create(self) -> Notifier:
        raise NotImplementedError

    def run(self) -> str:
        product = self.create()
        return product.work()

class EmailJob(NotificationJob):
    def create(self) -> Notifier:
        return Email()

class SmsJob(NotificationJob):
    def create(self) -> Notifier:
        return Sms()

if __name__ == "__main__":
    print(EmailJob().run())
    print(SmsJob().run())
