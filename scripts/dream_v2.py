#!/usr/bin/env python3
"""
Auto-Dream v2 — 记忆进化与技能孵化
只在 insight 通过质量门槛时才生成草案，避免空模板污染 skill-drafts/。
"""

import json
import os
import re
import sys
from datetime import datetime

WORKSPACE_DIR = "/root/.openclaw/workspace-cognitive-agent"
GROWTH_LOG = os.path.join(WORKSPACE_DIR, "memory-system/Growth-Log.abstract.md")
SKILL_DRAFTS_DIR = os.path.join(WORKSPACE_DIR, "skill-drafts")

# ---------- 质量门槛规则 ----------
MIN_INSIGHT_CHARS = 15      # 至少15字符才够格生成 skill
MIN_ACTIONABLE_WORDS = 2    # 至少包含2个动作词/实义动词
# "test"/"tmp" 不加入 REJECT_KEYWORDS，因为它们可能出现在规则正文里（如"禁收 TEST/TMP"），造成误判
REJECT_KEYWORDS = ["TODO", "TBD", "以后再做", "待定", "示例", "测试"]

SKIP_PATTERNS = [
    re.compile(r"^.{0,5}$"),                        # 太短
    re.compile(r"^\d{4}-\d{2}-\d{2}：?\s*$"),     # 只有日期
    re.compile(r"^[-*]\s*$"),                       # 只有列表符号
    re.compile(r"^\d+\.$"),                         # 只有编号
]

# 动作词表：出现这些词说明有操作内容
ACTION_WORDS = [
    "统一", "规范", "必须", "禁止", "默认", "优先",
    "调用", "写入", "读取", "执行", "检查", "验证",
    "更新", "创建", "生成", "推送", "发送", "路由",
    "切换", "修复", "改进", "优化", "落地", "采用",
    "使用", "不用", "改用", "禁止", "强制", "要求",
]


def ensure_dir(path):
    if not os.path.exists(path):
        os.makedirs(path)


def extract_insights():
    """从 Growth-Log.abstract.md 提取所有 bullet insight 行。"""
    if not os.path.exists(GROWTH_LOG):
        return []
    with open(GROWTH_LOG, "r", encoding="utf-8") as f:
        content = f.read()
    # 匹配 "- 2026-04-13：内容" 或 "- 2026-04-13 内容"
    # `re.MULTILINE` 让 `^` 匹配每行行首，而非只匹配整个字符串开头
    insights = re.findall(r"- \d{4}-\d{2}-\d{2}：(.*)", content, re.MULTILINE)
    return [i.strip() for i in insights if i.strip()]


def is_reject(insight):
    """命中拒绝关键词，直接过滤。"""
    upper = insight.upper()
    return any(k.upper() in upper for k in REJECT_KEYWORDS)


def is_too_short(insight):
    """命中跳过模式（正则），直接过滤。"""
    return any(p.match(insight) for p in SKIP_PATTERNS)


def count_action_words(insight):
    """统计动作词数量。"""
    return sum(1 for w in ACTION_WORDS if w in insight)


def passes_quality_gate(insight):
    """
    质量门槛检查。
    必须同时满足：
    1. 字符数 >= MIN_INSIGHT_CHARS
    2. 不命中任何跳过模式
    3. 不命中拒绝关键词
    4. 动作词数 >= MIN_ACTIONABLE_WORDS
    """
    if is_too_short(insight):
        return False, "skip_pattern"
    if is_reject(insight):
        return False, "reject_keyword"
    if len(insight) < MIN_INSIGHT_CHARS:
        return False, "too_short"
    if count_action_words(insight) < MIN_ACTIONABLE_WORDS:
        return False, "not_actionable"
    return True, "pass"


def is_already_promoted(insight: str) -> bool:
    """
    检查 insight 是否已被晋升到正式 skill 里。
    对操作类 insight（含 --boxes / 回读验收 等），只要 skill 里同时出现
    核心操作词 + 相关上下文，即认为已晋升，防止重复晋升同一规范。
    """
    skills_dir = "/root/.openclaw/skills"
    if not os.path.exists(skills_dir):
        return False

    # 操作类 insight 的特征集（从 insight 正文提取的操作关键词）
    op_keywords = []
    if "--boxes" in insight:
        op_keywords.append("--boxes")
    if "回读验收" in insight:
        op_keywords.append("回读验收")
    if "dino note detail" in insight:
        op_keywords.append("dino note detail")

    # 非操作类 insight：跳过检查（不拦截）
    if not op_keywords:
        return False

    # 扫描所有 SKILL.md
    # 命中标准：在同一个文件里，op_keyword 命中 + 上下文相关词也命中
    context_keywords = ["正式库", "Dinox", "dino"]
    for root, dirs, files in os.walk(skills_dir):
        if any(x in root for x in ["skill-drafts", "vendor", ".git", "node_modules"]):
            continue
        for fname in files:
            if fname != "SKILL.md":
                continue
            fpath = os.path.join(root, fname)
            try:
                with open(fpath, "r", encoding="utf-8", errors="ignore") as f:
                    text = f.read()
                op_hit = any(kw in text for kw in op_keywords)
                ctx_hit = any(kw in text for kw in context_keywords)
                if op_hit and ctx_hit:
                    return True
            except Exception:
                pass
    return False


