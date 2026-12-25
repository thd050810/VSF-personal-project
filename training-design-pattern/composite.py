from abc import ABC, abstractmethod


class WorkflowComponent(ABC):

    @abstractmethod
    def execute(self) -> None:
        pass


class Task(WorkflowComponent):

    def __init__(self, name: str):
        self.name = name
    def execute(self) ->None:
        print(f"Đang thực thi task{self.name}")
    


class Workflow(WorkflowComponent):

    def __init__(self, name: str):
        self.name = name
        self.children: list[WorkflowComponent] = []
    def add(self,component : WorkflowComponent) -> None:
        self.children.append(component)
    def remove(self, component: WorkflowComponent):
        self.children.remove(component)
    def execute(self) -> None:
        for child in self.children:
            child.execute()

checks = Workflow("Kiểm tra")
checks.add(Task("Chạy kiểm thử"))
checks.add(Task("Kiểm tra định dạng"))

deploy = Workflow("Triển khai")
deploy.add(Task("Tạo bản build"))
deploy.add(checks)

deploy.execute()