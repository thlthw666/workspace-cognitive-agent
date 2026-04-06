# Dinox 卡片 Schema v1

> 目标：把 Karpathy 式「Agent 持续维护知识库」方案，真正落成可执行的 Dinox 卡片结构，而不是停留在摘要层。

---

## 0. 结论先行

这套 schema 的核心思想只有一句：

> **原始资料不等于知识卡片；知识卡片也不等于交付文档。**

所以要严格分三层：

1. **Raw Source**：原始资料，负责可追溯
2. **Canonical Cards**：Dinox 卡片层，负责可编译、可更新、可链接
3. **Delivery Docs**：飞书文档层，负责可读、可协作、可交付

Dinox 只承担第 2 层。

---

## 1. 设计目标

这套 schema 要同时满足 6 件事：

1. **知识可复利**：一次提炼，后面多次复用
2. **更新可增量**：新来源进来后，不是重写全库，而是局部更新
3. **结构可查询**：能按主题、实体、观点、冲突、决策检索
4. **Agent 可维护**：单卡粒度清晰，避免长文难改
5. **关系可显化**：卡片之间有明确 link 规则
6. **结果可升格**：成熟结论可以升格到飞书文档交付

---

## 2. 顶层对象模型

建议把 Dinox 卡片固定为 8 类。

### 2.1 Source Card（来源卡）
**作用**：记录原始资料的来源信息与阅读价值。

**适合承载**：
- 微信文章
- 网页
- PDF
- 视频转录
- 访谈
- 数据集说明

**最小字段**：
- `card_type`: `source`
- `source_id`: 唯一来源 ID
- `title`: 原文标题
- `source_type`: wechat / web / pdf / video / talk / data
- `author`
- `publisher`
- `published_at`
- `original_url`
- `ingested_at`
- `summary_short`
- `credibility_level`: high / medium / low
- `topic_refs`: 关联主题卡
- `entity_refs`: 关联实体卡
- `claim_refs`: 关联观点卡
- `raw_path`: 本地 raw md/json 路径

**它回答的问题**：
- 这是什么来源？
- 靠不靠谱？
- 值不值得继续编译？
- 它影响哪些主题？

---

### 2.2 Topic Card（主题卡）
**作用**：承接一个持续生长的主题，不绑定单一来源。

**示例**：
- Agent 知识管理
- Personal Wiki
- Knowledge Compilation
- LLM-driven Knowledge Maintenance

**最小字段**：
- `card_type`: `topic`
- `topic_id`
- `topic_name`
- `scope`
- `status`: seed / active / mature / fragmented / deprecated
- `core_question`
- `current_thesis`
- `key_claim_refs`
- `key_entity_refs`
- `key_source_refs`
- `related_topic_refs`
- `open_questions`
- `last_reviewed_at`

**它回答的问题**：
- 这个主题目前到底讲到了哪？
- 当前主判断是什么？
- 哪些来源和观点构成了主干？
- 还有哪些空缺没补？

---

### 2.3 Claim Card（观点卡）
**作用**：承接一个可判断真伪、可被证据支撑或反驳的命题。

**示例**：
- “RAG 缺少积累性”
- “Query 结果应该回写到知识层”
- “长文系统维护负担应交给 LLM”

**最小字段**：
- `card_type`: `claim`
- `claim_id`
- `claim_statement`
- `claim_kind`: descriptive / causal / normative / strategic
- `confidence`: low / medium / high
- `status`: draft / supported / contested / superseded
- `evidence_for_refs`
- `evidence_against_refs`
- `source_refs`
- `topic_refs`
- `entity_refs`
- `counterexamples`
- `failure_conditions`
- `updated_at`

**它回答的问题**：
- 这个判断到底是什么？
- 证据链在哪？
- 有哪些反例？
- 什么条件出现时它会失效？

---

### 2.4 Entity Card（实体卡）
**作用**：承接人、组织、产品、项目、概念对象的持续档案。

**示例**：
- Karpathy
- Obsidian
- Claude Code
- Codex
- Dinox
- Feishu

**最小字段**：
- `card_type`: `entity`
- `entity_id`
- `entity_name`
- `entity_type`: person / org / product / framework / concept
- `one_line_definition`
- `topic_refs`
- `claim_refs`
- `source_refs`
- `aliases`
- `related_entities`
- `status`: active / archived / deprecated
- `last_updated_at`

**它回答的问题**：
- 这个实体是谁/是什么？
- 它在这个知识网络里扮演什么角色？
- 和哪些主题、观点强绑定？

---

