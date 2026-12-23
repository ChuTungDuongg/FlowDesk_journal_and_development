class TicketModule:
    def list_titles(self):
        return ["Máy in hỏng", "Quên mật khẩu"]

class PredictionModule:
    def predict(self, titles):
        return len(titles)  # Chỉ là phép đếm minh họa, không phải mô hình ML.

class SimulationModule:
    def __init__(self, tickets, prediction):
        self.tickets = tickets
        self.prediction = prediction

    def run(self):
        return self.prediction.predict(self.tickets.list_titles())

class ReportingModule:
    def show(self, count):
        return f"Requests: {count}"

def demo():
    simulation = SimulationModule(TicketModule(), PredictionModule())
    print(ReportingModule().show(simulation.run()))

if __name__ == "__main__":
    demo()
