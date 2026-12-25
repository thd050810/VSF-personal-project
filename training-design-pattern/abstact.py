from typing import Protocol, Any
from dataclasses import dataclass
from abc import ABC, abstractmethod 

@dataclass
class AIprovide(ABC):
    @abstractmethod 
    def create_prompt(self, value:str):
        pass
    @abstractmethod 
    def genenate(self,prompt: str):
        pass

class OpenAI(AIprovide): 
    def create_prompt(self, value: str) -> None:
        self.prompt = value
        print(f"Đã nhận prompt: {self.prompt}")
    def generate(self) -> None:
        print(f"Đang xử lý prompt: {self.prompt}")

class Athropic(AIprovide):
    def create_prompt(self, value: str) -> None:
        self.prompt = value
        print(f"[claude] Đã nhận prompt: {self.prompt}")

    def generate(self) -> None:
        print(f"[claude] Đang xử lý prompt: {self.prompt}")


claude = Athropic()
claude.create_prompt("1+1=?")
claude.generate()