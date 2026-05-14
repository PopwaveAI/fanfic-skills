# 电影类 · 数据检索攻略

## 1. 数据形态
电影源的核心数据=全本台词转录（话术指纹提取的前提条件）

## 2. 获取脚本的渠道（按优先级排列）
- Script Slug (scriptslug.com) — 最全免费脚本库，PDF格式
- IMSDB (imsdb.com) — 经典电影脚本，网页格式
- 豆瓣电影台词页 — 部分电影有用户整理台词
- Fandom Wiki — 部分电影有台词页/剧情摘要
- YouTube字幕 — 电影解说视频的字幕可作为备选
- 用户提供（截图/片段整理）

## 3. 提取流程（从PDF到可用数据）
步骤：
a. curl/Wget获取PDF → b. pdfplumber提取文本 → c. 角色名正则匹配提取台词 → d. 按角色分文件汇总

## 4. 案例分析：Zootopia
- 来源：Script Slug PDF
- 提取结果：110页/112K字符，Nick 143句，Judy 372句
- 关键教训：Script Slug是电影类最高质量源

## 5. 判定门指标
- ✅ 充分：全片台词转录 + 官方设定 ≥ 1份
- ⚠️ 基本可用：关键场景台词转录 + 角色Wiki
- ❌ 不足：仅有记忆无文本（记忆提取的话术比例有系统性偏差）

## 6. 常见问题
- PDF排版混乱怎么办：用pdfplumber逐页提取，手动校正角色名区域
- 找不到脚本怎么办：优先尝试Script Slug/IMSDB，其次YouTube字幕自动提取
- 非英语电影：找字幕站 (subscene.com，opensubtitles.org) 下载字幕文件
