import os
from datetime import datetime

log_file = "memory/dream-log.md"
if not os.path.exists(log_file):
    print("ACTION: trigger_dream")
else:
    today = datetime.now().strftime("%Y-%m-%d")
    with open(log_file, 'r') as f:
        content = f.read()
        if today not in content:
            print("ACTION: trigger_dream")

task_file = "/root/.openclaw/shared-memory/task-graph.json"
if os.path.exists(task_file):
    print("ACTION: check_tasks")
