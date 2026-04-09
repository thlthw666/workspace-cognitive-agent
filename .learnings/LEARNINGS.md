# LEARNINGS

## 2026-04-09 Dinox shared box rule upgrade
- What happened: 用户同步 Dinox 共享库已完成第一轮止血，正式库准入规则与 CLI 参数已升级。
- Correction: Dinox CLI 统一使用 `--boxes`；正式库只收长期复用的 canonical card / SOP / 研究结论；写后必须 `dino note detail <note_id>` 回读验收；不确定是否达标时先放待审区。
- Do differently: 后续任何 Dinox 共享库写入前，先检查共享手册 `/root/.openclaw/shared-memory/dinox-shared-box.md` 最新版，并按写后回读验收收口。
