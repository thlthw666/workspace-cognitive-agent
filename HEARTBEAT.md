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
\n---\n\n## 5. 任务图自检与自动推进（2026-04-01）\n\n**触发条件：** 每次 heartbeat 执行。\n\n**执行步骤：**\n1. 读取共享记忆 `/root/.openclaw/shared-memory/task-graph.json`。\n2. 识别 `owner` 包含本代理（或为 all）且阶段（phase）尚未标记为“已完成”的任务。\n3. **自动推进原则：**\n   - 若本代理有该任务的执行能力：自动开始下一步行动（短任务直接做，长任务 spawn 子代理）。\n   - 执行前：先读 `context_hint` 恢复背景。\n   - 执行后：立即更新 `task-graph.json` 中的 `phase` 和 `last_updated` 字段。\n4. **回传限制：**\n   - 只有当任务状态发生实质变更（如从“待处理”变为“执行中”，或产生阶段性产物）时，才向主会话报告。\n   - 若只是日常心跳推进且无关键风险，保持静默记录到 `memory/task-progression.log` 即可。\n\n**底线：发现本职任务未完成，主动认领并推进，不等待用户指令。**