# Growth Log

## 2026-03-20 初始化
- agent-evolution-ledger 系统首次初始化。
- 四个核心文件就位：About / Evolution-Rules / Observations / Growth-Log。

## 2026-04-07 纠正：人物视角触发必须走对应 skill
- 触发场景：用户明确指出“只要我提到王阳明视角，就要调用王阳明技能”。
- 我之前的问题：虽然读了 `wang-yangming-perspective` 的 `SKILL.md` 并按其边界回答，但没有在答复中把“已按 skill 触发规则执行”表达得足够直接，导致用户感知为“没调 skill”。
- 正确做法：今后只要用户明确提到“王阳明视角”，默认先激活并遵循 `wang-yangming-perspective` skill；若属高外部性问题，再在此基础上做降权和现代补层。
- 后续动作：将这条要求写入 durable memory，并在相关回答里更明确地体现“已触发对应人物 skill”。

## 2026-04-09 纠正：Dinox 共享库写入规范已升级
- 触发场景：用户同步 tech-explorer 已完成共享库第一轮止血，并要求我立即改用共享手册最新版。
- 我之前的问题：本地 `TOOLS.md` 里的 Dinox 速查仍保留旧参数 `--zettel_boxes`，也没有把“正式库只收 canonical card / SOP / 长期结论、写后必须 detail 回读验收”的新约束写死。
- 正确做法：以后 Dinox CLI 统一使用 `--boxes`；正式库禁止写入 TEST/TMP、阶段汇报、日报快照、半成品 stub；不确定是否达标时先放待审区 `六代理共享知识库-待审区`；写后必须 `dino note detail <note_id>` 回读验收。
- 后续动作：已同步更新本地 `TOOLS.md`，后续凡涉及 Dinox 共享库写入，先按共享手册检查准入，再执行写后回读。
