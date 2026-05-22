from fastapi import APIRouter, UploadFile, HTTPException
from backend.fastapi_service.api.dependencies import SessionDep
from backend.fastapi_service.api.v1.schemas import ReadTask
from backend.fastapi_service.services.task_service import TaskService
from uuid import UUID
from backend.common.exceptions import TaskNotFound, ResultFileNotFound
from fastapi.responses import StreamingResponse
from io import BytesIO


task_router = APIRouter(
    prefix="/task",
    tags=['Task']
)


@task_router.post("/", response_model=ReadTask)
async def create_task(session: SessionDep, file: UploadFile):

    service = TaskService(session)
    task = await service.create_task(file)
    return task


@task_router.get("/{task_id}", response_model=ReadTask)
async def get_task(session: SessionDep, task_id: UUID):
    service = TaskService(session)
    try:
        task = await service.get_task(task_id)
    except TaskNotFound:
        raise HTTPException(status_code=404, detail="Task not found")
    return task


@task_router.delete("/{task_id}", response_model=ReadTask)
async def delete_task(session:SessionDep, task_id: UUID):
    service = TaskService(session)
    try:
        task = await service.delete_task(task_id)
    except TaskNotFound:
        raise HTTPException(status_code=404, detail="Task not found")
    return task


@task_router.get("/{task_id}/download")
async def download_task_file(session: SessionDep, task_id: UUID):
    service = TaskService(session)
    try:
        content = await service.get_result_file(task_id)
    except TaskNotFound:
        raise HTTPException(status_code=404, detail="Task not found")
    except ResultFileNotFound:
        raise HTTPException(status_code=404, detail="File not found")
    return StreamingResponse(
        BytesIO(content),
        media_type="application/octet-stream",
        headers={"Content-Disposition": f"attachment; filename={task_id}.bin"}
    )