def expand_with_llm(insight: str) -> str:
    """
    用 LLM 把短 insight 展开为完整的 SKILL.md 正文。
    如果调用失败，返回 None（不生成草案而不是生成空草案）。
    """
    prompt = f"""你是一个技能作者。把下面这条从工作日志中提炼出的经验，直接写成一个完整的 SKILL.md 文件。

要求：
1. 不要模板占位符，每个 [ ] 都要填满
2. 触发条件、工具序列、失效条件、验收标准全部写清楚
3. 直接写 Markdown 正文，文件头只需要 name/description/status 三个字段
4. 内容必须是可执行的，不要空洞原则

原始 insight：
{insight}

请直接输出完整的 SKILL.md 内容（不含代码块标记）："""

    import subprocess
    env = os.environ.copy()
    # 优先用 o4-mini，兼顾成本和可用性
    model = os.environ.get("DRAFT_MODEL", "openai/o4-mini")

    try:
        result = subprocess.run(
            [
                "openai", "models", "invoke", model,
                "--prompt", prompt,
                "--max-tokens", "1200",
                "--no-stream"
            ],
            capture_output=True,
            text=True,
            timeout=60,
            env=env,
        )
        if result.returncode == 0 and result.stdout.strip():
            output = result.stdout.strip()
            # 去掉可能的 markdown 代码块包装
            output = re.sub(r"^```markdown\s*", "", output)
            output = re.sub(r"^```\s*", "", output)
            output = re.sub(r"\s*```$", "", output)
            return output
        else:
            print(f"[WARN] LLM 调用失败: {result.stderr[:200]}", file=sys.stderr)
            return None
    except FileNotFoundError:
        # openai CLI 不存在，尝试 curl 直接调
        pass
    except Exception as e:
        print(f"[WARN] LLM 调用异常: {e}", file=sys.stderr)

    # 兜底：完全无法调用 LLM 时，生成一个有实质内容的最小草案
    # 而不是空模板
    return f"""---
name: auto-draft-{datetime.now().strftime('%Y%m%d%H%M%S')}
description: 基于经验沉淀自动生成的技能草案：{insight[:60]}
status: PENDING_REVIEW
source: Growth-Log
---

# 技能草案：{insight[:40]}

## 触发条件
当出现以下任一信号时触发：
- {insight[:60]}

## 核心规则

### 强制执行
- {insight}

### 验收标准
- 执行后结果可观测、可回溯
- 不污染正式库（TEST/TMP/stub 禁止进入）

## 失效条件
- 相关工作流已废弃或被新规范替代

## 待人工补充
- 具体工具调用序列
- 错误处理路径
- 与其他技能的边界划分
"""


def create_skill_draft(insight: str, expanded_content: str):
    """写入草案文件，文件名不含空模板标记。"""
    ensure_dir(SKILL_DRAFTS_DIR)
    timestamp = datetime.now().strftime("%Y%m%d%H%M%S")
    # 用 insight 内容生成有意义的名字
    safe_name = re.sub(r"[^a-zA-Z0-9\u4e00-\u9fff]", "_", insight[:20])
    filename = f"draft_{timestamp}_{safe_name}.md"
    draft_path = os.path.join(SKILL_DRAFTS_DIR, filename)

    # expanded_content 可能已有 frontmatter（fallback 或 LLM 生成），
    # 为避免重复，只在内容本身无 frontmatter 时才添加头部
    if expanded_content.strip().startswith("---"):
        draft_content = expanded_content.strip()
    else:
        draft_content = f"---\nname: auto-draft-{timestamp}\ndescription: {insight[:80]}\nstatus: PENDING_REVIEW\nsource: Growth-Log\n---\n\n{expanded_content}"

    with open(draft_path, "w", encoding="utf-8") as f:
        f.write(draft_content)
    return draft_path


def log_skipped(insight: str, reason: str):
    """记录被过滤的条目（可选，便于后续调参）。"""
    log_path = os.path.join(WORKSPACE_DIR, "memory/dream-v2-skipped.md")
    entry = f"- {datetime.now().strftime('%Y-%m-%d %H:%M')} | {reason} | {insight[:60]}\n"
    ensure_dir(os.path.dirname(log_path))
    with open(log_path, "a", encoding="utf-8") as f:
        f.write(entry)


def main():
    insights = extract_insights()
    if not insights:
        print("[INFO] No insights found.")
        return

    generated = 0
    skipped = 0

    for insight in insights:
        passes, reason = passes_quality_gate(insight)
        if not passes:
            log_skipped(insight, reason)
            skipped += 1
            print(f"[FILTER] {reason}: {insight[:40]}")
            continue

        # 已晋升检查
        if is_already_promoted(insight):
            log_skipped(insight, "already_promoted")
            skipped += 1
            print(f"[SKIP] Already promoted: {insight[:40]}")
            continue

        print(f"[PROCESS] {insight[:50]}")
        expanded = expand_with_llm(insight)
        if expanded is None:
            # LLM 失败且无兜底，不生成空草案
            skipped += 1
            print(f"[SKIP] LLM failed, no fallback: {insight[:40]}")
            continue

        path = create_skill_draft(insight, expanded)
        generated += 1
        print(f"[SUCCESS] Draft created: {os.path.basename(path)}")

    print(f"\nDone. generated={generated}, skipped={skipped}")
    if generated == 0:
        print("No drafts created (all insights filtered).")


if __name__ == "__main__":
    main()
