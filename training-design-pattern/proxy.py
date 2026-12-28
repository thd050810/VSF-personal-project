from abc import ABC, abstractmethod


class Agent(ABC):
    @abstractmethod
    def run(self, task: str) -> str:
        pass


class TicketAgent(Agent):
    def __init__(self) -> None:
        print("Đang tải mô hình phân loại ticket (mô phỏng)")

    def run(self, task: str) -> str:
        return f"Đã xử lý: {task}"


class TicketAgentProxy(Agent):
    def __init__(self) -> None:
        self._agent: TicketAgent | None = None

    def run(self, task: str) -> str:
        if self._agent is None:
            self._agent = TicketAgent()

        return self._agent.run(task)


if __name__ == "__main__":
    agent: Agent = TicketAgentProxy()
    print("Đã tạo proxy")

    print(agent.run("Không đăng nhập được"))
    print(agent.run("Không nhận được email xác thực"))
