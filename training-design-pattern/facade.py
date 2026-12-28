from dataclasses import dataclass


@dataclass(frozen=True)
class Ticket:
    id: int
    title: str


class TicketRepository:
    def __init__(self) -> None:
        self.tickets: dict[int, Ticket] = {}

    def create(self, title: str) -> Ticket:
        ticket = Ticket(id=len(self.tickets) + 1, title=title)
        self.tickets[ticket.id] = ticket
        return ticket


class TicketNotifier:
    def notify_created(self, ticket: Ticket) -> None:
        print(f"Đã gửi thông báo cho ticket #{ticket.id}")


class TicketFacade:
    def __init__(self, repository: TicketRepository, notifier: TicketNotifier) -> None:
        self.repository = repository
        self.notifier = notifier

    def create_ticket(self, title: str) -> Ticket:
        title = title.strip()
        if not title:
            raise ValueError("Tiêu đề ticket không được để trống")

        ticket = self.repository.create(title)
        self.notifier.notify_created(ticket)
        return ticket


if __name__ == "__main__":
    tickets = TicketFacade(TicketRepository(), TicketNotifier())
    ticket = tickets.create_ticket("Không đăng nhập được")
    print(f"Ticket #{ticket.id}: {ticket.title}")
