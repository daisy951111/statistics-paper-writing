# Statistics Paper Writing

[![Download ZIP · 下载标准安装包 v1.0.0](https://img.shields.io/badge/Download-ZIP-0969DA?style=for-the-badge&logo=github&logoColor=white)](https://github.com/daisy951111/statistics-paper-writing/releases/download/v1.0.0/statistics-paper-writing.zip) [![Read Online · 在线精读](https://img.shields.io/badge/Read-Online-08796B?style=for-the-badge)](https://daisy951111.github.io/statistics-paper-writing/)

[安装教程](#安装与使用) · [论文索引](corpus/README.md) · [示例](examples/README.md) · [版本](https://github.com/daisy951111/statistics-paper-writing/releases) · [English](#english)

**统计方法论文写作与精读**

从 60 篇论文中学习如何用研究背景引出统计问题，用定理和实验说明方法的适用范围。也可以让 AI 助手对照范例审阅你的稿件。

| 样本 | 摘要 | 引言 |
|---|---|---|
| 7 种期刊 · 60 篇 | 458 个句位 | 2,807 个句位 · 500 个自然段 |

## 先读一篇

打开[阅读页](https://daisy951111.github.io/statistics-paper-writing/)，输入论文编号，先读首段和次段，再切换到全部段落。点击柱形可跳到对应段落，展开批注查看每句的功能和定位词。解压项目后用浏览器打开 [index.html](index.html) 即可离线阅读，原文链接需联网。在[论文索引](corpus/README.md)点击编号，即可对照摘要逐句批注与引言段落分析。也可以直接浏览 [Statistics and Computing 的 9 篇论文](corpus/guides/SC.md)。

| 读者关心的问题 | 先看哪篇 | 阅读时留意 |
|---|---|---|
| 怎样从临床研究进入统计模型 | [J3 · JASA](https://doi.org/10.1080/01621459.2021.1957900) | 首段用实际队列明确比较目标。次段如何接住生存分位差异。 |
| 怎样让不同的应用指向同一个模型 | [C8 · Statistics and Computing](https://doi.org/10.1007/s11222-025-10629-3) | 两个领域的案例怎样共用多响应结构。 |
| 已有方法能工作，为什么还需要新构造 | [C6 · Statistics and Computing](https://doi.org/10.1007/s11222-025-10820-6) | 从重抽样中的频率出发，辨别哪些概率仍需推断。 |

## 安装与使用

只想阅读论文批注时，打开[在线阅读页](https://daisy951111.github.io/statistics-paper-writing/)即可。使用 AI 助手时，选择下面一种方式。

| 使用环境 | 从这里开始 |
|---|---|
| ChatGPT 或 Claude 网页版 | [导入技能](#网页版助手) |
| Codex、Claude Code、Gemini CLI 或 VS Code 中的 GitHub Copilot | [安装到本地](#本地助手) |
| 没有技能入口，或只想临时审阅一段文字 | [在普通对话中使用](#普通对话) |

### 准备文件

点击顶部的 **Download ZIP**，或直接[下载 v1.0.0 标准安装包](https://github.com/daisy951111/statistics-paper-writing/releases/download/v1.0.0/statistics-paper-writing.zip)。打开 `statistics-paper-writing.zip`，确认第一层文件夹是 `statistics-paper-writing`，打开该文件夹就能看到 [SKILL.md](SKILL.md)。

- **网页版助手**若支持导入 ZIP，直接上传下载的压缩包。
- **本地助手**请先解压，再按[安装位置](#本地助手)复制整个 `statistics-paper-writing` 文件夹，保留其中的语料、脚本和参考资料。

如果文件夹名带有 `-main` 或 `-1.0.0` 等后缀，请先解压，把直接包含 `SKILL.md` 的文件夹改名为 `statistics-paper-writing`。需要上传 ZIP 时，重新压缩整个文件夹，确保包内路径为 `statistics-paper-writing/SKILL.md`。

安装前请检查指令和脚本。手稿放在自己的工作目录中，公开仓库无需接收任何稿件或研究数据。使用在线助手时遵守所在单位和合作者的保密要求。

### 网页版助手

**ChatGPT** · [官方说明](https://help.openai.com/en/articles/20001066-skills-in-chatgpt)

1. 在侧边栏打开 **Plugins → Skills → Add → Upload from your computer**。入口取决于账号和工作区权限。
2. 按上传窗口接受的格式选择技能包。若接受 ZIP，选择 `statistics-paper-writing.zip`。等待扫描完成，按页面提示检查并确认安装。
3. 在新对话中输入 `@`，选择 `statistics-paper-writing`，再输入下方的[测试请求](#检查是否生效)。如果没有上传入口，可用[普通对话](#普通对话)方式。

**Claude 网页版** · [导入说明](https://support.claude.com/en/articles/12512180-use-skills-in-claude) · [ZIP 结构](https://support.claude.com/en/articles/12512198-how-to-create-custom-skills)

1. 在 **Settings → Capabilities** 确认已开启文件创建和代码执行功能。团队账号还可能需要管理员授权。
2. 打开 **Plugins → Add → Upload plugin**，上传 `statistics-paper-writing.zip`。若界面显示 **Customize**，则选择 **Customize → Skills → + → Create skill → Upload a skill**。
3. 确认技能可用，在新对话中写明“请使用 statistics-paper-writing”，并说明要审阅哪一节、是否允许改写。

### 本地助手

将整个 `statistics-paper-writing` 文件夹复制到下表所列目录，缺少目录时可新建。以 Codex 为例，完成后应能找到 `~/.agents/skills/statistics-paper-writing/SKILL.md`。同一工具只需安装一份。

| 工具与官方说明 | 放置位置 | 在哪里调用 |
|---|---|---|
| [Codex CLI 或 IDE 扩展](https://learn.chatgpt.com/docs/build-skills) | 个人目录 `~/.agents/skills/`，或项目下的 `.agents/skills/` | 输入 `/skills` 查看列表，或在提示词中使用 `$statistics-paper-writing`。 |
| [Claude Code](https://code.claude.com/docs/en/skills) | 个人目录 `~/.claude/skills/`，或项目下的 `.claude/skills/` | 输入 `/statistics-paper-writing`，空格后写审阅要求。 |
| [Gemini CLI](https://geminicli.com/docs/cli/skills/) | 个人目录 `~/.gemini/skills/`，或项目下的 `.gemini/skills/` | 执行 `/skills reload` 和 `/skills list`，再在请求中写出技能名，按提示确认启用。 |
| [GitHub Copilot](https://docs.github.com/en/copilot/concepts/customizations/agent-skills) · [VS Code](https://code.visualstudio.com/docs/agent-customization/agent-skills) | 当前项目下的 `.github/skills/` | 打开项目，在支持技能的聊天会话中输入 `/`，选中 `statistics-paper-writing`，再补充任务。 |

Windows 用户可在文件资源管理器地址栏输入 `%USERPROFILE%` 打开个人目录。例如，Codex 的完整入口是 `%USERPROFILE%\.agents\skills\statistics-paper-writing\SKILL.md`。macOS 和 Linux 中的 `~` 表示个人目录。

### 普通对话

在 ChatGPT、Claude、Gemini、DeepSeek 等对话界面中，可粘贴 [SKILL.md](SKILL.md) 的正文，并按任务补充材料。例如，审阅引言时，再提供[引言写法](references/introductions.md)和[一篇同领域范例](corpus/guides/JASA.md#j3)的批注。可以上传文件，也可以复制相关段落。助手只能依据它实际读到的内容工作，单独粘贴指令无法自动加载其余语料或运行脚本。

### 检查是否生效

先试一条不需要提供私人手稿的请求。

> 请使用 statistics-paper-writing，读取 corpus/guides/JASA.md 中的 J3。用中文说明 I1–I5 如何建立研究背景、I6 怎样接住上一段，再指出摘要中哪一句首次提出方法。只用文件中的批注回答。若无法读取文件，请明确说明。

**核对结果。** J3 的引言从肺癌异质性和队列研究引出不同生存分位上的关联。I6 引入分位数回归，摘要 A4 首次提出新的推断程序。若助手无法定位 J3，检查安装目录是否多套了一层，并确认它能读取 `corpus/`。普通对话中请直接附上 [J3 批注](corpus/guides/JASA.md#j3)。

### 审阅自己的引言

> 请按 statistics-paper-writing 审阅我提供的 Introduction，只分析，不改稿。用一句话概括主线，再逐段指出本段新增了什么、末句如何引出下一段、哪些相邻段可以合并。选两篇研究问题接近的参考论文作比较。特别检查已有方法能解决什么，以及本文为什么仍需提出新方法。

更多练习见[使用示例](examples/README.md)。已在本地验证 Codex 能识别本技能，其余平台的操作步骤依据各自官方文档整理。菜单名称和可用功能可能因版本或工作区设置而异。

## 本地检索

只有直接运行检索和检查脚本时才需要 Python 3.9 或更高版本。脚本只用标准库。在项目根目录运行以下命令，Windows 下可用 `py` 替换 `python3`。

~~~sh
python3 scripts/papers.py --journal "S&C" --brief
python3 scripts/moves.py J3 --section A
python3 scripts/paragraphs.py J3 C8 --opening --sentences
python3 scripts/paragraphs.py --check --stats
~~~

## 项目内容

| 入口 | 用途 |
|---|---|
| [SKILL.md](SKILL.md) | 从审阅、改写或翻译范围，选择摘要、引言、方法、理论、模拟和应用的工作流程。 |
| [references/](references/) | [引言写法](references/introductions.md)、[期刊与论证路线](references/editorial.md)、[定理与证明](references/theory.md)、[模拟与实证](references/evaluation.md)。 |
| [corpus/](corpus/README.md) | 论文与版本索引、15 类写作功能、两节的逐句标注、引言自然段与段间承接。 |
| [scripts/](scripts/) | [工具用法](references/tools.md) · 按论文、期刊或写作功能检索，检查显式引用和标签，复核逐次模拟结果。 |
| [assets/](assets/) | [论证工作表](assets/argument-map.md)、[模拟设计表](assets/study-plan.csv)、[LaTeX 表格](assets/results-table.tex)。 |
| [examples/](examples/README.md) | 比较同一篇文章的摘要和首段，找出示例文字中的证据缺口，复核模拟分母。 |

## 语料范围与引用

样本选自 2023–2026 年正式卷期，涵盖 JASA、JRSS B、Biometrika、The Annals of Statistics、Biometrics、Statistics and Computing 和 Statistics in Medicine。标注基于 19 篇期刊正文、3 篇作者存档稿和 38 篇预印本。版本间的分段和句界可能不同。分组为 55 篇参考和 5 篇练习。

批注由模型辅助整理，未经双人独立编码。段内逻辑和功能标签属于阅读判断。样本经有目的选取，不能代表整本期刊的偏好。正文包含定位词和中文分析，未收录论文全文。引用科学结论时，请按[来源表](corpus/sources.tsv)核对实际版本，再查原论文。详见[标注方法](references/corpus.md)和[段落计数](references/paragraph-data.md)。

项目设计参考了 gulucaptain 及贡献者的 [Best-Paper-Writing-Skill](https://github.com/gulucaptain/Best-Paper-Writing-Skill)（[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)）。本项目针对统计方法论文重新选取样本，编写了功能标注、段落分析和统计检查程序。链接论文的版权归各自权利人所有。

## English

[Download the v1.0.0 skill package (ZIP)](https://github.com/daisy951111/statistics-paper-writing/releases/download/v1.0.0/statistics-paper-writing.zip) · [Read online](https://daisy951111.github.io/statistics-paper-writing/) · [Paper index](corpus/README.md) · [Releases](https://github.com/daisy951111/statistics-paper-writing/releases)

Statistics Paper Writing helps authors draft and review statistical methods papers. Its Chinese annotations cover 458 Abstract and 2,807 Introduction sentence positions in 60 papers from seven journals. The reader traces 500 Introduction paragraphs. Select a paper ID in the index to compare an abstract with its Introduction.

### Quick start

1. Download the ZIP above and check that it contains `statistics-paper-writing/SKILL.md`. If the folder name ends in `-main` or a version number, extract the archive and rename the folder containing `SKILL.md` to `statistics-paper-writing`. For web uploads, zip the renamed folder again.
2. For local use, extract the entire folder. For Codex, copy it into `~/.agents/skills/` and invoke `$statistics-paper-writing`. For Claude Code, use `~/.claude/skills/` and invoke `/statistics-paper-writing`. For Gemini CLI, use `~/.gemini/skills/` and check `/skills list`. In VS Code with GitHub Copilot, place it under `.github/skills/` in your project and select it from the chat slash menu.
3. For ChatGPT or Claude on the web, check whether your workspace allows skill uploads. If ZIP uploads are supported, select `statistics-paper-writing.zip`. See the [web setup instructions](#网页版助手). You can also paste the [writing instructions](SKILL.md) and selected reference notes into an ordinary chat.
4. Try the request below before sharing a manuscript. The expected Abstract sentence is **A4**.

> Use statistics-paper-writing to read J3 in corpus/guides/JASA.md. Explain how the first paragraph motivates quantile regression and identify the first Abstract sentence that introduces the proposed method. If you cannot read the file, say so.

To browse offline, open `index.html` in a browser. The optional command-line tools require Python 3.9+ and its standard library. Annotations are model-assisted and have not been independently double-coded. The sample is purposive, and some source versions differ from the published articles. Consult the original papers before citing substantive results.

## 许可与署名 · License and attribution

本项目原创代码、文档、模板、示例和原创标注采用 [MIT 许可](LICENSE)。该许可不涵盖所引论文、第三方文献或其他外部材料。作者与原始出处见[论文索引](corpus/README.md)，原文版本见[取材记录](corpus/sources.tsv)。引用文献时请保留相应的作者和出处。

The [MIT License](LICENSE) covers the original code, documentation, templates, examples and annotations in this project. It does not relicense the cited articles, third-party works or externally linked material. Rights in those works remain with their respective holders.
