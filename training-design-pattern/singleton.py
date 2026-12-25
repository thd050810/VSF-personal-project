from dataclasses import dataclass, field
from typing import Any
@dataclass
class ConfigManagements:
    _instance = None 

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)

            cls._instance._config = {
                "api_url" : "htttps:abc.com",
                "model" : "codex",
                "timeout" : 30,
                "max_retries" : 3
            }
        return cls._instance

    def get(self,key = str ) -> Any:
        return self._config.get(key);
    def set(self,key = str, value = Any) -> Any:
        self._config[key] = value 

@dataclass
class AgentModel:
    config : ConfigManagements = field(default_factory = ConfigManagements)

    def getmodel(self) -> str:
        print(self.config.get("model"))


agent = AgentModel()
agent.getmodel()
