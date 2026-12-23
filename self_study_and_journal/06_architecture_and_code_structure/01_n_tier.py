class TicketRepository:
    def __init__(self, database):
        self.database = database

    def get(self, ticket_id):
        return self.database.get(ticket_id)

class TicketService:
    def __init__(self, repository):
        self.repository = repository

    def get_title(self, ticket_id):
        ticket = self.repository.get(ticket_id)
        if ticket is None:
            raise KeyError(ticket_id)
        return ticket["title"]

class TicketController:
    def __init__(self, service):
        self.service = service

    def get(self, ticket_id):
        try:
            return {"status": 200, "title": self.service.get_title(ticket_id)}
        except KeyError:
            return {"status": 404, "error": "Ticket not found"}

def demo():
    database = {1: {"title": "Máy in hỏng"}}
    repository = TicketRepository(database)
    service = TicketService(repository)
    controller = TicketController(service)
    print(controller.get(1))
    print(controller.get(2))

if __name__ == "__main__":
    demo()
