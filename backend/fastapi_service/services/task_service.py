from backend.common.db.repositories.task import TaskRepository
from uuid import UUID
from backend.fastapi_service.api.v1.schemas import ReadTask
from backend.common.storage import storage
from backend.common.db.models.task import Task
import asyncio
import uuid6
from fastapi import UploadFile
from pathlib import Path
from backend.common.exceptions import ResultFileNotFound

from backend.common.redis.connection import get_redis_client
from backend.fastapi_service.celery_app import celery_app

class TaskService:

    def __init__(self, session):
        self.session = session
        self.repo = TaskRepository(session)
        self.redis = get_redis_client()

    async def create_task(self, upload_file: UploadFile) -> Task:
        content = await upload_file.read()

        filename = self._generate_file_name() + Path(upload_file.filename).suffix
        filepath = Path("upload") / filename
        result_filepath = Path("unload") / filename

        await self.add_to_storage(content, filepath)

        task = await self.repo.create_task(filepath.as_posix(), result_filepath.as_posix())

        await self.session.commit()
        await self.session.refresh(task)

        self.send_to_broker(task)

        return task

    async def get_task(self, task_id: UUID) -> Task:
        task = await self.repo.get_task(task_id)
        return task

    async def delete_task(self, task_id: UUID) -> Task:
        task = await self.repo.get_task(task_id)

        await self.delete_from_broker(task.id)

        await self.repo.delete_task(task)

        await self.session.commit()

        if task.source_path:
            await self.delete_from_storage(task.source_path)
        if task.result_path:
            await self.delete_from_storage(task.result_path)

        return task

    async def get_result_file(self, task_id: UUID) -> bytes:
        task = await self.repo.get_task(task_id)
        if not task.result_path:
            raise ResultFileNotFound(task_id)

        return await self.get_file_from_storage(task.result_path)

    @staticmethod
    async def add_to_storage(content: bytes, filepath: str) -> None:
        await asyncio.to_thread(storage.save, filepath, content)

    @staticmethod
    async def delete_from_storage(filepath: str) -> None:
        await asyncio.to_thread(storage.delete, filepath)

    @staticmethod
    async def get_file_from_storage(filepath: str) -> bytes:
        return await asyncio.to_thread(storage.read, filepath)

    def send_to_broker(self, task: Task) -> None:
        result = celery_app.send_task(
            "backend.celery_workers.tasks.process_message",
            args=[{"task_id": task.id, "source_path": task.source_path, "result_path": task.result_path}]
        )

    async def delete_from_broker(self, task_id: UUID) -> None:
        ...


    async def mark_success(self, task_id: UUID) -> None:
        await self.repo.mark_success(task_id)
        await self.session.commit()

    @staticmethod
    def _generate_file_name() -> str:
        return f"{uuid6.uuid7()}"
