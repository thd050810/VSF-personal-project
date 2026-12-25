from abc import ABC, abstractmethod


class LLMProvider(ABC):

    @abstractmethod
    def generate(self) -> str:
        pass

class ClaudeProvider(LLMProvider):
    def generate(self) -> str:
        return "[Claude]"
    
class OpenAIProvider(LLMProvider):
    def generate(self) -> str:
        return "[OpenAI]"
class GeminiProvider(LLMProvider):
    def generate(self) -> str:
        return "[Gemini]"
class Agent(ABC):

    def __init__(self, provider: LLMProvider):
        self.provider = provider

    @abstractmethod
    def run(self, task: str) -> str:
        pass

class TicketAgent(Agent):
    def run(self, task: str) -> str:
        return f"{self.provider.generate()} đang xử lý ticket {task}"
class EmailAgent(Agent):
    def run(self, task: str) -> str:
        return f"{self.provider.generate()} đang xử lý email {task}"

class SupportAgent(Agent):
    def run(self, task: str) -> str:
        return f"{self.provider.generate()} đang xử lý Support {task}"

    
agent1 = TicketAgent(OpenAIProvider())
agent2 = TicketAgent(GeminiProvider())
agent3 = EmailAgent(ClaudeProvider())

print(agent1.run("Cannot login"))
print(agent2.run("Cannot login"))
print(agent3.run("Revenue increased by 20%"))