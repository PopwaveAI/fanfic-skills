# Fanfic Skills — 同人短篇写作引擎

基于 Popwriting 的工程化写作方法论，为**短篇同人文**（3k-8k 字/篇）定制的 Skill 集。

**核心设计原则：三层分离架构。** 流程方法论（pipeline/）、Skill 指令（skills/）、角色数据（characters/）完全解耦。换角色、换源类型、迭代方法论互不影响。

---

## 目录结构

```
fanfic-skills/
├── README.md                        ← 本文件
├── skill-mapping.yaml               ← Skill 映射配置
├── sync_skills.py                   ← 同步脚本
│
├── pipeline/                        ← 📋 流程文档层（人类阅读的工作流说明）
│   ├── OVERVIEW.md                  ←   全流程总览
│   └── 01-retrieval/                ←   阶段一：数据检索（按源类型分流）
│       ├── COMPARISON.md            ←     四源类型对比速查表
│       ├── film_guide.md            ←     🎬 电影类攻略
│       ├── game_guide.md            ←     🎮 乙女游戏类攻略
│       ├── anime_guide.md           ←     📺 番剧类攻略
│       └── novel_guide.md           ←     📚 小说类攻略
│
├── skill-character-extractor/       ← 🛠 技能层
│   └── SKILL.md
├── skill-fanfic-writer/
│   └── SKILL.md
├── skill-fanfic-qc/
│   └── SKILL.md
├── skill-fanfic-review/
│   └── SKILL.md
│
└── characters/                      ← 🎭 角色数据层（每个角色独立文件夹）
    ├── _TEMPLATE/                   ←   新角色模板（复制即用）
    │   ├── metadata.yaml
    │   ├── character_card.md
    │   ├── writer_extras.md
    │   ├── qc_extras.md
    │   └── review_extras.md
    │
    ├── Nick_Judy/                   ←   已验证角色：Nick Wilde & Judy Hopps
    │   ├── metadata.yaml            ←   角色元数据（源类型/验证状态/数据来源）
    │   ├── character_card.md        ←   角色声线 DNA（基于全本台词本重建）
    │   ├── writer_extras.md         ←   写作增强包
    │   └── output/                  ←   产出的同人文
    │
    └── 齐司礼/                      ←   已验证角色：齐司礼（光与夜之恋）
        ├── metadata.yaml
        ├── character_card.md
        ├── writer_extras.md
        ├── qc_extras.md
        ├── review_extras.md
        ├── corpus/                  ←   原文语料库（主线18章 + 26张卡面故事）
        └── output/                  ←   产出的同人文
```

---

## 三层架构详解

### 📋 pipeline/ — 流程文档层

> 人类可读的工作流说明，定义"怎么做"。

包含完整的五阶段流程说明、按源类型（电影/游戏/番剧/小说）分流的检索攻略、数据充分性判定门阈值、各阶段方法论。

**当你要换源类型时 → 看 pipeline/01-retrieval/ 下的对应攻略。**

### 🛠 skills/ — Skill 指令层

> AI 可直接导入的 4 个 SKILL.md 文件，定义"执行什么"。

纯通用指令，**不含任何角色专属数据**。换角色时不需要改任何一个 SKILL.md。

| Skill | 职责 | 调用角色数据 |
|-------|------|-------------|
| character-extractor | 从原始素材提取7维声线DNA + 判定门 | corpus/ + character_card.md 输出 |
| fanfic-writer | AO3参考调研→故事骨架→锚定写作 | character_card.md + writer_extras.md |
| fanfic-qc | 五维质检（感官/推拉/冗余/节奏/结尾） | qc_extras.md（可选）|
| fanfic-review | OOC扫描 + 读者视角 + 发布包 | review_extras.md（可选）|

### 🎭 characters/ — 角色数据层

> 每个角色一个独立文件夹，存着该角色的一切。

开新角色时：
```
cp -r characters/_TEMPLATE characters/新角色名
# 然后编辑 metadata.yaml → 按 pipeline/ 源类型攻略收集数据 → 运行流水线
```

