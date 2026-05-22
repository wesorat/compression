from backend.celery_workers.celery_app import celery_app
from backend.common.storage import storage
from PIL import Image
import io
import requests
from time import sleep
from backend.common.config import settings
from pathlib import Path

format_map = {
    ".jpg": "JPEG",
    ".jpeg": "JPEG",
    ".png": "PNG",
}


# переделать через брокер с использованием подписчика
@celery_app.task(bind=True, max_retries=5)
def notify(self, task_id: str):
    try:
        result = requests.post(
            settings.FASTAPI_INTERNAL_URL + "/task-finish",
            json={"task_id": task_id},
            timeout=3,
        )
        result.raise_for_status()
    except Exception as e:
        raise self.retry(exc=e, countdown=2**self.request.retries)


# обработку ошибок,
@celery_app.task
def process_message(data: str):
    print(f"Get: {data}")

    file_bytes = storage.read(data["source_path"])

    image = Image.open(io.BytesIO(file_bytes))

    image = image.resize((800, 800))

    output_buffer = io.BytesIO()

    format = format_map[Path(data["source_path"]).suffix]

    image.save(output_buffer, format=format)
    output_buffer.seek(0)

    result_path = data["result_path"]
    storage.save(result_path, output_buffer.read())

    # сделать в success
    notify.delay(str(data["task_id"]))

    return {"task_id": data["task_id"]}
