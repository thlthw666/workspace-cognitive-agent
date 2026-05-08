# AI时代的焦虑：技术革命、OpenClaw与个体适应的底层报告——来源清单与边界说明

## 一、使用原则

本报告优先采用以下三类来源：

- 本地 OpenClaw 官方文档与官方仓库信息
- 国际机构与研究论文的官方页面、摘要页或公开研究摘要
- 本次任务预先生成的本地研究素材

凡无法直接核验全文、或仅来自搜索摘要/媒体转述的内容，正文均尽量使用谨慎措辞，例如：

- 相关报告显示
- 据某研究摘要
- 据搜索结果整理
- 公开材料普遍指出

## 二、OpenClaw 官方与本地文档来源

### 本地官方文档

- `/usr/lib/node_modules/openclaw/docs/index.md`
- `/usr/lib/node_modules/openclaw/docs/concepts/architecture.md`
- `/usr/lib/node_modules/openclaw/docs/concepts/multi-agent.md`
- `/usr/lib/node_modules/openclaw/docs/concepts/features.md`
- `/usr/lib/node_modules/openclaw/docs/tools/index.md`

### 官方站点与仓库

- OpenClaw Docs: `https://docs.openclaw.ai`
- OpenClaw GitHub: `https://github.com/openclaw/openclaw`

### 本报告主要引用的 OpenClaw 事实点

- OpenClaw 是 self-hosted gateway
- 一个 Gateway 连接多消息通道
- Gateway 是 sessions、routing、channel connections 的单一事实源
- 支持 multi-agent routing，agent 之间可拥有独立 workspace、agentDir、sessions
- tools 为一等能力面，含 browser、canvas、nodes、message、exec、process 等
- agent-native，强调 tools、sessions、memory、multi-agent routing
- 强调自托管、开源、可控边界和安全治理

## 三、宏观与研究来源

### 1）就业、结构重组、技能变化

- World Economic Forum
  - `https://www.weforum.org/publications/the-future-of-jobs-report-2025`
  - `https://www.weforum.org/stories/2025/01/future-of-jobs-report-2025-jobs-of-the-future-and-the-skills-you-need-to-get-them`
  - `https://www.weforum.org/stories/2025/01/future-of-jobs-report-2025-the-fastest-growing-and-declining-jobs`
  - `https://www.weforum.org/stories/2020/09/short-history-jobs-automation`

- IMF
  - `https://www.imf.org/en/blogs/articles/2026/01/14/new-skills-and-ai-are-reshaping-the-future-of-work`
  - `https://www.imf.org/-/media/files/publications/sdn/2024/english/sdnea2024002.pdf`
  - `https://www.imf.org/-/media/files/publications/wp/2024/english/wpiea2024199-print-pdf.pdf`

- Anthropic
  - `https://www.anthropic.com/research/labor-market-impacts`
  - `https://www.anthropic.com/economic-index`
  - `https://www.anthropic.com/research/economic-index-primitives`

- OECD
  - `https://www.oecd.org/en/publications/2025/07/oecd-employment-outlook-2025_5345f034.html`

### 2）历史技术焦虑与工业革命比较

- American Economic Association / Journal of Economic Perspectives
  - `https://www.aeaweb.org/articles?id=10.1257/jep.29.3.31`

- MIT Sloan Management Review
  - `https://sloanreview.mit.edu/article/learning-from-automation-anxiety-of-the-past`

- Bipartisan Policy Center
  - `https://bipartisanpolicy.org/article/what-past-waves-of-automation-can-teach-us-about-ai`

- WEF 自动化简史
  - `https://www.weforum.org/stories/2020/09/short-history-jobs-automation`

### 3）心理、社会加速、技术压力

- APA / American Psychological Association
  - `https://www.apa.org/monitor/2026/01-02/trends-work-uncertainty`

- Nature 相关研究摘要
  - `How will automation reshape worker well-being? Evidence from a highly automated economy`

- Hartmut Rosa 相关研究与理论摘要
  - 社会加速（social acceleration）
  - 异化（alienation）
  - 共鸣（resonance）

## 四、本次任务预置本地研究素材

- `reports/ai-anxiety-research-notes.md`
- `reports/ai-anxiety-dr.search.json`
- `reports/ai-anxiety-crawler.search.clean.json`
- `reports/grok-historical-anxiety.json`
- `reports/grok-psychology-anxiety.json`
- `reports/grok-openclaw.json`
- `reports/grok-labor-data.json`
- `SESSION-STATE.md`

## 五、正文中使用的关键事实边界

### 关于就业数字

- WEF 2025 报告中的“到 2030 年就业结构重组约 22%”“新增约 1.7 亿岗位、替代约 9200 万岗位、净增约 7800 万岗位”等表述，属于公开报告摘要层面的高频引用数字。
- 正文将其用作结构趋势判断，不将其表述为必然兑现的逐点结果。

### 关于 AI 暴露度

- IMF、Anthropic 等材料中的“全球相当比例岗位暴露于 AI 影响”“高暴露职业增长可能更慢”“年轻人招聘在暴露职业中或有放缓迹象”等，属于趋势判断与阶段性观察。
- 正文强调暴露不等于立即失业，更接近“岗位内容、收入结构、成长路径正在被改写”。

### 关于心理健康与技术压力

- APA、Nature、Hartmut Rosa 相关部分，主要用于解释不确定性、控制感下降、社会加速与技术压力的机制。
- 这部分更适合作为机制分析依据，而非某个单一数字结论。

### 关于 OpenClaw

- OpenClaw 部分优先以本地官方 docs 与官方仓库信息为依据。
- 对其定位的表述，尽量避免空泛营销语言，重点放在：
  - self-hosted
  - gateway/control plane
  - multi-channel
  - sessions/memory/tools/multi-agent routing
  - 自托管与边界控制的现实意义

## 六、整体来源边界说明

- 本报告不是学术论文，不做逐条脚注式文献考据；其目标是形成一份“结构分析 + 行动建议”的深度长文。
- 对可以直接核验的本地官方文档、官方页面与研究摘要，优先采用。
- 对暂时无法直接全文核验、但在公开搜索和任务素材中反复出现的观点，使用谨慎措辞，不硬写为铁定事实。
- 对未来 1-5 年的岗位、收入、组织重构影响，正文强调“趋势与结构”，而非断言式预测。
- 由于 AI 与 agent 基础设施仍高速迭代，部分判断需要在后续报告中持续更新。

## 七、建议后续可补强的来源方向

如果后续还要继续扩展版本，可以继续补强以下方向：

- WEF 报告 PDF 全文精读版
- IMF 原始工作论文全文
- Nature 论文全文
- AEA 与 MIT Sloan 原文摘录
- OpenClaw 官方 blog / security docs / protocol docs
- 更多面向中国劳动市场的本地数据材料

以上即为本报告的来源清单与使用边界。