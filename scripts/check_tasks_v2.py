import json
import os

task_file = "/root/.openclaw/shared-memory/task-graph.json"

def validate_json():
    try:
        with open(task_file, 'r') as f:
            return json.load(f)
    except Exception:
        return None

data = validate_json()
if data is None:
    data = validate_json()
    if data is None:
        print("INVALID_JSON")
        exit(0)

found = False
for task in data.get('tasks', []):
    if (task.get('owner') == 'cognitive-agent' or task.get('owner') == 'all') and task.get('phase') != '已完成':
        print(f"PROCESS_TASK:{task.get('id')}")
        found = True
        break
if not found:
    print("NO_PENDING_TASKS")
