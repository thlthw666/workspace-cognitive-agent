# Local Index Memory (Cognitive Agent)
_Workspace-specific "Where-is" mappings._

## I-LOCAL-2026-04-03-01 Auto-Dream v2（cognitive-agent）
- **Workspace**: `/root/.openclaw/workspace-cognitive-agent`
- **Runner**: `python3 scripts/dream_v2.py`
- **Source log fallback rule**: 优先 `memory/YYYY-MM-DD.md`，缺失则回退前一日。
- **This run source**: `/root/.openclaw/workspace-cognitive-agent/memory/2026-04-02.md`
- **Local procedural memory**: `/root/.openclaw/workspace-cognitive-agent/memory-system/Procedural.md`
- **Local index memory**: `/root/.openclaw/workspace-cognitive-agent/memory-system/Index.md`
- **Execution log**: `/root/.openclaw/workspace-cognitive-agent/memory/dream-log.md`

## I-LOCAL-2026-04-04-01 Auto-Dream v2 证据源（cognitive-agent）
- **Workspace**: `/root/.openclaw/workspace-cognitive-agent`
- **Runner**: `python3 scripts/dream_v2.py`
- **Script result**: `No logs found for today.`
- **Source tier used**: `tier3-task-progression`
- **Evidence file**: `/root/.openclaw/workspace-cognitive-agent/memory/task-progression.log`
- **Evidence anchors**: `2026-04-04 04:01 spawned_subagent`；`2026-04-02 02:10 task=autodream-v2-evolution`
- **Local completion proof**: `/root/.openclaw/workspace-cognitive-agent/memory/dream-log.md`
- **Local procedural memory**: `/root/.openclaw/workspace-cognitive-agent/memory-system/Procedural.md`
- **Local index memory**: `/root/.openclaw/workspace-cognitive-agent/memory-system/Index.md`
- **Shared write targets**: `/root/.openclaw/shared-memory/Procedural.md`；`/root/.openclaw/shared-memory/Index.md`

## I-MEM-2026-04-08-01 Memory Audit Anchors
- **Local Abstract**: `/root/.openclaw/workspace-cognitive-agent/memory/.abstract`
- **Shared Pointer**: `/root/.openclaw/workspace-cognitive-agent/memory/shared-memory-pointer.md`
- **Audit Report**: `/root/.openclaw/workspace-cognitive-agent/reports/memory-mece/memory-mece-audit-2026-04-08.md`
- **Fragment Archive Root**: `/root/.openclaw/workspace-cognitive-agent/memory/archive/merged-fragments`
- **Shared Rollup**: `/root/.openclaw/shared-memory/memory-mece-rollup-2026-04-08.md`

## I-LOCAL-2026-04-09-01 Auto-Dream v2 Closeout (cognitive-agent)
- **Workspace**: `/root/.openclaw/workspace-cognitive-agent`
- **Runner**: `python3 scripts/dream_v2.py`
- **Script result**: `No logs found for today.`
- **Source tier used**: `tier3-task-progression+tier4-task-graph`
- **Closed-loop evidence**: `2026-04-09 01:31 CST | heartbeat | dinox-shared-knowledge-base | action=archived-report`
- **Source report**: `/root/.openclaw/workspace-cognitive-agent/reports/memory-mece/memory-mece-audit-2026-04-08.md`
- **Archived note_id**: `019d6e2a-49ca-7590-ad30-de9ea7b8d143`
- **Local completion proof**: `/root/.openclaw/workspace-cognitive-agent/memory/dream-log.md`
- **Shared write targets**: `/root/.openclaw/shared-memory/Procedural.md`；`/root/.openclaw/shared-memory/Index.md`
