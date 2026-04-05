import os

from flask import Flask, jsonify, request

from .models import make_task
from .store import TASKS, next_id


def create_app() -> Flask:
    app = Flask(__name__)

    @app.post("/tasks")
    def create_task():
        payload = request.get_json(force=True)
        task = make_task(next_id(), str(payload["title"]))
        TASKS.append(task)
        return jsonify(task), 201

    @app.patch("/tasks/<int:task_id>")
    def update_task(task_id: int):
        payload = request.get_json(force=True)
        for task in TASKS:
            if task["id"] == task_id:
                task["status"] = str(payload["status"])
                return jsonify(task)
        return jsonify({"error": "not_found"}), 404

    @app.get("/tasks")
    def list_tasks():
        status = request.args.get("status")
        if status:
            return jsonify({"items": [task for task in TASKS if task["status"] == status]})
        return jsonify({"items": TASKS})

    return app


if __name__ == "__main__":
    create_app().run(port=int(os.getenv("APP_PORT", "8104")))
