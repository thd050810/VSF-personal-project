import logging
from abc import ABC, abstractmethod
from time import perf_counter


logger = logging.getLogger(__name__)


# 1. Component: Interface chung
class Agent(ABC):

    @abstractmethod
    def run(self, task: str) -> str:
        pass


# 2. Concrete Component: Logic nghiệp vụ
class TicketAgent(Agent):

    def run(self, task: str) -> str:
        return f"Processed ticket: {task}"


# 3. Base Decorator
class AgentDecorator(Agent):

    def __init__(self, agent: Agent):
        self.agent = agent

    def run(self, task: str) -> str:
        return self.agent.run(task)


# 4. Concrete Decorators
class LoggingDecorator(AgentDecorator):

    def run(self, task: str) -> str:
        logger.info("Bắt đầu thực thi: %s", task)
        try:
            return super().run(task)
        finally:
            logger.info("Kết thúc thực thi: %s", task)


class RetryDecorator(AgentDecorator):

    def run(self, task: str) -> str:
        max_retries = 3
        for attempt in range(max_retries + 1):
            try:
                return super().run(task)
            except Exception:
                if attempt == max_retries:
                    raise


class CacheDecorator(AgentDecorator):

    def __init__(self, agent: Agent):
        super().__init__(agent)
        self.cache = {}

    def run(self, task: str) -> str:
        if task not in self.cache:
            self.cache[task] = super().run(task)
        return self.cache[task]


class MonitoringDecorator(AgentDecorator):

    def run(self, task: str) -> str:
        start = perf_counter()
        try:
            return super().run(task)
        finally:
            elapsed = perf_counter() - start
            logger.info("Thời gian thực thi %s: %.3f giây", task, elapsed)


def main() -> None:
    logging.basicConfig(
        level=logging.INFO,
        format="%(levelname)s | %(message)s",
    )

    agent: Agent = TicketAgent()
    agent = RetryDecorator(agent)
    agent = LoggingDecorator(agent)
    agent = MonitoringDecorator(agent)
    agent = CacheDecorator(agent)

    task = "Không đăng nhập được"
    print(agent.run(task))
    print(agent.run(task))


if __name__ == "__main__":
    main()
