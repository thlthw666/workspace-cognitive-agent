# Local Procedural Memory (Cognitive Agent)
_Workspace-specific "How-to" logic._

## P-LOCAL-2026-04-03-01 Feishu 当前会话排查收口
- **Condition**: 在 cognitive-agent 的当前 Feishu 会话里做问题排查，需要使用 `exec` / `process`。
- **Goal**: 避免后台进程完成通知回刷当前会话，污染上下文并制造“系统还在乱说话”的噪声。
- **Criteria**:
  1. 优先使用一次跑完的短命令，不留后台尾巴；
  2. 若 `exec` 返回 still running，必须继续 `poll` 到完成，或主动 `kill` 收口；
  3. 排查检索优先小范围、可收敛命令，避免高噪声全盘扫描；
  4. 回复前确认没有遗留未收口进程。
- **Delivery**: 诊断结论已给出，且当前会话不再继续收到该轮排查产生的 `Exec completed / Exec failed` 系统回执。
- **Recipe**:
  1. 先用最小命令拿到根因证据；
  2. 若命令可能超时，宁可拆小，也不要直接遗留后台 `exec`；
  3. 一旦出现 still running，立刻用 `process poll` 或 `process kill` 收口；
  4. 收口后再回复用户，避免把系统回执留给后续消息。

## P-LOCAL-2026-04-04-01 Auto-Dream 任务推进证据回退（cognitive-agent）
- **Condition**: cognitive-agent 执行 Auto-Dream v2 时，`memory/YYYY-MM-DD.md` 今日/昨日均缺失，且脚本输出 `No logs found for today.`。
- **Goal**: 仍基于本工作区最近可验证的闭环推进证据完成记忆沉淀，不把跨代理 kickoff 误判为本地已完成。
- **Criteria**:
  1. 必须先真实执行 `python3 scripts/dream_v2.py`；
  2. daily log 缺失时，回退到 `memory/task-progression.log`，只取最近与 dream / heartbeat 收口相关的闭环记录；
  3. `task-graph` 或其他代理的 `spawned_subagent` 只算 kickoff，不能替代本地 `memory/dream-log.md` 的完成证明；
  4. 本地层只写 workspace-specific procedure / index，跨代理共识再写入 shared-memory；
  5. 结束前必须在 `memory/dream-log.md` 追加一条带 source tier 的 done 记录。
- **Delivery**: cognitive-agent 当日 dream-log 已补齐；本地 `memory-system/Procedural.md` 与 `memory-system/Index.md` 已更新；本地完成状态可由 `memory/dream-log.md` 单点确认。
- **Recipe**:
  1. 先运行脚本，保留真实执行证据；
  2. 若无 daily source，则转查 `memory/task-progression.log` 中最近的 `spawned_*dream*` / `autodream-v2-evolution` / 已闭环 heartbeat 事件；
  3. 只提炼具备 `goal -> criteria/evidence -> delivery/result` 的闭环，不搬运重复 no-op heartbeat；
  4. 先写本地 Procedural / Index，再把可复用规则补入 shared-memory；
  5. 最后在 `memory/dream-log.md` 记录 `source_tier=tier3-task-progression` 与核心写入位置。

## P-LOCAL-2026-04-05-01 复用全局共享技能安装（cognitive-agent）
- **Condition**: cognitive-agent 需要使用一组来自 GitHub 仓库的 skills，且目标是让 6 个代理共用同一份安装结果。
- **Goal**: 避免各 workspace 重复克隆/重复安装，统一复用全局共享目录中的技能与依赖。
- **Criteria**:
  1. 仓库主体落在全局 vendor 目录，而不是散落到各 workspace；
  2. 对外暴露通过 `/root/.openclaw/skills/ljg-*` 软链完成，保证各代理从同一入口读取；
  3. 关键子项目依赖（本次为 `ljg-card`）已完成安装，缺失运行依赖已补齐；
  4. 即使 Git 直连失败，也要有可验证的 tarball 回退路径，不因拉取方式变化破坏最终交付。
- **Delivery**: cognitive-agent 后续直接复用全局技能目录即可，不需要在本地 workspace 重新安装同一套 `ljg-skills`。
- **Recipe**:
  1. 先确认全局仓库目录 `/root/.openclaw/vendor/ljg-skills` 已存在；
  2. 再确认 `/root/.openclaw/skills/ljg-*` 软链已暴露给代理技能搜索路径；
  3. 若某个子技能依赖运行时，优先在全局仓库内补齐依赖，而不是在各 workspace 各装一遍；
  4. Git 直连失败时，可接受 codeload tarball 安装，只要最终软链入口与依赖完整；
  5. 以后遇到同类共享技能需求，默认先查全局 vendor/skills 两层是否已可复用。

## P-MEM-2026-04-08-01 Local Memory MECE Boundary
- **Condition**: 对本工作区做记忆整理、召回前置或跨轮收口时。
- **Goal**: 保持 Daily / Durable / Procedural / Index / Shared 分层清晰，不把碎片会话直接堆进长期记忆。
- **Recipe**:
  1. `memory/YYYY-MM-DD.md` 只放当天原始事实、阶段结果、checkpoint 与阻塞；
  2. `MEMORY.md` 只收稳定偏好、长期决策、长期有效事实；
  3. `memory-system/Procedural.md` / `Evolution-Rules.md` 只收可复用 SOP 与纠错规则；
  4. `memory-system/Index.md` 只登记链接、路径、ID、报告锚点；
  5. `YYYY-MM-DD-HHMM.md` 碎片先并入同日主文件，再归档到 `memory/archive/merged-fragments/YYYY-MM/`；
  6. `dream-log.md` / `working-buffer.md` / `flush-history.md` / `daily_learnings.md` 这类运行附件只留本地辅助层，不直接晋升到 Durable。
- **Delivery**: 本地 `memory/.abstract`、`shared-memory-pointer.md` 与审计报告可单点说明记忆边界。
