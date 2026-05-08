import json
import os
try:
    with open('/root/.openclaw/shared-memory/task-graph.json', 'r') as f:
        data = json.load(f)
    print("OK")
except Exception as e:
    print(f"Error: {e}")
