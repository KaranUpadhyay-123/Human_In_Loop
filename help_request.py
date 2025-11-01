import json
import uuid
import os
import time

REQUESTS_PATH = os.path.join(os.path.dirname(__file__), '../data/requests.json')


def create_help_request(question):
    request = {
        "id": str(uuid.uuid4()),
        "question": question,
        "status": "Pending",
        "timestamp": time.time(),
        "supervisor_answer": None
    }
    save_request(request)
    notify_supervisor(request)


def save_request(request):
    os.makedirs(os.path.dirname(REQUESTS_PATH), exist_ok=True)
    if not os.path.exists(REQUESTS_PATH):
        with open(REQUESTS_PATH, "w") as file:
            json.dump([], file, indent=4)

    with open(REQUESTS_PATH, "r+") as file:
        data = json.load(file)
        data.append(request)
        file.seek(0)
        json.dump(data, file, indent=4)


def notify_supervisor(request):
    print(f"📩 [SUPERVISOR ALERT] Help needed for question: '{request['question']}'")
