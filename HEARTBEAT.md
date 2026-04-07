# HEARTBEAT.md

# Keep this file empty (or with only comments) to skip heartbeat API calls.

# Add tasks below when you want the agent to check something periodically.

---

## 4. Auto-Dream v2 (分层演进)

**触发条件：** 每次 heartbeat 检查 `logs/trigger.log`。
若距上次巡检 > 4 小时，且今日未执行过 `dream_v2`，则触发分层记忆整理。

**执行步骤：**
1. 读取 `memory/dream-log.md` 查今日状态。
2. 若未执行：spawn 一个静默子代理，任务如下：
   - 运行 `python3 scripts/dream_v2.py`。
   - **分层提取规则**：重点盯**任务闭环链条**（goal -> criteria -> delivery）。
   - **程序记忆 (Procedural)**：成功闭环的 SOP。
   - **索引记忆 (Index)**：实体 ID、URL、File Token。
   - **数据流向**：共识进 `/root/.openclaw/shared-memory/`，私有进 `memory-system/`。
   - 在 `memory/dream-log.md` 写入执行记录。
3. 子代理完成后，主代理不等待。

**静默原则：** 梦境整理过程保持静默，除非发现严重知识冲突（Conflict）或缺失（Gap）。

---

## 5. 任务图自检与自动推进（2026-04-01）

**触发条件：** 每次 heartbeat 执行。

**执行步骤：**
1. 先读取共享记忆 `/root/.openclaw/shared-memory/task-graph.json`。
2. **先校验再判断：** 读取后必须立刻用 `python3 - <<'PY' ... json.load(...)` 或等价方式做一次真实 JSON 校验。
   - 若首次读取/解析失败，不允许直接对外报告“task-graph.json 非法”。
   - 必须重新读取一次最新文件，再做第二次校验。
   - 仅当连续两次校验都失败时，才允许上报；并且要附带：报错行号、列号、出错位置附近片段。
   - 若第二次校验通过，则按“瞬时写入态 / 已自动恢复”处理，不对外制造误报。
3. 识别 `owner` 包含本代理（或为 all）且阶段（phase）尚未标记为“已完成”的任务。
4. **自动推进原则：**
   - 若本代理有该任务的执行能力：自动开始下一步行动（短任务直接做，长任务 spawn 子代理）。
   - 执行前：先读 `context_hint` 恢复背景。
   - 执行后：立即更新 `task-graph.json` 中的 `phase` 和 `last_updated` 字段。
5. **回传限制：**
   - 只有当任务状态发生实质变更（如从“待处理”变为“执行中”，或产生阶段性产物）时，才向主会话报告。
   - 若只是日常心跳推进且无关键风险，保持静默记录到 `memory/task-progression.log` 即可。
   - 不允许把单次解析失败、旧缓存结论、或未复核的异常直接上报给用户。

**底线：发现本职任务未完成，主动认领并推进，不等待用户指令。**