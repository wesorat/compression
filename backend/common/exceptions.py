

class TaskNotFound(Exception):
    def __init__(self, task_id):
        super().__init__(f"Task with id {task_id} not found")
        self.task_id = task_id