---

## 四阶段 Pipeline

```
01-retrieval(数据检索)
    │ 按源类型分流 → 判定门（✅充分 / ⚠️可用 / ❌不足）
    ▼
02-extraction(角色提取)
    │ 7维声线DNA → character_card.md
    ▼
03-writing(写作)
    │ 加载角色数据 → AO3参考 → 故事骨架 → 正文
    ▼
04-qc(质检)
    │ 五维检测：感官张力/推拉感/冗余/节奏/结尾
    ▼
05-review(审稿发布)
    │ OOC扫描 → 读者视角 → 小红书/Lofter发布包
```

---

## 源类型分流

不同的作品类型，数据形态完全不同，获取手段也完全不同：

| 源类型 | 典型角色 | 核心数据 | 获取渠道 | 已验证 |
|--------|---------|---------|---------|-------|
| 🎬 **电影** | Nick+Judy（Zootopia） | 全片台词本(PDF) | Script Slug / IMSDB | ✅ |
| 🎮 **乙女游戏** | 齐司礼（光与夜之恋） | 主线剧情+卡面故事 | 知乎专栏/萌娘百科/B站 | ✅ |
| 📺 **番剧** | （待验证） | 单集台词本+Wiki | Fandom / Kitsunekko字幕 | ❌ |
| 📚 **小说** | （待验证） | 原文章节+设定集 | 原著电子档/作者访谈 | ❌ |

详见 `pipeline/01-retrieval/COMPARISON.md`。

---

## 核心差异（vs Popwriting 原体系）

| 维度 | Popwriting（网文长篇） | Fanfic Skills（同人短篇） |
|------|----------------------|-------------------------|
| 提纲体系 | 卷→幕→章纲 3 层 | 故事骨架 200 字 |
| 数据库 | novel.db 追踪进度 | metadata.yaml |
| 核心锚定 | "怎么写爽"（节奏地图/节拍） | "角色怎么说话"（声线 DNA） |
| 审稿标准 | 爽文铁律 | OOC 检测（话术指纹+红线+行为一致性） |
| 角色管理 | 内嵌在 SKILL.md 中 | 独立 characters/ 文件夹，完全解耦 |
| 源类型适配 | 单一（小说/大纲） | 四源类型分流（电影/游戏/番剧/小说） |

---

## 如何开新角色

```bash
# 1. 从模板创建
cp -r characters/_TEMPLATE characters/新角色名

# 2. 编辑 metadata.yaml（填角色名/源类型/作品名）

# 3. 按源类型找对应攻略
#    - 电影类 → pipeline/01-retrieval/film_guide.md
#    - 游戏类 → pipeline/01-retrieval/game_guide.md
#    - 番剧类 → pipeline/01-retrieval/anime_guide.md
#    - 小说类 → pipeline/01-retrieval/novel_guide.md

# 4. 收集数据 → 过判定门
# 5. 运行 character-extractor → 生成 character_card.md
# 6. 运行 writer → 产出同人文
# 7. 运行 QC + Review → 发布
```

---

## 验证状态

| 验证项 | 状态 | 备注 |
|--------|------|------|
| 🎬 电影源 pipeline（Nick_Judy） | ✅ 通过 | 全本台词本 → 7维DNA → 写作 → QC → OOC |
| 🎮 乙女游戏 pipeline（齐司礼） | ✅ 通过 | 知乎+B站语料 → 角色卡 → 三轮迭代 |
| 📺 番剧源 pipeline | ❌ 待验证 | 阈值待迭代 |
| 📚 小说源 pipeline | ❌ 待验证 | 阈值待迭代 |
| 角色模板 _TEMPLATE | ✅ 完成 | metadata.yaml + 5个模板文件 |
| 数据充分性判定门 v1.2 | ✅ 完成 | 移除了"无脚本捷径" |
| 快速开始流程 | ✅ 完成 | cp _TEMPLATE → 填数据 → 运行 |

---

## 同步到本地

```bash
python3 sync_skills.py --skills
```
