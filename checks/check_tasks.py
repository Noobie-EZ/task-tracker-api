from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from task_tracker_api.app import create_app
from task_tracker_api.store import TASKS


def test_task_can_be_created_and_completed() -> None:
    TASKS.clear()
    client = create_app().test_client()
    created = client.post("/tasks", json={"title": "ship demo"}).get_json()
    completed = client.patch(f"/tasks/{created['id']}", json={"status": "done"}).get_json()
    assert completed["status"] == "done"
