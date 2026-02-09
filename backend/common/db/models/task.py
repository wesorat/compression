from common.db.base import Base
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import UUID as SQLUUID, func, Enum as SQLEnum, String, DateTime
import uuid6
from uuid import UUID
from enum import Enum
from datetime import datetime

class TaskStatus(Enum):
    PENDING = "pending"
    IN_PROGRESS = "in_progress"
    SUCCESS = "success"
    FAILED = "failed"
    TIMEOUT = "timeout"


class Task(Base):
    __tablename__ = "tasks"

    # change to uuid_generate_v7()
    id: Mapped[UUID] = mapped_column(SQLUUID, primary_key=True, default_factory=uuid6.uuid7)
    status: Mapped[TaskStatus] = mapped_column(SQLEnum(TaskStatus, name="task_status"), nullable=False, default=TaskStatus.PENDING)
    source_path: Mapped[str] = mapped_column(String, nullable=False)
    result_path: Mapped[str] = mapped_column(String, nullable=True)
    error_message: Mapped[str | None] = mapped_column(String, nullable=True)
    processing_started_at: Mapped[datetime] = mapped_column(DateTime, nullable=True)
    processing_finished_at: Mapped[datetime] = mapped_column(DateTime, nullable=True)

