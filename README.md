# 《新概念丹麦语 1–5》（Ny Koncept Dansk, NCD）

[![Build and Release PDFs](https://github.com/JaehaerysRL/new-concept-danish/actions/workflows/build-and-release.yml/badge.svg)](https://github.com/JaehaerysRL/new-concept-danish/actions/workflows/build-and-release.yml)
[![Latest Release PDF](https://img.shields.io/github/v/release/JaehaerysRL/new-concept-danish?label=Release%20PDF&color=C8102E)](https://github.com/JaehaerysRL/new-concept-danish/releases/latest)
![DU3 Alignment](https://img.shields.io/badge/DU3-Modul%201--5%20%7C%20CEFR%20A1--C1-1B365D)
[![License: GPL v3](https://img.shields.io/badge/License-GPLv3-006D77.svg)](./LICENSE)

效仿《新概念英语》（*New Concept English*）**「螺旋式递进语法大纲 + 高复现率短文 + 固定句型操练」**的自学体系，面向中文母语者，并深度对标丹麦官方语言教育 **DU3（Danskuddannelse 3）Modul 1–5 / PD3 → Studieprøven** 考核标准。

---

## 📥 免配环境 · PDF 电子书直接下载（GitHub Releases）

> [!TIP]
> **没有安装 LaTeX？无需配置任何编译环境！**
> 每次代码更新都会通过 GitHub Actions 自动编译并上传最新带书签的成品 PDF 到 **[GitHub Releases（点击进入发布页）](https://github.com/JaehaerysRL/new-concept-danish/releases/latest)**，下方表格也可一键直链下载：

| 电子书分册 | 对应水平 | 核心内容概要 | 页数 | 📦 Release 一键下载 | 📄 仓库 `dist/` |
| :--- | :--- | :--- | :---: | :--- | :--- |
| **总目录与螺旋式语法大纲**<br>*00 NCD Syllabus* | 全 5 册 104 课<br>(A1 → C1) | 五册螺旋语法总矩阵、104 课分课语法靶点、30 天 DU3 Modul 2 速通路线 | 13 页 | [下载 `00_NCD_Syllabus.pdf`](https://github.com/JaehaerysRL/new-concept-danish/releases/latest/download/00_NCD_Syllabus.pdf) | [`dist/` 版](./dist/00_%E6%96%B0%E6%A6%82%E5%BF%B5%E4%B8%B9%E9%BA%A6%E8%AF%AD_%E6%80%BB%E7%9B%AE%E5%BD%95%E4%B8%8E%E8%AF%AD%E6%B3%95%E5%A4%A7%E7%BA%B2.pdf) |
| **NCD 1 · 起步篇**<br>*Første Skridt* | DU3 Modul 1<br>(A1 → A2-) | 全 6 单元 24 课：软 `d`/吞音/重音 IPA、情景对话、V2 倒装、基础时态与独白模板 | 156 页 | [下载 `NCD1_Foerste_Skridt.pdf`](https://github.com/JaehaerysRL/new-concept-danish/releases/latest/download/NCD1_Foerste_Skridt.pdf) | [`dist/` 版](./dist/NCD1_Foerste_Skridt.pdf) |
| **NCD 2 · 进阶篇**<br>*Fra Sætning til Tekst* | DU3 Modul 2<br>(A2) | 全 4 单元 24 课：从句语序、完成时 vs 过去时、核心连词、70+ 词邮件写作与阅读题型训练 | 181 页 | [下载 `NCD2_Fra_Saetning_til_Tekst.pdf`](https://github.com/JaehaerysRL/new-concept-danish/releases/latest/download/NCD2_Fra_Saetning_til_Tekst.pdf) | [`dist/` 版](./dist/NCD2_Fra_Saetning_til_Tekst.pdf) |
| **DU3 Modul 2 专项训练与全真模考**<br>*Færdighedstræning & 4 Modultests* | SIRI / Modultest<br>2024–2025 (A2) | **Del I 分题型做法精讲与专项**（每题型先给做法技巧全攻略，再练阅读 `Opgave 1–4` 各 8 套 + 写作 `Skrivning` 8 套）+ **Del II `Modultest 1–4`** 完整试卷、评分卡、逐题精析与 A2/A2+ 双档范文 | 162 页 | [下载 `NCD2_DU3_Modul2_Modultest_1_4.pdf`](https://github.com/JaehaerysRL/new-concept-danish/releases/latest/download/NCD2_DU3_Modul2_Modultest_1_4.pdf) | [`dist/` 版](./dist/NCD2_DU3_Modul2_Modultest_1_4.pdf) |
| **NCD 3 · 社会篇**<br>*Hverdag og Samfund* | DU3 Modul 3<br>(B1) | 全 4 单元 20 课：`-s`/`blive` 被动、介词 + 形式宾语 `det` + 从句、无 `hvis` 条件倒装、投诉/推荐信与长语篇 | 152 页 | [下载 `NCD3_Hverdag_og_Samfund.pdf`](https://github.com/JaehaerysRL/new-concept-danish/releases/latest/download/NCD3_Hverdag_og_Samfund.pdf) | [`dist/` 版](./dist/NCD3_Hverdag_og_Samfund.pdf) |
| **NCD 3 · 伴学专项练习册**<br>*Øvebog til Modul 3* | DU3 Modul 3<br>(B1) | **全三编完稿**：Part I 语法技能树（G01–G12，覆盖《Så kan du lære det》22 个语法点与 NCD 3 六大支柱）+ Part II 分主题独立伴学（T01–T10，顺序解耦适配循环班）+ Part III 分题型专项（阅读/写作/口语共 44 题组）与收官过渡指南（M1–M8）；每课含规则/表达详解，每个题型先给解题示范 | 202 页 | [下载 `NCD3_Modul3_Ovebog.pdf`](https://github.com/JaehaerysRL/new-concept-danish/releases/latest/download/NCD3_Modul3_Ovebog.pdf) | [`dist/` 版](./dist/NCD3_Modul3_Ovebog.pdf) |
| **DU3 Modul 3 全真模考四套卷**<br>*4 Komplette Modultests til Modul 3* | SIRI / Modultest<br>2025–2026 (B1) | `Modultest 1–4` 完整试卷（50 min/24 分制阅读五题型 + 投诉/推荐与 90+ 词邮件 + Mindmap/四图互动）+ 双档 B1/B1+ 范文 | 94 页 | [下载 `NCD3_DU3_Modul3_Modultest_1_4.pdf`](https://github.com/JaehaerysRL/new-concept-danish/releases/latest/download/NCD3_DU3_Modul3_Modultest_1_4.pdf) | [`dist/` 版](./dist/NCD3_DU3_Modul3_Modultest_1_4.pdf) |
| **NCD 4 · 思辨篇**<br>*Holdning og Debat* | DU3 Modul 4<br>(B1+ → B2-) | 全 4 单元 20 课：情态小品词、口语转书面、让步反驳、因果条件长句与 `Debatindlæg` 观点辩论写作 | 172 页 | [下载 `NCD4_Holdning_og_Debat.pdf`](https://github.com/JaehaerysRL/new-concept-danish/releases/latest/download/NCD4_Holdning_og_Debat.pdf) | [`dist/` 版](./dist/NCD4_Holdning_og_Debat.pdf) |
| **DU3 Modul 4 全真模考四套卷**<br>*4 Komplette Modultests til Modul 4* | SIRI / Modultest<br>2026 (B1+ → B2-) | `Modultest 1–4` 完整试卷（50 min/29 分制阅读四部分 8+5+10+6 + 125+ 词回信 & 100+ 词 `Blogindlæg` + `Emneopgave` & `Individuel → Paropgave`）+ B1+/B2- 双档范文 | 109 页 | [下载 `NCD4_DU3_Modul4_Modultest_1_4.pdf`](https://github.com/JaehaerysRL/new-concept-danish/releases/latest/download/NCD4_DU3_Modul4_Modultest_1_4.pdf) | [`dist/` 版](./dist/NCD4_DU3_Modul4_Modultest_1_4.pdf) |
| **NCD 5 · 精研篇**<br>*Tanke og Perspektiv* | PD3 (Modul 5) →<br>Studieprøven (B2 → C1) | 全 4 单元 16 课：统计图表三步分析法、低调反讽（*Underdrivelse/Litote*）、引述立场光谱、文化不可译词、多源综述（*Syntese*）与双语散文 | 153 页 | [下载 `NCD5_Tanke_og_Perspektiv.pdf`](https://github.com/JaehaerysRL/new-concept-danish/releases/latest/download/NCD5_Tanke_og_Perspektiv.pdf) | [`dist/` 版](./dist/NCD5_Tanke_og_Perspektiv.pdf) |

---

## 🎯 教材体系与编写进度

本系列坚持**每册可独立编译、自动生成 PDF 书签与可断页表格/框体**（避免大段留白，适合 iPad / 平板 / 电脑跨平台阅读与打印）。

### 1. 五册规划总览

| 分册 | 书名 | 对标《新概念英语》 | DU3 / CEFR | 篇幅与课数 | 状态 |
| :--- | :--- | :--- | :--- | :--- | :---: |
| **总大纲** | 《总目录与螺旋式语法大纲》 | 体系总图 | 全阶段 | 104 课总规划 | ✅ 已完成 |
| **NCD 1** | *Første Skridt*（起步篇） | NCE 1 | Modul 1 (`A1 → A2-`) | 6 单元 · 24 课 | ✅ 已完成 |
| **NCD 2** | *Fra Sætning til Tekst*（进阶篇） | NCE 2 前半 | Modul 2 (`A2`) | 4 单元 · 24 课 | ✅ 已完成 |
| **M2 模考卷** | *DU3 Modul 2 专项训练与全真模考* | 专项突破 + 剑桥雅思套卷 | Modultest.dk (2024/2025) | 40 套专项 + 4 套全真卷 | ✅ 已完成 |
| **NCD 3** | *Hverdag og Samfund*（社会篇） | NCE 2 后半 → NCE 3 前半 | Modul 3 (`B1`) | 4 单元 · 20 课 | ✅ 已完成 |
| **M3 练习册** | *Øvebog til Modul 3*（伴学专项练习册） | 语法专项 + 分主题伴学 + 分题型专项 | DU3 Modul 3 (`B1`) | 22 单元 + 44 题组专项 + M8 过渡指南 | ✅ 已完成 |
| **M3 模考卷** | *DU3 Modul 3 全真模考四套卷* | 剑桥雅思真题集体例 | Modultest.dk (2025/2026) | 4 套零重复真题卷 | ✅ 已完成 |
| **NCD 4** | *Holdning og Debat*（思辨篇） | NCE 3 | Modul 4 (`B1+ → B2-`) | 4 单元 · 20 课 | ✅ 已完成 |
| **M4 模考卷** | *DU3 Modul 4 全真模考四套卷* | 剑桥雅思真题集体例 | Modultest.dk (2026) | 4 套零重复真题卷 | ✅ 已完成 |
| **NCD 5** | *Tanke og Perspektiv*（精研篇） | NCE 4 | PD3 (Modul 5) → Modul 6 (`B2 → C1`) | 4 单元 · 16 课 | ✅ 已完成 |

### 2. 编写特色

- **精准 IPA 丹麦语标音**：采用 `Charis SIL` 字体完整渲染声门喉塞音 `[ˀ]` 与软 `d` `[ð]`，辅以连读与吞音感知提示。
- **完整屈折生词表**：名词标注完整四态（不定/定指/复数/定指复数），动词标注完成时助动词 `[har]` / `[er]` 与不规则变化。
- **中文语法对比拆解**：直击英语思维惯性易错点（V2 倒装、从句 `ikke/altid` 前置、`sin/sit/sine` 反身物主代词、完成时 vs 过去时切换）。
- **全真 DU3 Modul 2 专项训练与模考卷**：每个题型先提供**「做法技巧与避坑全攻略」**（官方考核本质、四步解题法、同义/语法/双语域模板对照表与避坑口诀），再配 **40 套独立分区的分题型专项训练**（阅读 `Opgave 1–4` 各 8 套共 32 套 + 写作 `Skrivning` 8 套含 6 套好友回信与 2 套半正式进阶，每章附速查评分卡、解析与 A2/A2+ 双档范文），最后衔接 `Modultest 1–4` 四套完整真题卷。
- **全真 DU3 Modul 3 模考卷**：`Modultest 1–4` 严格对标 2025/2026 官方考纲——50 分钟 24 分制阅读五部分（15 分及格，含气泡聊天补全 `Opg 2A/2B`、段内插句 `Opg 3`、三人匹配 `Opg 4`）、投诉/推荐信 + 90+ 词邮件双任务、`Mindmap` 禁选提醒与四图 `Paropgave` 互动卡，并配 B1/B1+ 双档范文与 IPA 口语逐字稿。
- **全真 DU3 Modul 4 模考卷**：`Modultest 1–4` 严格对标 2026 官方考纲——50 分钟 29 分制阅读四部分（`8 + 5 + 10 + 6`，含无词库开放完形 `Opg 3` 10 题）、125+ 词朋友邮件 + 100+ 词 `Blogindlæg` 观点辩论帖双任务、纯 `stikord` `Emneopgave` 陈述卡与先单人（`ca. 3 min./人`）后双人（`ca. 4 min.`）`Paropgave` 社会利弊互动卡，并配 B1+/B2- 双档范文与 IPA 口语辩论逐字稿。
- **NCD 5 高阶精研体系**：紧扣 PD3 与 Studieprøven 考核要求——覆盖统计图表黄金三步分析法、丹麦语低调反讽与曲言（*Underdrivelse/Litote*）、报刊社论与引述立场光谱、丹麦文化核心不可译词（*dannelse/tryghed/fællesskab*）以及双背景材料多源综述（*Syntese*）。

---

## 📂 仓库结构

```text
new-concept-danish/
├── .github/
│   └── workflows/
│       └── build-and-release.yml      # GitHub Actions 自动编译 PDF 并更新 Release 流水线
├── common/
│   └── ncd-style.sty                  # 统一教材 LaTeX 样式宏包（中丹混排 + 跨平台字体回退 + Charis SIL IPA）
├── syllabus/
│   └── 00_NCD_Syllabus.tex            # 《总目录与螺旋式语法大纲》（1–5 册，104 课）
├── ncd1/
│   ├── NCD1_Book.tex                  # 第一册主入口（Første Skridt，对标 Modul 1）
│   └── lessons/L01.tex ... L24.tex    # 单课独立模块
├── ncd2/
│   ├── NCD2_Book.tex                  # 第二册主入口（Fra Sætning til Tekst，对标 Modul 2）
│   └── lessons/L01.tex ... L24.tex    # 单课独立模块
├── modul2_tests/
│   ├── NCD2_Modultest_Book.tex        # DU3 Modul 2 专项训练与全真模考四套卷主入口
│   ├── drills/                        # 分题型专项训练（Opgave 1–4 各 8 套 + Skrivning 8 套）
│   └── tests/Test01.tex ... Test04.tex# 4 套全真模考试卷（阅读/写作/口语/详解）
├── ncd3/
│   ├── NCD3_Book.tex                  # 第三册主入口（Hverdag og Samfund，对标 Modul 3）
│   └── lessons/L01.tex ... L20.tex    # 单课独立模块
├── ncd3_workbook/
│   ├── NCD3_Workbook.tex              # DU3 Modul 3 伴学专项练习册主入口
│   ├── lessons/L01.tex ... L22.tex    # Part I 语法技能树 G01–G12 + Part II 分主题伴学 T01–T10
│   └── drills/M1_Opgave1.tex ... M8_Summary.tex # Part III 分题型专项与收官衔接
├── modul3_tests/
│   ├── NCD3_Modultest_Book.tex        # DU3 Modul 3 全真模考四套卷主入口
│   └── tests/Test01.tex ... Test04.tex# 4 套全真模考试卷（阅读/写作/口语/详解）
├── ncd4/
│   ├── NCD4_Book.tex                  # 第四册主入口（Holdning og Debat，对标 Modul 4）
│   └── lessons/L01.tex ... L20.tex    # 单课独立模块
├── modul4_tests/
│   ├── NCD4_Modultest_Book.tex        # DU3 Modul 4 全真模考四套卷主入口
│   └── tests/Test01.tex ... Test04.tex# 4 套全真模考试卷（阅读/写作/口语/详解）
├── ncd5/
│   ├── NCD5_Book.tex                  # 第五册主入口（Tanke og Perspektiv，对标 PD3 → Studieprøven）
│   └── lessons/L01.tex ... L16.tex    # 单课独立模块（全系列 104 课收官）
├── interactive/                       # 交互练习：题库抽取、YAML 题库、网页模板与构建脚本
├── audio/                             # 课文朗读稿、角色配音表与 TTS 合成脚本（录音输出到 dist/practice/audio/）
├── dist/                              # 编译生成的带书签完整分册 PDF + practice/index.html 练习页
├── publish.ps1                        # 增量多轮 XeLaTeX 编译（支持 -Only / -Force）与可选 Google Drive 增量同步脚本
├── CLAUDE.md                          # 给 Claude Code 的项目维护说明
└── LICENSE                            # GPL-3.0
```

---

## 🛠️ 本地编译与环境配置教程

如果你只需要**阅读或打印 PDF**，请直接前往上方的 [GitHub Releases](https://github.com/JaehaerysRL/new-concept-danish/releases/latest) 下载，跳过本节即可。
如果你想**修改源码、定制笔记或本地重新编译 PDF**，请按下列步骤配置环境：

### 第一步：安装 TeX Live（需含 `xelatex` 与 `ctex`）

<details>
<summary><b>Windows / macOS / Ubuntu Linux 安装命令与说明（点击展开）</b></summary>

- **Windows（推荐 TeX Live 完整版或基础版 + 中文/表格宏包）**
  1. 下载并安装 [TeX Live](https://tug.org/texlive/windows.html)（需包含 `xelatex`、`ctex`、`xecjk`、`tcolorbox`、`longtable`、`xltabular`、`pifont`、`booktabs`）。
  2. 打开 PowerShell 验证：`xelatex --version`。
- **macOS**
  1. 安装 [MacTeX](https://tug.org/mactex/)（或 `brew install --cask mactex`）及 PowerShell（`brew install --cask powershell`）。
- **Ubuntu / Debian Linux（与 GitHub CI 环境完全一致）**
  ```bash
  sudo apt-get update
  sudo apt-get install -y --no-install-recommends \
    texlive-xetex texlive-latex-recommended texlive-latex-extra \
    texlive-fonts-recommended texlive-pictures texlive-lang-chinese \
    fonts-sil-charis fonts-noto-core fonts-noto-cjk fonts-dejavu-core fontconfig
  sudo fc-cache -fv
  ```

</details>

### 第二步：安装所需字体

1. **必须安装：`Charis SIL`**（正文、丹麦语特殊字母 `æ/ø/å` 及全部国际音标 IPA `[ˀ]`/`[ð]` 依赖此字体）：
   - 下载地址：[SIL Charis SIL 官网](https://software.sil.org/charis/download/)（或 Ubuntu 包 `fonts-sil-charis` / macOS `brew install --cask font-charis-sil`）。
   - 解压后选中 `.ttf` 字体文件，右键 **“为所有用户安装”**（Windows）或双击安装到“字体册”（macOS）。
2. **推荐安装（已有自动回退，未装也可正常编译）**：
   - 无衬线字体：`Noto Sans`（未安装时在 [ncd-style.sty](./common/ncd-style.sty) 中自动回退至 `Arial` 或 `Charis SIL`）
   - 等宽字体：`DejaVu Sans Mono`（未安装时自动回退至 `Consolas` 或 `Charis SIL`）
   - 中文字体：Windows 使用系统自带宋体/黑体，macOS 使用系统自带苹方，Linux CI 自动使用 `Noto Serif CJK SC` / `Noto Sans CJK SC`。

### 第三步：克隆仓库并一键编译

```powershell
# 1. 克隆仓库
git clone https://github.com/JaehaerysRL/new-concept-danish.git
cd new-concept-danish

# 2. 增量编译：默认只重新编译源码有改动的分册（无改动时自动跳过）
.\publish.ps1                          # Windows PowerShell
# pwsh ./publish.ps1                   # macOS / Linux PowerShell

# 指定只编译某些分册，或强制全量重编 10 册
.\publish.ps1 -Only modul2_tests       # 仅编译 DU3 Modul 2 模考卷
.\publish.ps1 -Force                   # 强制全量重编全部 10 册 PDF
```

> [!NOTE]
> `publish.ps1` 会结合 `git` 提交/工作区状态与文件时间戳检测每册源码及 `common/` 样式是否变化，未改动分册自动 `[SKIP]`，避免污染 `dist/` 中未修改的 PDF。
> 脚本中的 `.\publish.ps1 -SyncDrive` 参数依赖个人环境已认证的 `gdrive` CLI 与目标云盘文件夹 ID，仅供作者本人增量同步有变动或云端缺失的 PDF 使用；普通本地编译不加 `-SyncDrive` 即可。

---

## 🧩 交互练习（NCD 1–5 全五册 104 课 + M3 练习册 30 章）

- **在线版**：<https://jaehaerysrl.github.io/new-concept-danish/practice/>（手机、平板可直接打开）
- **离线版**：克隆仓库后直接双击 [`dist/practice/index.html`](./dist/practice/index.html)，无需联网（录音在同目录的 `audio/` 里）；Release 中的单文件 `NCD_Practice.html` 不带录音，朗读会退回浏览器自带的语音

页面左侧是**书架**（手机上点顶部的课名打开）：点一本书只列出这本书的课程和各课进度，也可以按课名、语法点或生词搜索全部课程。

NCD 1–5 每课开头是**课文点读**：NCD 1 对话/独白、NCD 2–5 的 Tekst A/B 及生词表全部配有预录制的 Gemini TTS 录音（旁白 Charon，男声 Iapetus，女声 Leda/Kore），可以点句播放、全部连播、0.75×/1×/1.25× 变速、开关中文翻译，以及“跟读停顿”（每句后留出与原句等长的跟读时间）。考试格式课文里只剩空格的句子照常显示，但不朗读。

之后是生词闪卡、语序拼句，以及与 PDF 同步的练习 A/B/C（句中填空、改写、纠错、中译丹），带自动判分、错词高亮、书中解析和丹麦语朗读；开放式改写题可以自评“我的答案也对”。每组练习做完有小结，可以只重做没做对的题。学习进度只保存在本机浏览器里。

**M3 练习册**没有录音，也不提供朗读按钮。G01–G12 和 T01–T10 以讲解开头，接着是闪卡、拼句和练习 A–D（主题课另有开放练习 E）；M1–M8 按考试题型做成专门的界面：词库选词、对话补全、段落补句、三人信息匹配、写作（计词数、存草稿、对照范文）、口语问答和考前自检清单。

题库每课一个 YAML 文件，由脚本从 `.tex` 课文中抽取：

```text
interactive/
├── data/ncd1/L01.yaml … data/ncd5/L16.yaml   # 题库：flashcards / order / drill（cloze、write）
├── data/ncd3_workbook/  # M3 练习册：L01–L22 = G01–T10，L23–L30 = M1–M8
├── extract.py           # 从 ncd*/lessons/*.tex 生成题库（生词表 + 练习 A/B/C 及答案）
├── extract_workbook.py  # M3 练习册专用：讲解、练习 E 与 M1–M8 各题型（由 extract.py 调用）
├── template.html        # 单文件网页模板（内联 CSS/JS）
└── build.py             # 校验题库并生成 dist/practice/index.html
```

需要 Python 3 与 `pip install pyyaml`：

```powershell
python interactive/extract.py --force   # 课文 .tex 改动后重新抽取题库
python interactive/build.py             # 生成练习页
```

> [!NOTE]
> 首行带 `# hand-made` 标记的题库（如 `data/ncd2/L05.yaml`）是人工精编版，`extract.py --force` 不会覆盖。手工修改过某课题库后，加上这一行即可保护你的改动。

> [!TIP]
> NCD 1–5 中没有录音的句子会用系统自带的语音引擎朗读。Windows 用户如果听到的不是丹麦语口音，可以在「设置 → 时间和语言 → 语音」里添加 **Dansk** 语音包。

---

## ⚙️ CI/CD 自动化流水线与发布机制

本项目配置了 [`.github/workflows/build-and-release.yml`](./.github/workflows/build-and-release.yml) 自动化流水线：

1. **增量变更检测与按需编译（CI）**：每次向 `main` 推送、提交 Pull Request 或发布 `v*` 标签时，`detect-changes` 作业会比对变动路径，**仅对实际有源码修改（或 `common/` 样式修改）的分册执行 `pwsh ./publish.ps1 -Only ...`**；若本次提交未改动任何 LaTeX 分册，则直接跳过 TeX Live 安装与 PDF 编译。
2. **仅归档变动产物**：仅将本次重新编译的 PDF（及有变动的 `NCD_Practice.html`）上传为 Workflow Artifact（`ncd-books-pdf`）。
3. **GitHub Release 增量更新 / 完整发版（CD）**：
   - 平时向 `main` 推送更新时，**仅将本次重新编译的附件**覆盖更新（`--clobber`）到当前最新 Release，不重复上传未改动文件；
   - 推送新版本标签（例如 `git tag -a v1.8.0 -m "..." && git push origin v1.8.0`）创建全新 Release 时，仅重新编译与上一版本相比有变动的分册，并与仓库 `dist/` 中未改动分册一并打包发布，确保 [Releases 页面](https://github.com/JaehaerysRL/new-concept-danish/releases/latest) 的全部下载直链始终完整可用。
4. **按需部署交互练习**：仅当 `interactive/`、`audio/` 或 `dist/practice/` 有变动时才重新运行 `interactive/build.py` 并触发 `deploy-practice` 部署 [GitHub Pages](https://jaehaerysrl.github.io/new-concept-danish/practice/)；手动触发 `workflow_dispatch` 时可选 `force_all` 全量重编。

---

## 📜 许可证

本项目（LaTeX 源码、编译出的 PDF、交互练习的代码与题库）以 [GNU General Public License v3.0](./LICENSE) 发布。
你可以自由使用、修改和再分发；分发修改版时，需要同样以 GPL-3.0 公开源码并保留版权与许可声明。
