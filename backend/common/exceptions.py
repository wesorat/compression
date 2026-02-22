from uuid import UUID


class TaskNotFound(Exception):
    def __init__(self, task_id: UUID):
        super().__init__(f"Task with id {task_id} not found")
        self.task_id = task_id

class ResultFileNotFound(Exception):
    def __init__(self, task_id: UUID):
        super().__init__(f'Result file for task id {task_id} not found')
