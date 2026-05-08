import os
import json

WORKSPACE_DIR = "/root/.openclaw/workspace-cognitive-agent"
SKILL_DRAFTS_DIR = os.path.join(WORKSPACE_DIR, "skill-drafts")

def get_drafts():
    if not os.path.exists(SKILL_DRAFTS_DIR):
        return []
    
    drafts = []
    for filename in os.listdir(SKILL_DRAFTS_DIR):
        if filename.endswith(".md"):
            drafts.append(filename)
    return drafts

def format_notification(drafts):
    if not drafts:
        return ""
        
    msg = f"石头哥，今日技能工单待审批（共 {len(drafts)} 个）：\n\n"
    for draft in drafts:
        msg += f"- `{draft}`\n"
    msg += "\n你可以回复『查看第一个』，或者『全部拒绝』。这些都在 `skill-drafts/` 目录下。"
    return msg

if __name__ == "__main__":
    drafts = get_drafts()
    msg = format_notification(drafts)
    if msg:
        # Instead of directly sending via a python script we don't have configured,
        # we will print it so a cron job wrapper or the heartbeat runner can pick it up.
        print(msg)
