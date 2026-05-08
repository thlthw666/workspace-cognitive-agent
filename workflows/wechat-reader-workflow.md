# 微信文章阅读工作流

> 标准化流程：从微信链接到内容分析的完整 pipeline

---

## 概述

当接收到微信文章链接（mp.weixin.qq.com）时，按以下6步代理工作流执行：

```
用户链接 → 尝试API → 浏览器抓取 → 内容提取 → 1234分析 → 结果输出
```

---

## 6步代理工作流

### Step 1: 链接识别代理（Link Identifier）
**输入：** 用户消息中的 URL
**任务：**
- 识别 `mp.weixin.qq.com` 域名
- 提取完整文章链接
- 确认请求意图（阅读/分析/总结）

**决策点：**
- ✅ 是微信链接 → 进入 Step 2
- ❌ 不是微信链接 → 使用标准 web_fetch

---

### Step 2: API尝试代理（API Attempter）
**任务：**
- 使用 `web_fetch` 尝试获取内容
- 设置适当的 headers（User-Agent）

**分支：**
```
if (content extracted && length > 500):
    → 跳到 Step 5
else:
    → 进入 Step 3
```

**常见失败原因：**
- 微信反爬返回"环境异常"
- 内容被 JS 动态加载
- 需要验证

---

### Step 3: 技能入口代理（Skill Entry Resolver）
**任务：** 解析并调用真实可用的技能入口

**优先级：**
```bash
# 1) 推荐：全局技能绝对路径
node ~/.openclaw/skills/wechat-reader/main.js read "<URL>"

# 2) 兼容：workspace 软链路径
node skills/wechat-reader/main.js read "<URL>"

# 3) 兼容：workspace 包装器
node wechat-scraper.js read "<URL>"
```

**说明：**
- 当前默认不再走浏览器链
- 旧方案里 `wechat-scraper.js` / Playwright 仅保留为历史兼容认知，不再是主工作流
- 若 `skills/wechat-reader/main.js` 报 `MODULE_NOT_FOUND`，说明 workspace 软链丢了，先重建软链

**输出：** 成功调用技能本体

---

### Step 4: 内容抓取代理（Content Scraper）
**任务：** 使用 `wechat-reader` 技能抓取正文

**调用模板：**
```bash
node ~/.openclaw/skills/wechat-reader/main.js read "https://mp.weixin.qq.com/s/xxx"
node ~/.openclaw/skills/wechat-reader/main.js json "https://mp.weixin.qq.com/s/xxx"
node ~/.openclaw/skills/wechat-reader/main.js text "https://mp.weixin.qq.com/s/xxx"
```

**输出：** 原始文章内容（MD/JSON/纯文本）

---

### Step 5: 内容分析代理（Content Analyzer）
**任务：** 使用 1234 认知模型进行深度分析

**分析框架：**
1. **一句话结论** - 核心观点提炼
2. **第一性原理** - 不可违背的约束
3. **二元矛盾** - 核心张力识别
4. **天地人** - 时空与主体分析
5. **MECE结构化** - 战略/策略/执行
6. **证据表** - 依据与可信度
7. **反证表** - 推翻条件与边界
8. **行动计划** - 今天/7天/30天

**输出：** 结构化分析报告

---

### Step 6: 结果输出代理（Result Presenter）
**任务：** 格式化输出分析结果

**输出格式：**
- 📌 核心观点（电梯演讲）
- 🧩 结构化分析（1234框架）
- 📊 评分与证据
- 🎯 可执行的行动建议

**记忆存储：**
- 保存到 `memory/YYYY-MM-DD-{article-title}.md`
- 更新 MEMORY.md 关键洞察

---

## 快捷命令

### 用户侧
发送微信文章链接即可自动触发完整流程。

### 代理侧
```bash
# 推荐：直接走全局技能
node ~/.openclaw/skills/wechat-reader/main.js read "https://mp.weixin.qq.com/s/xxx"

# 兼容：旧入口仍可用
node skills/wechat-reader/main.js read "https://mp.weixin.qq.com/s/xxx"
node wechat-scraper.js read "https://mp.weixin.qq.com/s/xxx"
```

---

## 故障排除

| 问题 | 原因 | 解决方案 |
|-----|------|---------|
| `node skills/wechat-reader/main.js ...` 报 `MODULE_NOT_FOUND` | 当前 workspace 缺少 `skills/wechat-reader` 软链 | 重建软链到 `~/.openclaw/skills/wechat-reader` |
| `node wechat-scraper.js ...` 报找不到文件 | workspace 根目录包装器缺失 | 重建 `wechat-scraper.js` 包装器 |
| API返回"环境异常" | 微信反爬 | 改用 `wechat-reader` 技能直取，不要先走 browser |
| 内容为空或明显不完整 | 文章结构变化 / 正文区匹配失效 | 优先修技能本体 `main.js`，不要回退旧浏览器文档 |

---

## 效率优化建议

**优先级遵循：**
1. 先尝试 API（最快，秒级）
2. API 失败再用浏览器（30-60秒）
3. 浏览器配置一次性，后续复用

**缓存策略：**
- 相同链接 24 小时内直接返回已抓取内容
- 避免重复抓取浪费资源

---

## 安全与合规

- ✅ 仅抓取公开文章
- ✅ 尊重 robots.txt 和网站政策
- ⚠️ 不抓取付费/私密内容
- ⚠️ 不用于大规模数据采集

---

*创建时间：2026-02-15*
*版本：v1.0*
