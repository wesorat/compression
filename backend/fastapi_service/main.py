from fastapi import FastAPI
import uvicorn
from backend.fastapi_service.api.v1.routers.task import task_router
from backend.fastapi_service.api.v1.routers.internal import internal_router
from fastapi.middleware.cors import CORSMiddleware


def create_app() -> FastAPI:
    app = FastAPI()

    return app


def include_router(app):
    app.include_router(task_router)
    app.include_router(internal_router)

def add_middleware(app):
    app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )


if __name__ == "__main__":
    app = create_app()

    include_router(app)

    uvicorn.run(app, host="0.0.0.0", port=8000, log_level="debug")
