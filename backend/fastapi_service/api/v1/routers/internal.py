from fastapi import APIRouter, Response
from backend.fastapi_service.services.task_service import TaskService
from uuid import UUID
from backend.fastapi_service.api.dependencies import SessionDep
from pydantic import BaseModel


internal_router = APIRouter(
    prefix="/internal",
    tags=['Internal']
)

class TaskFinishRequest(BaseModel):
    task_id: str


@internal_router.post("/task-finish")
async def create_task(session: SessionDep, task: TaskFinishRequest):

    service = TaskService(session)
    await service.mark_success(UUID(task.task_id))
    return Response(status_code=200)