# Growth Log

## 2026-03-20 初始化
- agent-evolution-ledger 系统首次初始化。
- 四个核心文件就位：About / Evolution-Rules / Observations / Growth-Log。

## 2026-04-07 纠正：人物视角触发必须走对应 skill
- 触发场景：用户明确指出“只要我提到王阳明视角，就要调用王阳明技能”。
- 我之前的问题：虽然读了 `wang-yangming-perspective` 的 `SKILL.md` 并按其边界回答，但没有在答复中把“已按 skill 触发规则执行”表达得足够直接，导致用户感知为“没调 skill”。
- 正确做法：今后只要用户明确提到“王阳明视角”，默认先激活并遵循 `wang-yangming-perspective` skill；若属高外部性问题，再在此基础上做降权和现代补层。
- 后续动作：将这条要求写入 durable memory，并在相关回答里更明确地体现“已触发对应人物 skill”。
