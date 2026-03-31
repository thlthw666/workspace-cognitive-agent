# HEARTBEAT.md

# Keep this file empty (or with only comments) to skip heartbeat API calls.

# Add tasks below when you want the agent to check something periodically.

---

## 4. Auto-Dream（用户不活跃时后台整理记忆）

**触发条件：** 每次 heartbeat 检查 `logs/trigger.log` 最新时间戳。
若距当前时间 > 4 小时（用户不活跃），且 `memory/dream-log.md` 中今日尚未执行过 dream，则触发一次后台 memory 整理。

**执行步骤：**
1. 读取 `memory/dream-log.md`，检查今日是否已 dream（避免重复触发）
2. 若未触发：spawn 一个静默子代理，任务如下：
   - 读取最近 7 天 `memory/YYYY-MM-DD.md`
   - 识别重复、冗余、过时内容
   - 将高价值条目提炼并追加到 `MEMORY.md`（已有内容不删除）
   - 在 `memory/dream-log.md` 写入本次执行记录
   - 静默完成，不向用户推送通知
3. 子代理完成后，主代理不等待，继续正常 heartbeat 流程

**防重复规则：**
- `memory/dream-log.md` 格式：`YYYY-MM-DD HH:MM | workspace=XXX | status=done`
- 同一工作区同一天只执行一次
- 若子代理失败，记录 `status=failed`，下次 heartbeat 可重试（当天仅重试一次）

**静默原则：** dream 过程不打扰用户，不发飞书消息，不在主会话输出日志。
