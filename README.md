# Statistics Paper Writing

**统计方法论文写作与精读**　·　[在线阅读引言](https://daisy951111.github.io/statistics-paper-writing/)　·　[60 篇论文索引](corpus/README.md)　·　[使用示例](examples/README.md)　·　[English](#english)

读一篇方法论文，先看作者怎样让读者理解研究背景，再看文献回顾中的哪一处限制真正引出了新方法。这里提供统计论文写作指令、带中文批注的语料库和本地检查工具。可以从一段引言开始，也可以追踪摘要中的主张如何在定理、模拟与应用中得到支持。

| 论文 | 期刊 | 摘要句位 | 引言句位 | 引言自然段 |
|---:|---:|---:|---:|---:|
| 60 | 7 | 458 | 2,807 | 500 |

## 从哪里开始

**直接阅读。** 打开[阅读页](https://daisy951111.github.io/statistics-paper-writing/)，输入论文编号，先读首段和次段，再切换到全部段落。点击柱形可跳到对应段落，展开批注查看每句的功能和定位词。下载 [index.html](index.html) 后可离线使用，原文链接需联网。在[论文索引](corpus/README.md)点击编号，即可对照摘要逐句批注与引言段落分析。也可以直接浏览 [Statistics and Computing 的 9 篇论文](corpus/guides/SC.md)。

| 读者关心的问题 | 先看哪篇 | 阅读时留意 |
|---|---|---|
| 怎样从临床研究进入统计模型 | [J3 · JASA](https://doi.org/10.1080/01621459.2021.1957900) | 首段用实际队列明确比较目标。次段如何接住生存分位差异。 |
| 怎样让不同的应用指向同一个模型 | [C8 · Statistics and Computing](https://doi.org/10.1007/s11222-025-10629-3) | 两个领域的案例怎样共用多响应结构。 |
| 已有方法能工作，为什么还需要新构造 | [C6 · Statistics and Computing](https://doi.org/10.1007/s11222-025-10820-6) | 从重抽样中的频率出发，辨别哪些概率仍需推断。 |

**用作写作助手。** 从本页选择 Code → Download ZIP，解压后保留目录结构。在能读取本地项目的助手中打开解压后的目录，指定 [SKILL.md](SKILL.md) 为写作指南。支持本地技能的工具可将完整目录命名为 `statistics-paper-writing`，放入该工具指定的技能目录。让助手在本地读取你提供的稿件，无需把稿件传到公开仓库。

> 请按 SKILL.md 审阅我提供的 Introduction。只分析，不改稿。先用一句话概括主线，再逐段指出本段新增了什么、末句如何引出下一段、哪些相邻段可以合并。对照同一统计问题的两篇参考论文，保留论断的适用条件。

**本地检索。** 以下命令在项目根目录运行，使用 Python 3.9 或更高版本，只需标准库。Windows 下可用 `py` 替换 `python3`。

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

This toolkit helps authors plan and review statistical methods papers. It pairs a [writing guide](SKILL.md) with Chinese annotations for 60 papers from seven journals. The [online reader](https://daisy951111.github.io/statistics-paper-writing/) connects 500 Introduction paragraphs to 2,807 sentence positions. The [journal guides](corpus/README.md) also cover 458 Abstract positions. Select a paper ID to read its annotated abstract alongside an outline of its Introduction. The annotations describe rhetorical functions and give source pointers.

Download and extract the repository. Open `index.html` locally or run the Python commands above from the project root. No third-party Python packages are required. For an assistant that can read project files, point it to `SKILL.md`, supply the manuscript privately and specify whether to review or revise. One possible request is shown below.

> Review my Introduction without rewriting it. Identify the research setting, the closest existing method and the specific reason for the proposed change. Explain how each paragraph follows from the previous one. Flag claims that depend on evidence I have not supplied.

The selection is purposive. The annotations are model-assisted and have not been independently double-coded. Some source versions differ from the published articles. Consult the original work before citing any substantive result.

## 许可与署名 · License and attribution

本项目原创代码、文档、模板、示例和原创标注采用 [MIT 许可](LICENSE)。该许可不涵盖所引论文、第三方文献或其他外部材料。作者与原始出处见[论文索引](corpus/README.md)，原文版本见[取材记录](corpus/sources.tsv)。引用文献时请保留相应的作者和出处。

The [MIT License](LICENSE) covers the original code, documentation, templates, examples and annotations in this project. It does not relicense the cited articles, third-party works or externally linked material. Rights in those works remain with their respective holders.
