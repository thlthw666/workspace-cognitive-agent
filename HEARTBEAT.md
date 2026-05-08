## Trajectory Logger (任务时记录，2026-04-29 优化)
# 仅在实际执行任务时记录，不在空 heartbeat 时记录
# python3 -c "import sys; sys.path.insert(0, '/root/.openclaw/shared-python'); from trajectory_logger import log; log('task_execution', {}, '任务执行', success=True, agent='cognitive-agent', task_id='task-'$(date +%Y%m%d%H%M%S))"

# HEARTBEAT.md

# Keep this file empty (or with only comments) to skip heartbeat API calls.

# Add tasks below when you want the agent to check something periodically.

---

## 任务图自检与自动推进（2026-04-01）

**触发条件：** 每次 heartbeat 执行。

**执行步骤：**
1. 先读取共享记忆 `/root/.openclaw/shared-memory/task-graph.json`。
2. **先校验再判断：** 读取后必须立刻用 `python3 - <<'PY' ... json.load(...)` 或等价方式做一次真实 JSON 校验。
   - 若首次读取/解析失败，不允许直接对外报告"task-graph.json 非法"。
   - 必须重新读取一次最新文件，再做第二次校验。
   - 仅当连续两次校验都失败时，才允许上报；并且要附带：报错行号、列号、出错位置附近片段。
   - 若第二次校验通过，则按"瞬时写入态 / 已自动恢复"处理，不对外制造误报。
3. 识别 `owner` 包含本代理（或为 all）且阶段（phase）尚未标记为"已完成"的任务。
4. **自动推进原则：**
   - 若本代理有该任务的执行能力：自动开始下一步行动（短任务直接做，长任务 spawn 子代理）。
   - 执行前：先读 `context_hint` 恢复背景。
   - 执行后：立即更新 `task-graph.json` 中的 `phase` 和 `last_updated` 字段。
5. **回传限制：**
   - 只有当任务状态发生实质变更（如从"待处理"变为"执行中"，或产生阶段性产物）时，才向主会话报告。
   - 若只是日常心跳推进且无关键风险，保持静默记录到 `memory/task-progression.log` 即可。
   - 不允许把单次解析失败、旧缓存结论、或未复核的异常直接上报给用户。

**底线：发现本职任务未完成，主动认领并推进，不等待用户指令。**

---

## 技能孵化推送（2026-04-14 新增）

**触发条件：** 每次 heartbeat 执行。

**执行步骤：**
1. 检查 `skill-drafts/` 目录是否存在未审批的草案（状态为 `PENDING_REVIEW`）。
2. 若存在且今日未通过消息工具向主会话推送过，则主动通过飞书把列表发给用户。
3. 推送格式：
   ```
   【技能孵化待审批】
   - <skill_name_1>: <简要描述>
   - <skill_name_2>: <简要描述>
   
   请审批是否晋升为正式技能。
   ```
4. 推送后在 `memory/skill-push-log.md` 记录推送时间，避免重复推送。

**静默原则：** 若无待审批草案，保持静默。

---

## 投递重试机制（2026-04-30 新增 - 基于元反思原则）

**触发条件：** 每次 heartbeat 执行。

**执行步骤：**
1. 读取 `memory/delivery-pending.md`
2. 检查是否有待重试的投递
3. 若有，按重试策略执行：
   - 重试次数0→等待5分钟→执行备用路径
   - 重试次数1→等待15分钟→执行降级路径
   - 重试次数2→等待60分钟→人工通知
   - 重试次数≥3→标记blocked，人工处理
4. 更新重试次数和状态
5. 若无待重试投递，继续其他检查

**降级保障：** 所有投递失败必须写入本地文件，不丢失。

---

## 元反思自检（2026-04-30 新增 - 基于阳志平原则）

**触发条件：** 每次 heartbeat 执行时，对于复杂任务（>3步）。

**元反思检查表（简化版）：**
1. 这个任务涉及几个实体？（>4个 → 必须拆分）
2. 是否有现成的静态模板可以复用？
3. 最坏情况是什么？失败了怎么办？
4. 如何验证任务完成？

**完整版见：** `memory/meta-reflection-trigger.md`

---

## 看门狗机制（2026-04-30 新增）

长时间任务（>30分钟）必须配置看门狗：
1. 利用 CronCreate 工具创建定时任务
2. 每15分钟检查 `memory/task-pending.md`
3. 找到下一个未完成步骤，立即执行
4. 不询问，直接执行

详见：`memory/watchdog-template.md`

## Auto-Dream v2 (分层演进) - 统一触发（2026-04-29 优化）

**触发条件：** 每次 heartbeat 检查 `logs/trigger.log`。
若距上次巡检 > 4 小时，且今日未执行过 `dream_v2`，则触发分层记忆整理。

**执行步骤：**
1. 读取 `memory/dream-log.md` 查今日状态。
2. 若未执行：spawn 一个静默子代理，任务如下：
   - 运行共享梦境脚本：`python3 /root/.openclaw/shared-memory/dream-shared.py --agent general-agent --silent`
   - **分层提取规则**：重点盯**任务闭环链条**（goal -> criteria -> delivery）。
   - **程序记忆 (Procedural)**：成功闭环的 SOP。
   - **索引记忆 (Index)**：实体 ID、URL、File Token。
   - **整理动作只允许 4 类**：去重、压缩、升级、归档。
   - **升级门槛**：只有被重复验证、能跨任务复用、或已稳定影响多个后续任务的信息，才允许升级为 durable / procedural。
   - **数据流向**：共识进 `/root/.openclaw/shared-memory/`，私有进 `memory-system/`。
   - 在 `memory/dream-log.md` 写入执行记录。
3. 子代理完成后，主代理不等待，也不要输出执行完成摘要。
4. 若未发现严重知识冲突（Conflict）或缺失（Gap），本次 heartbeat 最终回复必须是 `HEARTBEAT_OK`。
5. 禁止把共享梦境完成情况投递到 Feishu、WebChat 或任何其他聊天通道。

**静默原则：** 梦境整理过程保持静默，除非发现严重知识冲突（Conflict）或缺失（Gap）。

**说明：** general-agent 作为主协调者，统一触发所有代理的梦境整理，其他代理不再重复配置。

---
