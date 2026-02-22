from pydantic import BaseModel
from backend.common.db.models.task import TaskStatus
from uuid import UUID
from datetime import datetime
# from fastapi import File


class BaseTask(BaseModel):
    id: UUID
    status: TaskStatus


class ReadTask(BaseTask):
    source_path: str | None
    result_path: str | None
    error_message: str | None
    processing_started_at: datetime | None
    processing_finished_at: datetime | None
    created_at: datetime
    updated_at: datetime


