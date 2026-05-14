# 🦊 齐司礼 · 语料库 (Corpus Library)

> **用途**: 为 fanfic-writer skill 提供角色语料，支持锚定检索
> **构建日期**: 2026-05-14
> **总数据量**: ~115K+ 字符（持续扩充中）

---

## 📂 目录结构

```
corpus/
├── README.md                                ← 本文件（语料库索引）
├── qisili_master_corpus.md                  ★ 全量合并语料库（推荐，一键投喂给AI）
│
├── 01-main-story/                           # 主线剧情
│   ├── README.md                            ← 主线剧情索引
│   ├── chapters-01-08.md                    ← 第1-8章（B站 whisper 转录）
│   ├── chapters-09-18.md                    ← 第9-18章（知乎原文，官方高精度）
│   └── chapters/                            ← 知乎逐章（9-18，独立文件）
│
├── 02-romance-cards/                        # 约会/卡牌/活动剧情
│   ├── README.md                            ← 约会剧情索引
│   ├── card_stories.md                      ← 全部卡牌剧情合并（whisper转录）
│   ├── transcript_files_index.md            ← 转录文件清单
│   └── progress.json                        ← 转录进度记录
│
├── 03-character-profile/                    # 角色资料
│   ├── README.md                            ← 角色资料索引
│   ├── character_card.md                    ★ 角色声线DNA v2（完整版）
│   ├── character_card_v1_archive.md         ← 角色卡 v1（历史归档）
│   └── character_bio_sources.md             ← 数据来源说明 / 质量等级
│
└── 04-misc/                                 # 其他
    ├── README.md                            ← 其他资源索引
    └── bilibili_video_catalog.md             ← B站视频目录（BV号速查）
```

---

## 📊 数据源总览

| 数据源 | 内容 | 字数 | 精度 | 目录位置 |
|--------|------|:----:|:----:|---------|
| 萌娘百科 | 角色档案·提问箱·信件·轨迹 | ~5K | ⭐ 官方 | 03-character-profile/character_card.md |
| 知乎专栏 | 主线剧情 ch9-18 | ~56K | ✅ 原文 | 01-main-story/chapters-09-18.md |
| B站转录(small) | 主线剧情 ch1-8 纯齐片段 | ~7.5K | ✅ 较高 | 01-main-story/chapters-01-08.md |
| B站转录(tiny) | 主线剧情 ch1-8 全片段 | ~19K | ⚠️ 低 | 01-main-story/chapters-01-08.md |
| B站转录(tiny) | 卡牌/约会/活动剧情 | ~53K | ⚠️ 低 | 02-romance-cards/card_stories.md |
| **合计** | | **~120K+** | | |

---

## 🎯 使用方式

### 方式一：一键投喂给 AI
直接使用 `corpus/qisili_master_corpus.md`（全量合并版），适合作为：
- fanfic-writer 的参考语料
- 锚定检索的全文数据库
- 角色声线 DNA 分析素材

### 方式二：按需检索
根据需求选择对应目录：
- **写主线向同人** → `01-main-story/`
- **写约会/卡面向同人** → `02-romance-cards/`
- **需要角色设定参考** → `03-character-profile/character_card.md`

### 方式三：追查原始来源
查看 `03-character-profile/character_bio_sources.md` 了解数据来源和质量等级

---

## ⚠️ 数据质量说明

- **⭐ 官方原文**: 知乎专栏原文（第9-18章）、萌娘百科档案 → 可直接引用
- **⚠️ AI转录**: whisper tiny 模型转录的视频语音 → **专有名词常有识别错误**（如"齐司礼"→"气血凝"、"设计师"→"设计诗"）
  - 部分关键片段用 whisper small 模型重转录，质量明显提升
  - **使用建议**: 参考剧情内容/对话风格，不建议逐字引用

## 📝 更新日志

- 2026-05-13: 初版构建，含知乎ch9-18 + B站主线ch1-8 + 卡牌剧情
- 2026-05-14: 结构化语料库 corpus/ 上线
