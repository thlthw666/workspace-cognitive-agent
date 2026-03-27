#!/usr/bin/env python3
\"\"\"Append remaining stage3 chunks to Feishu doc via openclaw tool wrapper.\"\"\"
import subprocess, json, sys, time, pathlib

DOC_ID = \"VC4FdmsoEoD7rWx8ENQcuNhVnRe\"
SRC_DOC_ID = \"DB0NdE3mvoBDGKxmDzBcutT9nkb\"

chunk3 = pathlib.Path('/tmp/report_stage3_chunk3.md').read_text()
chunk4 = pathlib.Path('/tmp/report_stage3_chunk4.md').read_text()
src_append = pathlib.Path('/tmp/sources_stage3_append.md').read_text()

CONCLUSION = '''## 八、Stage 3 收束结论：六盘水最值得下注的，不是再扩多少煤电，而是重做收益结构

到这一阶段，报告的核心判断已经可以收束成一句更适合决策的结论：

**六盘水在 2026—2030 年的真正突围，不取决于煤和电的产量还能不能继续做大，而取决于能否把优质焦煤从低值发电中解放出来，把低热值煤、煤泥、煤矸石做成第二燃料体系，把老煤电改造成容量和调节资产，把野马寨等机组做成热、电、汽综合能源基础设施，并在贵州—南方区域规则中把送端收益真正留回六盘水。**

五个最关键的动作：
1. **焦煤不降级**：高价值煤优先入焦、入化；
2. **低值煤进电厂**：盘南低热值煤、盘北长能、大湾等项目要真正接住替代任务；
3. **老机组改卖容量和调节**：发耳、盘南、盘县不再只拼发电量；
4. **野马寨做热、电、汽平台**：把综合能源价值做实；
5. **把跨省收益写进合同和规则**：争取送端城市容量、电量、偏差和备用收益回流。
只要这五件事能落地三件以上，六盘水就不再只是