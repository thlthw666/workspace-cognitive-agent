tags: [memory, lifecycle:P0]
lifecycle: P0

## 兜底策略模板（强制）

每个P0任务必须包含：

### 主路径（Primary）
- 执行方案A
- 预期成功

### 备用路径（Fallback 1）
- 若主路径失败，执行方案B
- 触发条件：方案A失败

### 降级路径（Fallback 2）
- 若备用路径失败，执行方案C
- 触发条件：方案B也失败

### 降级保障
- 若所有路径失败：写入memory/error-log.md + 标记待重试

---

## 飞书投递三层防御（详细）

### 第一层（主投递）
```python
result = message.send(channel="feishu", message="内容", target="ou_xxx")
if result.success:
    return "delivered"
```

### 第二层（省略target自动路由）
```python
# 若第一层失败，尝试省略target
result = message.send(channel="feishu", message="内容")
# 让系统自动路由到当前会话
if result.success:
    return "delivered"
```

### 第三层（降级投递）
```python
# 若第二层失败，写入本地文件
import os
from datetime import datetime

msg_id = f"msg_{datetime.now().strftime('%Y%m%d%H%M%S')}"
os.makedirs("/tmp/delivery", exist_ok=True)
with open(f"/tmp/delivery/{msg_id}.txt", "w") as f:
    f.write(message_content)

# 同时记录到待重试列表
append_to_memory("memory/delivery-pending.md", {
    "msg_id": msg_id,
    "content": message_content,
    "timestamp": datetime.now().isoformat(),
    "retry_count": 0,
    "status": "pending"
})
return "degraded"
```

---

## 重试策略

| 重试次数 | 等待时间 | 策略 |
|---------|---------|------|
| 第1次失败 | 5分钟后 | 备用路径 |
| 第2次失败 | 15分钟后 | 降级路径 |
| 第3次失败 | 60分钟后 | 人工通知 |
| 均失败 | - | 标记blocked |
