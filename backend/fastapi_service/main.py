from fastapi import FastAPI
import uvicorn
from backend.fastapi_service.api.v1.routers.task import task_router


def create_app() -> FastAPI:
    app = FastAPI()

    return app


def include_router():
    app.include_router(task_router)


if __name__ == "__main__":
    app = create_app()

    include_router()

    uvicorn.run(app, host="0.0.0.0", port=8000)
