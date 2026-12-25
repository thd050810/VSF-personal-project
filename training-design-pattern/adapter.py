from abc import ABC, abstractmethod


class LLMProvider(ABC):

    @abstractmethod
    def generate(self, prompt: str) -> str:
        pass


class OpenAIClient:
    def completion(self, prompt: str) -> str:
        return f"OpenAI response: {prompt}"


class GeminiClient:
    def generate_content(self, text: str) -> str:
        return f"Gemini response: {text}"


class OpenAIAdapter(LLMProvider):
    def __init__(self, client: OpenAIClient) -> None:
        self.client = client

    def generate(self, prompt: str) -> str:
        return self.client.completion(prompt)


class GeminiAdapter(LLMProvider):
    def __init__(self, client: GeminiClient) -> None:
        self.client = client

    def generate(self, prompt: str) -> str:
        return self.client.generate_content(prompt)


class AIAgent:
    def __init__(self, provider: LLMProvider) -> None:
        self.provider = provider

    def run(self, prompt: str) -> str:
        return self.provider.generate(prompt)


if __name__ == "__main__":
    agent1 = AIAgent(OpenAIAdapter(OpenAIClient()))
    agent2 = AIAgent(GeminiAdapter(GeminiClient()))

    print(agent1.run("What is RAG?"))
    print(agent2.run("What is RAG?"))
