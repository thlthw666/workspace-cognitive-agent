# Task Queue

> Queue-first execution for long tasks. If `Ready` or `In Progress` is non-empty, heartbeat should prefer continuing work over returning `HEARTBEAT_OK`.

## Ready

<!-- Add new long-running tasks here. Keep each item concrete and completion-testable. -->

## In Progress

<!-- Active long tasks live here. -->


- [ ] @cognitive-agent: 中国电力市场改革与六盘水深度报告（long-task-skill 接管推进）
  - Goal: 基于中国电力市场改革与2026年市场化交易推进背景，完成一篇不少于5万字的深度报告，系统分析六盘水这类火电输出大市在煤矿、火电厂、电网、消纳四环节的影响，并提出可执行的突围方向。
  - Done: 主报告与来源清单完成并持续同步到飞书；正文达到5万字级别；关键结论均有政策文号、统计数据或地方材料支撑。
  - Blocked: 贵州2026年电力市场化交易实施方案全文、六盘水火电机组清单、煤炭分流明细仍需继续攻坚；若原文拿不到则做条款重建并标注证据等级。
  - Reply: 已通过长任务技能接管并继续推进；后续直接在既有飞书文档持续追加，不重复新建。
  - Runtime: subagent
  - Owner: @cognitive-agent
  - Owner-Agent: cognitive-agent
  - Owner-Session-Key: agent:cognitive-agent:main
  - Delivery-Template: feishu_long_report_v1
  - Handoff: 已有活跃子代理 power-market-liupanshui-stage2 正在执行第二阶段深挖；本任务由其继续推进，不重复新开同主题并行任务。
  - Checkpoint: 下一检查点：补全贵州2026交易方案关键条款、六盘水火电机组表、煤炭分流结构，并推动正式稿扩写。
  - Return-to-main: 完成阶段性里程碑后，回主会话汇报新增硬证据、证据缺口与正文推进状态。


- [ ] @cognitive-agent: 查理·芒格多元思维模型 5 万字深度报告（long-task-skill 接管推进）
  - Goal: 基于查理·芒格的关键讲话、书籍、访谈、股东会发言与高可信材料，完成一篇不少于 5 万字的深度报告，系统回答其多元思维模型的本质、形成路径、投资中的践行方式、本人如何阐述、普通人如何学习，以及如何与中国人特点和东方哲学结合以指导人生。
  - Done: 主报告与来源清单完成并持续同步到飞书；正文达到 5 万字级别；关键论断尽量对应原始讲话/书籍/访谈或高可信交叉验证来源。
  - Blocked: 若部分原始讲话全文或完整转录难以获得，则用多源交叉验证补齐，并明确标注证据等级与边界。
  - Reply: 已通过长任务技能接管并开始推进；主报告与来源清单已创建固定飞书链接，后续在同一文档持续追加，不重复新建。主报告：https://www.feishu.cn/docx/VkRad9j70oXvbQxk1brczEEpnee 来源清单：https://www.feishu.cn/docx/LKt6dFVjgoYWGxxpTbDc5YmVnbg
  - Runtime: subagent
  - Owner: @cognitive-agent
  - Owner-Agent: cognitive-agent
  - Owner-Session-Key: agent:cognitive-agent:main
  - Delivery-Template: feishu_long_report_v1
  - Handoff: 优先调用 deep-research 技能；第一阶段先建立讲话/书籍/访谈原始语料索引，再分四层推进：本质、形成、投资实践、东方哲学嵌入。写作采用先可读版后完整版 append 的飞书长文 SOP。
  - Checkpoint: 下一检查点：形成研究问题树、首轮原始资料池、目录骨架，并向主文档写入可读版摘要。
  - Return-to-main: 完成阶段性里程碑后，回主会话汇报新增证据、证据缺口、目录推进状态与飞书同步状态。

## Blocked

<!-- Only place tasks here when they truly require user decision / permission / external recovery. -->

## Done

- [x] baseline marker
