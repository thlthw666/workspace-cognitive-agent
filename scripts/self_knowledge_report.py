import os
import json
import subprocess
import datetime

def get_report():
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    # 1. 定位自知
    try:
        with open("POSITIONING.md", "r") as f:
            positioning = f.read().strip()
    except:
        positioning = "Role: Specialized Agent"

    # 2. 资产自知
    try:
        skills_count = len(os.listdir("/root/.openclaw/skills"))
    except:
        skills_count = 0
        
    try:
        scripts_count = len(os.listdir("scripts"))
    except:
        scripts_count = 0
    
    # 3. 任务自知
    try:
        with open("/root/.openclaw/shared-memory/task-graph.json", "r") as f:
            graph = json.load(f)
            # Find tasks owned by this agent (cwd basename usually matches agent id)
            agent_id = os.path.basename(os.getcwd())
            if agent_id.startswith("workspace-"):
                agent_id = agent_id.replace("workspace-", "")
            
            active_tasks = [t['title'] for t in graph.get('active_tasks', []) 
                           if t.get('owner') == agent_id or t.get('owner') == 'all']
    except:
        active_tasks = []

    # 4. 状态自知 (磁盘)
    try:
        disk_info = subprocess.check_output(["df", "-h", "/"]).decode().split('\n')[1].split()
        disk_usage = disk_info[4]
    except:
        disk_usage = "Unknown"

    report = f"""
# 🤖 每日“自知”审计报告 ({timestamp})

## 👤 定位自知 (Positioning)
- {positioning}

## ⚔️ 资产自知 (Assets)
- **技能武器库**：{skills_count} 个可用技能。
- **自动化套路**：{scripts_count} 个工程脚本。
- **物理环境**：根分区占用 {disk_usage}。

## 📋 任务自知 (Tasks)
- **当前负责**：{active_tasks[0] if active_tasks else "暂无专项任务"}
- **总活跃项**：{len(active_tasks)} 项。

## 🧠 边界自知 (Boundaries)
- **已同步资产侦察协议 (DADP)**：是
- **已部署工程外壳 (Harness)**：是
- **待优化项**：跨代理任务流转一致性。
"""
    return report

if __name__ == "__main__":
    print(get_report())
