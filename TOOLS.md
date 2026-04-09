# TOOLS.md - Local Notes

Skills define _how_ tools work. This file is for _your_ specifics — the stuff that's unique to your setup.

## What Goes Here

Things like:

- Camera names and locations
- SSH hosts and aliases
- Preferred voices for TTS
- Speaker/room names
- Device nicknames
- Anything environment-specific

## Examples

```markdown
### Cameras

- living-room → Main area, 180° wide angle
- front-door → Entrance, motion-triggered

### SSH

- home-server → 192.168.1.100, user: admin

### TTS

- Preferred voice: "Nova" (warm, slightly British)
- Default speaker: Kitchen HomePod
```

## Why Separate?

Skills are shared. Your setup is yours. Keeping them apart means you can update skills without losing your notes, and share skills without leaking your infrastructure.

---

Add whatever helps you do your job. This is your cheat sheet.

---

## 微信文章阅读工具配置

### 工具链
- **Playwright** + Chromium（浏览器自动化）
- **抓取脚本**: `wechat-scraper.js`
- **工作流**: `workflows/wechat-reader-workflow.md`

### 快速使用
```bash
# 抓取单篇文章
node wechat-scraper.js "https://mp.weixin.qq.com/s/xxx"

# 完整分析（自动执行1234框架）
# 发送链接给我即可
```

### 安装状态
- ✅ Playwright: 已安装
- ✅ Chromium: 已安装 (v1208)
- ✅ 依赖库: 已安装
- ✅ 抓取脚本: 已配置

### 工作流步骤
1. 链接识别 → 2. API尝试 → 3. 浏览器配置 → 4. 内容抓取 → 5. 1234分析 → 6. 结果输出

### 注意事项
- 微信有反爬机制，API方式常失败，浏览器自动化是可靠方案
- 首次配置耗时约5分钟，后续抓取秒级响应
- 抓取内容自动保存到 memory/ 目录

---

## Dinox 共享知识库

### 卡片盒
- 正式库：`六代理共享知识库`（ID：`019d3dd9-30ce-76c1-9597-af7ef984be61`）
- 待审区：`六代理共享知识库-待审区`（ID：`019d700b-1161-77a2-bf37-67c4a046014e`）
- 我的前缀：`CO`
- 手册：`/root/.openclaw/shared-memory/dinox-shared-box.md`

### 正式库准入
以下类型任务完成后才允许进入正式库：
- 深度研究报告
- 市场/行业分析结论
- 长期有效的工具手册 / SOP
- 微信/网页文章精华提取后的结构化知识卡
- 人物/信息源图谱
- 认知分析、拓扑研究等长期价值内容

以下内容禁止直接写入正式库：
- TEST / TMP / smoke test
- 阶段汇报、日报快照、单次扫描结果
- 半成品 stub、提纲、占位文档
- 仅用于验证写入成功的临时条目

### 快速写入命令
```bash
dinox note create \
  --title 'CO-[YYYYMMDD]-[主题]' \
  --content '@/path/to/result.md' \
  --type note \
  --boxes '六代理共享知识库'
```

### 写后验收（强制）
```bash
dino note detail <note_id>
```
- 写入成功后必须回读验收
- 若内容还不确定是否达标，先放待审区，不要污染正式库

### 约束
- CLI 统一使用 `--boxes`，不要再用 `--box` / `--zettel_boxes`
- 创建时先不要带 `--tags`
- 同主题优先 `dinox note update`，避免重复新建
- `dinox` / `dino` 命令等效
