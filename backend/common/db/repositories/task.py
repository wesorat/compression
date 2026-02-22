from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, update
from backend.common.db.models.task import Task, TaskStatus
from backend.common.exceptions import TaskNotFound
from uuid import UUID


class TaskRepository:

    def __init__(self, session: AsyncSession):
        self.session = session

    async def create_task(self, source_path: str) -> Task:
        task = Task(source_path=source_path)
        self.session.add(task)
        return task

    async def get_task(self, task_id: UUID) -> Task | None:
        result = await self.session.execute(
            select(Task)
            .where(Task.id == task_id)
            )
        task = result.scalar_one_or_none()
        if not task:
            raise TaskNotFound(task_id)
        return task

    async def delete_task(self, task: Task) -> None:
        await self.session.delete(task)

    async def set_status(self, task_id: UUID, status: TaskStatus):
        result = await self.session.execute(
            update(Task)
            .where(Task.id == task_id)
            .values(status=status)
        )
        if result.rowcount == 0:
            raise TaskNotFound(task_id)

    async def set_result_path(self, task_id: UUID, path: str) -> None:
        result = await self.session.execute(
            update(Task)
            .where(Task.id == task_id)
            .values(result_path=path)
        )
        if result.rowcount == 0:
            raise TaskNotFound(task_id)

    async def mark_failed(self, task_id: UUID, error_message: str) -> None:
        import datetime as dt
        result = await self.session.execute(
            update(Task)
            .where(Task.id == task_id)
            .values(
                status=TaskStatus.FAILED,
                error_message=error_message,
                processing_finished_at=dt.datetime.now(dt.timezone.utc),
                )
        )
        if result.rowcount == 0:
            raise TaskNotFound(task_id)

    async def mark_success(self, task_id: UUID, result_path: str) -> None:
        import datetime as dt
        result = await self.session.execute(
            update(Task)
            .where(Task.id == task_id)
            .values(
                status=TaskStatus.SUCCESS,
                result_path=result_path,
                processing_finished_at=dt.datetime.now(dt.timezone.utc),
            )
        )
        if result.rowcount == 0:
            raise TaskNotFound(task_id)

    async def mark_in_progress(self, task_id: UUID) -> None:
        import datetime as dt
        result = await self.session.execute(
            update(Task)
            .where(Task.id == task_id)
            .values(
                status=TaskStatus.IN_PROGRESS,
                processing_started_at=dt.datetime.now(dt.timezone.utc)
            )
        )
        if result.rowcount == 0:
            raise TaskNotFound(task_id)

