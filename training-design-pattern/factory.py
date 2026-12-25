from typing import Protocol, Any
from dataclasses import dataclass

@dataclass
class Send(Protocol):
    value : str
    def send(self, value :str) -> Any:
        pass

@dataclass
class EmailSender:
    value : str
    def send(self) -> Any:
        print("Email send")

@dataclass
class TeleSender:
    value : str
    def send(self, value :str) -> Any:
        print("Tele send")

@dataclass
class ZaloSender:
    value : str
    def send(self, value :str) -> Any:
        print("Zalo send")

@dataclass
class factory:
    channel : Send


email = factory(EmailSender("dominhthanh10"))
email.channel.send()

