# Fanfic Skills — 同人短篇写作引擎

基于 Popwriting 的工程化写作方法论，为**短篇同人文**（3k-8k 字/篇）定制的 Skill 集。

**核心设计原则：Skill（工作流）与角色数据完全解耦。**
换角色时只需新建 `characters/{新角色名}/` 文件夹，填入对应数据即可复用整套流水线。

---

## 目录结构

```
fanfic-skills/
├── README.md                          ← 本文件
├── skill-mapping.yaml                 ← Skill 映射配置
├── sync_skills.py                     ← 同步脚本
│
├── skill-character-extractor/         ← [通用] 角色声线提取工作流
│   └── SKILL.md
├── skill-fanfic-writer/               ← [通用] 短篇写作工作流
│   └── SKILL.md
├── skill-fanfic-qc/                   ← [通用] 五维质检工作流
│   └── SKILL.md
├── skill-fanfic-review/               ← [通用] OOC审稿+发布工作流
│   └── SKILL.md
│
└── characters/                        ← 角色数据（每个角色独立文件夹）
    └── 齐司礼/                        ← 示例：齐司礼的全部角色数据
        ├── character_card.md          ← 角色声线 DNA（完整版）
        ├── writer_extras.md           ← 写作增强：AO3技法库 + 写作模板
        ├── qc_extras.md              ← 质检专属扣分点
        ├── review_extras.md          ← 审稿增强：OOC红线 + 话术指纹专检
        ├── corpus/                    ← 原文语料库
        │   ├── 01-main-story/         ←   主线剧情
        │   ├── 02-romance-cards/      ←   约会/羁绊卡剧情
        │   ├── 03-character-profile/  ←   角色档案
        │   └── 04-misc/              ←   其他素材
        └── output/                    ← 产出的同人文
```

---

## 核心差异（vs Popwriting 原体系）

| 维度 | Popwriting（网文长篇） | Fanfic Skills（同人短篇） |
|------|----------------------|-------------------------|
| 提纲体系 | 卷→幕→章纲 3 层 | 故事骨架 200 字 |
| 数据库 | novel.db 追踪进度 | 不需要 |
| 核心锚定 | "怎么写爽"（节奏地图/节拍） | "角色怎么说话"（声线 DNA） |
| 审稿标准 | 爽文铁律（喊招/收获/快感频率） | OOC 检测（话术指纹+红线+行为一致性） |
| 产出格式 | npm.md + chapter-XXX.md | 小红书/Lofter 发布包 |

---

## 4 个 Skill 的分工

```
character-extractor → 角色声线 DNA + 行为法则
        ↓
fanfic-writer → [加载角色数据 → AO3参考调研] → 故事骨架 → 子Agent写作
        ↓
fanfic-qc → 五维质检（感官张力/推拉感/冗余/节奏/结尾）
        ↓
fanfic-review → OOC 检测 + 读者视角 + 平台发布包
```

### 1. character-extractor（角色提取）

从原作（乙女游戏/VN/番剧/小说）提取角色声线 DNA。纯通用工作流。

### 2. fanfic-writer（短篇写作）

**Step 0 · 加载角色数据** → 读取 `characters/{角色名}/` 下的角色卡和写作增强包。

**Step 0.5 · AO3参考调研** → 写作前搜索热门同人作品，提取可复用的叙事视角、开场技法、推拉节奏、感官密度等技法要素。

**Step 1-3** → 故事设计（200字骨架）→ 锚定检索（声音锚+行为锚+关系锚）→ 子Agent正文写作（一章一Agent）。

### 3. fanfic-qc（质量检测）

五维检测 + **加载角色专属扣分点**（读取 `characters/{角色名}/qc_extras.md`）：

| 维度 | 标准 |
|------|------|
| 🔥 感官张力 | 每300字至少1处感官描写，每个场景至少2种感官 |
| 🎪 推拉感 | 至少2轮完整"靠近→撤退"循环 |
| ✂️ 冗余检测 | 删掉不影响故事=冗余，连续150字无信息增量=不通过 |
| 🎵 节奏感 | 情绪曲线跨幅≥3，峰值瞬间篇幅需突出 |
| 🎬 结尾力度 | 删掉最后一段故事变不完整=好结尾 |

输出格式化质检报告，标注通过/不通过/可优化，不合格不进入下一环节。

### 4. fanfic-review（审稿）

两阶段：Phase 1 OOC 扫描（加载角色专属审稿标准 + 对照声线 DNA 逐句检查）、Phase 2 读者视角（同人女审美+平台适配）。

---

## 如何换角色

开新角色时只需：

```
1.  mkdir -p characters/{新角色名}/corpus
2.  放入角色数据到 corpus/ 和 character_card.md
3.  [可选] 创建 writer_extras.md / qc_extras.md / review_extras.md
4.  运行流水线 → 指定 {角色名} 即可自动加载对应数据
```

> 💡 四个 SKILL.md 文件从头到尾不需要改一个字。

---

## 同步到本地

```bash
python3 sync_skills.py --skills
```

## 继承自 Popwriting 的方法论

- 一章一子Agent（干净上下文）
- 锚定检索（声音锚 + 行为锚）
- 写前逻辑链（OOC 预检替代 4 问）
- 技能解耦（提取/写作/质检/审稿四层独立）
