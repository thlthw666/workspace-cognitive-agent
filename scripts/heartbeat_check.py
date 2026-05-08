import os
import json
from datetime import datetime

def check_dream_v2():
    log_file = "memory/dream-log.md"
    today = datetime.now().strftime("%Y-%m-%d")
    
    if os.path.exists(log_file):
        with open(log_file, "r") as f:
            content = f.read()
            if today in content:
                return False 
    return True 

def check_task_graph():
    graph_path = "/root/.openclaw/shared-memory/task-graph.json"
    if not os.path.exists(graph_path):
        return None
        
    try:
        with open(graph_path, "r") as f:
            data = json.load(f)
            return data
    except Exception as e:
        try:
            with open(graph_path, "r") as f:
                data = json.load(f)
                return data
        except:
            return "ERROR"

if __name__ == "__main__":
    dream_needed = check_dream_v2()
    graph = check_task_graph()
    
    print(f"DREAM:{dream_needed}")
    print(f"GRAPH:{graph}")