### 2.5 Workflow Card（工作流卡）
**作用**：承接可以重复执行的流程，而不是一次性结论。

**示例**：
- 微信文章 → Raw → Dinox → 飞书
- Ingest → Query → Lint
- Source 抽取 → Claim 编译 → Delivery 升格

**最小字段**：
- `card_type`: `workflow`
- `workflow_id`
- `workflow_name`
- `goal`
- `entry_conditions`
- `inputs`
- `steps`
- `decision_points`
- `outputs`
- `lint_rules`
- `failure_modes`
- `success_criteria`
- `related_topic_refs`

**它回答的问题**：
- 这件事到底怎么做？
- 哪些步骤固定？
- 哪些环节最容易失败？

---

### 2.6 Decision Card（决策卡）
**作用**：承接已经拍板的方案与取舍。

**示例**：
- 不做 Dinox / 飞书 二选一，而做分层架构
- Dinox 承担 canonical layer，飞书承担 delivery layer

**最小字段**：
- `card_type`: `decision`
- `decision_id`
- `decision_title`
- `decision_statement`
- `context`
- `alternatives`
- `why_this`
- `tradeoffs`
- `risks`
- `triggered_by`
- `source_refs`
- `topic_refs`
- `effective_from`
- `review_after`

**它回答的问题**：
- 最后拍板是什么？
- 为什么这么选？
- 当时没选的方案有哪些？
- 何时该重新评估？

---

### 2.7 FAQ Card（问答卡）
**作用**：把高频问答从一次性回复升级为复用资产。

**示例**：
- Dinox 能不能替代飞书？
- 为什么 Raw Sources 不能直接当知识卡？
- 什么时候该升格为飞书文档？

**最小字段**：
- `card_type`: `faq`
- `faq_id`
- `question`
- `short_answer`
- `long_answer`
- `topic_refs`
- `claim_refs`
- `source_refs`
- `related_decision_refs`
- `last_verified_at`

**它回答的问题**：
- 针对重复问题，系统已有的最优答案是什么？

---

### 2.8 Conflict Card（冲突卡）
**作用**：承接相互矛盾的判断、来源或结论。

**示例**：
- 某来源说不需要向量库，另一个来源认为规模一大必须要检索增强
- 某主题卡里的主判断已被新资料挑战

**最小字段**：
- `card_type`: `conflict`
- `conflict_id`
- `conflict_title`
- `side_a`
- `side_b`
- `why_conflict`
- `affected_claim_refs`
- `affected_topic_refs`
- `source_refs`
- `current_judgement`
- `next_evidence_needed`
- `status`: open / monitored / resolved

**它回答的问题**：
- 冲突到底在哪里？
- 当前更倾向哪边？
- 还差什么证据？

---

## 3. 关系规则（最重要）

卡片不是独立笔记堆。
必须有关系规则。

### 3.1 强制关系

#### Source → Topic
一个来源至少要落到 1 个主题。

#### Topic → Claim
一个成熟主题至少要有 2 条以上主观点。

#### Claim → Source
任何观点都必须能追到来源；不能有“无来源观点卡”。

#### Claim ↔ Conflict
只要出现明显对冲，就应该挂 Conflict Card，而不是把矛盾埋进正文。

#### Workflow → Decision
凡是稳定工作流，都应能追到为什么这么设计。

#### FAQ → Topic / Claim / Decision
FAQ 不是孤立答案，必须回链到底层知识对象。

### 3.2 禁止关系

- **禁止 Source 直接充当 Topic**
- **禁止 Topic 卡写成原文摘要堆**
- **禁止 Claim 没有 evidence_for / source_refs**
- **禁止 FAQ 只给结论，不挂底层引用**
- **禁止 Delivery 文档反过来充当底层 canonical card**

---

## 4. 命名规范

### 4.1 统一标题格式

建议：

```text
[SOURCE] Karpathy-Agent+Obsidian 个人知识库
[TOPIC] Agent 知识编译系统
[CLAIM] RAG 天生缺少知识复利
[ENTITY] Karpathy
[WORKFLOW] 微信文章→Raw→Dinox→飞书
[DECISION] Dinox 负责知识层，飞书负责交付层
[FAQ] Dinox 能否替代飞书？
[CONFLICT] 无向量索引是否足够支撑中型知识库
```

### 4.2 ID 规则

建议：
- `SRC-20260406-karpathy-agent-obsidian`
- `TOP-agent-knowledge-compilation`
- `CLM-rag-lacks-compounding`
- `ENT-karpathy`
- `WF-wechat-raw-dinox-feishu`
- `DEC-canonical-layer-split`
- `FAQ-dinox-vs-feishu`
- `CON-no-vector-db-needed`

---

## 5. 入库工作流

```mermaid
flowchart TD
    A[新资料入口
微信/网页/PDF] --> B[抽取 Raw MD + JSON]
    B --> C[创建 Source Card]
    C --> D[抽取主题/实体/观点]
    D --> E[更新或新建 Topic / Entity / Claim]
    E --> F{是否形成稳定结论?}
    F -- 否 --> G[留在 Dinox 持续累积]
    F -- 是 --> H[升格为 Decision / FAQ / Workflow]
    H --> I[生成飞书交付文档]
    E --> J[Lint 检查]
    J --> K[补孤儿卡/冲突卡/失效条件]
```

---

## 6. 每类卡片的最小模板

## 6.1 Source Card 模板

```markdown
# [SOURCE] 标题

- card_type: source
- source_id:
- source_type:
- author:
- publisher:
- published_at:
- original_url:
- ingested_at:
- raw_path:
- credibility_level:

## 一句话摘要

## 这篇资料解决什么问题

## 关键主题

## 关键实体

## 可提炼观点

## 局限 / 风险
```

## 6.2 Topic Card 模板

```markdown
# [TOPIC] 主题名

- card_type: topic
- topic_id:
- status:
- last_reviewed_at:

## 核心问题

## 当前主判断

## 主干观点

## 关键实体

## 关键来源

## 还没解决的问题

## 何时需要重审
```

## 6.3 Claim Card 模板

```markdown
# [CLAIM] 观点陈述

- card_type: claim
- claim_id:
- claim_kind:
- confidence:
- status:
- updated_at:

## 命题

## 支持证据

## 反证 / 反例

## 失效条件

## 关联主题

## 关联来源
```

## 6.4 Workflow Card 模板

```markdown
# [WORKFLOW] 工作流名

- card_type: workflow
- workflow_id:

## 目标

## 输入

## 固定步骤

## 决策点

## 输出物

## 失败模式

## 验收标准
```

---

## 7. Lint 规则

这部分决定系统会不会腐烂。

### 7.1 红线级错误
- Claim 没有 source_refs
- Topic 没有关联 claim
- Source 入库后 7 天仍未编译为任何 Topic / Claim
- FAQ 没有关联底层卡
- Decision 没写 alternatives / tradeoffs

### 7.2 黄色警告
- Topic 长期不 review
- 同主题存在 3 张以上高度重叠卡
- Entity 卡没有任何最近 30 天更新
- Workflow 卡没有 failure_modes
- Conflict 卡长期 open 无 follow-up

### 7.3 周期检查建议
- **每日**：检查新 Source 是否都已编译
- **每周**：检查 orphan cards / duplicate topics / stale claims
- **每月**：检查哪些 Topic 可升格为飞书长文综述

---

## 8. 升格规则：什么时候从 Dinox 升到飞书

不是所有卡片都要升格为飞书文档。

### 8.1 应该升格的情况
- 一个 Topic 已有稳定主判断
- 多个 Claim 已形成决策建议
- Workflow 已验证可复用
- 用户需要对外展示 / 协作讨论 / 做正式记录

### 8.2 不应升格的情况
- Source 只是刚入库
- Claim 还在强争议状态
- 冲突还未分清主次
- 只是一次性零碎问答

### 8.3 升格产物类型
- Topic → 深度综述文档
- Decision → 方案拍板文档
- Workflow → SOP 文档
- FAQ 集合 → 常见问题手册

---

## 9. 在你当前系统里的最小实施顺序

### 第一步：只上 4 类卡
先实现：
- Source
- Topic
- Claim
- Workflow

因为这四类已经足够支撑：
- 输入
- 编译
- 知识增长
- SOP 固化

### 第二步：补 2 类卡
再补：
- Decision
- FAQ

因为这两类负责把“阶段性判断”变成复用资产。

### 第三步：最后补冲突层
最后补：
- Conflict
- Entity 精修

因为这一步更适合在知识量起来后再做。

---

## 10. 最终判断

这套 Dinox schema 的本质不是做“笔记分类”。
而是做一个 **可被 Agent 持续维护的知识对象层**。

它和飞书文档不是竞争关系。

- **Dinox 负责：知识编译、卡片链接、增量更新、复利积累**
- **飞书负责：阅读交付、协作讨论、阶段性发布**

如果只保留一句设计原则，那就是：

> **Dinox 里存“可持续维护的知识对象”，飞书里存“阶段性对人交付的成熟成果”。**
