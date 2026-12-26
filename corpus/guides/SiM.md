# Statistics in Medicine

[全部论文](../README.md) · [写作功能表](../roles.tsv) · [逐句数据](../moves.tsv)

A 标记摘要句序，I 标记引言句序。P 是原文自然段，L 是单列清单。表中内容为中文阅读批注，定位词只用于回查原文。

[S1](#s1)　[S2](#s2)　[S3](#s3)　[S4](#s4)　[S6](#s6)　[S7](#s7)　[S8](#s8)　[S9](#s9)

## S1

[Estimands and Cumulative Incidence Function Regression in Clinical Trials: Some New Results on Interpretability and Robustness](https://doi.org/10.1002/sim.10236)

Bühler, Cook & Lawless (2024) · [期刊正文](https://pmc.ncbi.nlm.nih.gov/articles/PMC11589047/) · [引言分段依据](https://pmc.ncbi.nlm.nih.gov/articles/PMC11589047/) · 参考组

### 摘要逐句读

| 句序 | 写作功能 | 本句作用 | 定位词 |
|---|---|---|---|
| A1 | 背景 | 交代竞争风险试验 | semi-competing |
| A2 | 已有工作 | 引出两类回归 | frameworks |
| A3 | 理论结果 | 推导错设下目标 | intensity-based |
| A4 | 数值研究 + 理论结果 | 分辨原假设下的检验性质 | established |
| A5 | 解释与边界 | 提醒补充分析 | treatment |
| A6 | 实证应用 | 实例说明 | illustration |

### 引言如何展开

先让疾病进程决定哪些事件可能先后发生，模型名称放在段末。适合结局定义会改变方法选择的稿件。

| 段落 | 句序 | 与前段的衔接 | 段内逻辑 |
|---|---|---|---|
| P1 | I1–I4 | 建立背景 | 复杂病程→肿瘤等试验中的致死与非致死事件→多状态描述 |
| P2 | I5–I8 | 区分概念 · 病程历史对模型解释有何影响 | 强度模型条件于事件历史→与随机化比较的关系 |
| P3 | I9–I15 | 引出限制 · 从条件强度转向边际目标 | 边际模型更易解释→错设时究竟估计什么 |
| P4 | I16–I20 | 扩展范围 · 估计之外还需界定检验 | 从估计对象转向检验原假设→方差处理 |
| P5 | I21–I30 | 归纳或导航 · 模型与检验分开验证 | 把病程、模型及推断问题对应到后续章节 |

分段说明　图和图注不另计段。

[返回论文索引](../README.md)

## S2

[Statistical inference for time-to-event data in non-randomized cohorts with selective attrition](https://doi.org/10.1002/sim.9952)

Wang et al. (2024) · [作者稿](https://pmc.ncbi.nlm.nih.gov/articles/PMC10841700/) · [引言分段依据](https://pmc.ncbi.nlm.nih.gov/articles/PMC10841700/) · 参考组

### 摘要逐句读

| 句序 | 写作功能 | 本句作用 | 定位词 |
|---|---|---|---|
| A1 | 背景 | 多季节随机方案造成重复随访 | seasons |
| A2 | 方法构造 + 缺口 | 用权重处理选择性流失 | attrition |
| A3 | 方法构造 | 用重抽样处理相关性 | season |
| A4 | 数值研究 | 模拟检查推断 | estimates |
| A5 | 实证应用 | 回到原试验 | invested |

### 引言如何展开

首段只完成一次随机化与跨季接种设计的交代。下段复用季节这一时间单位，解释谁还会进入观察。

| 段落 | 句序 | 与前段的衔接 | 段内逻辑 |
|---|---|---|---|
| P1 | I1–I2 | 建立背景 | 流感疫苗试验与比较组→一次随机化延续多个季节 |
| P2 | I3–I5 | 接续展开 · 一次随机化如何跨季延续 | 逐季返访与再接种→终点如何计时 |
| P3 | I6–I12 | 引出限制 · 谁会再次进入分析 | 返回者经过选择且重复出现→两种相互关联的困难 |
| P4 | I13–I17 | 比较方案 · 常规调整能否同时解决两个问题 | 选择调整与相关性处理各自覆盖什么 |
| P5 | I18–I20 | 回应困难 · 两项困难分别怎样处理 | 按两类困难分别安排估计和相关性处理 |
| P6 | I21–I24 | 归纳或导航 · 在哪些场景检验 | 交代多季模拟与原试验分析 |

[返回论文索引](../README.md)

## S3

[Tuning LASSO Models for Propensity Score Weighting and Using Synthetic Negative Control Exposures for Residual Bias Detection](https://doi.org/10.1002/sim.70503)

Wyss et al. (2026) · [期刊正文](https://pmc.ncbi.nlm.nih.gov/articles/PMC13055431/) · [引言分段依据](https://pmc.ncbi.nlm.nih.gov/articles/PMC13055431/) · 参考组

### 摘要逐句读

| 句序 | 写作功能 | 本句作用 | 定位词 |
|---|---|---|---|
| A1 | 背景 | 引出高维倾向评分 | healthcare |
| A2 | 已有工作 | 常规调参优化预测 | cross-validation |
| A3 | 已有工作 + 比较与取舍 | 加权偏差需要不同调参 | regularization |
| A4 | 已有工作 | 影响函数提供依据 | undersmoothing |
| A5 | 缺口 | 实务中难以获得 | efficient |
| A6 | 研究目标 | 用平衡性替代指导 | undersmoothing |
| A7 | 方法构造 + 缺口 | 引入负对照补查残余偏倚 | balance-based |
| A8 | 理论结果 | 说明诊断能识别什么 | control |
| A9 | 数值研究 | 展示数值证据 | cross-validation |
| A10 | 解释与边界 | 交代何时有用 | infeasible |

### 引言如何展开

从例行医疗数据能回答的研究需求转到混杂调整，再说明协变量为什么多。调参问题留到下一段。

| 段落 | 句序 | 与前段的衔接 | 段内逻辑 |
|---|---|---|---|
| P1 | I1–I5 | 建立背景 | 常规医疗记录→混杂因素及其代理→大规模协变量调整 |
| P2 | I6–I10 | 缩小范围 · 大规模调整通常怎样拟合 | 用套索拟合倾向评分→预测导向的调参未必适合加权 |
| P3 | I11–I13 | 回顾已有工作 · 预测调参与加权目标不同 | 引用欠平滑思路→解释为何放宽常规选择 |
| P4 | I14–I17 | 引出限制 · 理论调参依据能否实施 | 理论依据依赖影响函数等条件→实际选择困难 |
| P5 | I18–I22 | 回应困难 · 怎样选参数并检查残余偏差 | 用平衡性指导调参→再以合成负对照检查残余偏差 |

[返回论文索引](../README.md)

## S4

[A Comparison of Statistical Methods for Time-To-Event Analyses in Randomized Controlled Trials Under Non-Proportional Hazards](https://doi.org/10.1002/sim.70019)

Klinglmüller et al. (2025) · [期刊正文](https://pmc.ncbi.nlm.nih.gov/articles/PMC11840476/) · [引言分段依据](https://pmc.ncbi.nlm.nih.gov/articles/PMC11840476/) · 参考组

### 摘要逐句读

| 句序 | 写作功能 | 本句作用 | 定位词 |
|---|---|---|---|
| A1 | 缺口 | 非比例风险下缺统一方案 | hazards |
| A2 | 已有工作 | 方法选择很多 | non-parametric |
| A3 | 研究目标 + 数值研究 | 设定比较场景 | non-proportional |
| A4 | 数值研究 | 明确评价指标 | survival |
| A5 | 数值研究 | 归纳功效与解释性权衡 | interpretability |
| A6 | 比较与取舍 + 解释与边界 | 检验有力却难解释 | interpretable |
| A7 | 比较与取舍 | 补充原假设限制 | hypothesis |
| A8 | 比较与取舍 | 比较均值差的表现 | well-interpretable |
| A9 | 比较与取舍 + 数值研究 | 报告参数法偏差和覆盖 | model-based |
| A10 | 实证应用 | 用重建试验作示例 | reconstructed |

### 引言如何展开

开篇先给出比例风险成立时的试验分析基准。原文多处短段分别承担转折，精简时可把相邻基准与例外合写。

| 段落 | 句序 | 与前段的衔接 | 段内逻辑 |
|---|---|---|---|
| P1 | I1–I2 | 建立背景 | 时间结局试验→比例风险下的常用检验与解释 |
| P2 | I3–I4 | 引出限制 · 比例风险何时失效 | 真实效果可能随时间变化→非比例风险 |
| P3 | I5–I9 | 接续展开 · 偏离的具体影响 | 解释功效和风险比的变化→权重还取决于设计 |
| P4 | I10 | 比较方案 · 其他效应量能否帮助解释 | 提出可解释的生存分布差异量 |
| P5 | I11–I15 | 区分概念 · 估计量和检验目标不同 | 把检验的零假设与效应估计分开 |
| P6 | I16–I17 | 扩展范围 · 随访条件也改变评价 | 加入删失、随访及试验规划的评价要求 |
| P7 | I18–I20 | 回顾已有工作 · 已有检验怎样应对 | 回顾加权或组合检验 |
| P8 | I21–I22 | 并列补充 · 另一类分布比较 | 另一路线直接使用生存分布的差异 |
| P9 | I23–I28 | 引出限制 · 临床目标怎样影响取舍 | 效应量的选择受临床目标与曲线形状影响 |
| P10 | I29–I32 | 接续展开 · 比较时点也需选择 | 时间点和随访截止影响不同方法的用途 |
| P11 | I33 | 缩小范围 · 把诸多取舍收成一个任务 | 收束为非比例风险下的系统比较 |
| P12 | I34–I36 | 回顾已有工作 · 候选方案从何而来 | 交代前序综述如何界定候选方法 |
| P13 | I37–I43 | 扩展范围 · 场景还有哪些实际依据 | 用实际审评资料确定效果模式 |
| P14 | I44–I45 | 接续展开 · 把观察到的情形用于模拟 | 由这些模式安排模拟及建议的使用范围 |
| P15 | I46–I51 | 给出证据 · 怎样保证比较公允 | 说明中立比较的设计与另行报告的部分 |
| P16 | I52–I57 | 归纳或导航 · 读者如何查证 | 按方法、情境、性能与建议导航 |

[返回论文索引](../README.md)

## S6

[Matching-Assisted Power Prior for Incorporating Real-World Data in Randomized Clinical Trial Analysis](https://doi.org/10.1002/sim.10342)

Qian et al. (2025) · [期刊正文](https://pmc.ncbi.nlm.nih.gov/articles/PMC11754725/) · [引言分段依据](https://pmc.ncbi.nlm.nih.gov/articles/PMC11754725/) · 参考组

### 摘要逐句读

| 句序 | 写作功能 | 本句作用 | 定位词 |
|---|---|---|---|
| A1 | 背景 | 引出外部信息 | leveraging |
| A2 | 背景 | 罕见病有样本困难 | diseases |
| A3 | 背景 | 提出借用需求 | historical |
| A4 | 缺口 | 可比性限制借用 | principled |
| A5 | 已有工作 | 介绍两类已有工具 | adjustments |
| A6 | 方法构造 + 关键原理 | 提出匹配辅助方法 | matching-assisted |
| A7 | 关键原理 | 先筛可比个体 | groups |
| A8 | 关键原理 | 再用先验控制借用 | implemented |
| A9 | 比较与取舍 | 对照传统权重 | conventional |
| A10 | 数值研究 | 数值比较 | score-integrated |

### 引言如何展开

从招募与试验成本说明借用外部数据的吸引力，段末交代可比性风险。避免把借用直接写成精度提升。

| 段落 | 句序 | 与前段的衔接 | 段内逻辑 |
|---|---|---|---|
| P1 | I1–I13 | 建立背景 | 试验的证据价值→招募与资源约束→外部信息的机会及偏差 |
| P2 | I14–I24 | 比较方案 · 借用外部资料时怎样控制偏差 | 频率学派与贝叶斯方法→可比性和借用量两项要求 |
| P3 | I25–I34 | 缩小范围 · 如何控制借用程度 | 幂先验用权重调节信息→异质性和样本量的影响 |
| P4 | I35–I37 | 接续展开 · 让可比性参与定权 | 倾向评分与幂先验结合→设计阶段控制借用量 |
| P5 | I38–I46 | 引出限制 · 分层内资料不足时怎么办 | 分层内样本不足→为何考虑改用匹配 |
| P6 | I47–I52 | 回应困难 · 从层内比较转到个体匹配 | 先匹配对象再调整权重→明确两步分工 |
| P7 | I53–I56 | 归纳或导航 · 怎样检查借用后的错误 | 从方法和错误率比较到针灸实例 |

[返回论文索引](../README.md)

## S7

[Measuring the Performance of Survival Models to Personalize Treatment Choices](https://doi.org/10.1002/sim.70050)

Efthimiou et al. (2025) · [期刊正文](https://pmc.ncbi.nlm.nih.gov/articles/PMC11983264/) · [引言分段依据](https://pmc.ncbi.nlm.nih.gov/articles/PMC11983264/) · 参考组

### 摘要逐句读

| 句序 | 写作功能 | 本句作用 | 定位词 |
|---|---|---|---|
| A1 | 背景 | 引出个体获益预测 | predict |
| A2 | 解释与边界 | 提示治疗选择用途 | individualized |
| A3 | 已有工作 | 已有评价量 | predictions |
| A4 | 方法构造 | 延伸到生存终点 | focusing |
| A5 | 定义与条件 | 定义不同表现目标 | participant-level |
| A6 | 方法构造 | 展开区分度与校准 | discrimination |
| A7 | 解释与边界 | 说明不同验证场景 | validation |
| A8 | 数值研究 + 实证应用 | 模拟和实例 | participants |
| A9 | 软件与资源 | 配套代码 | implementing |

### 引言如何展开

以临床预测服务的决策为背景，先讲常规表现如何评价。改变决策目标时才引出新的验证困难。

| 段落 | 句序 | 与前段的衔接 | 段内逻辑 |
|---|---|---|---|
| P1 | I1–I5 | 建立背景 | 临床预测支持决策→区分预测表现和决策后果 |
| P2 | I6–I12 | 引出限制 · 从预测疾病换成选择治疗 | 预测个体治疗获益→反事实缺失使验证改变 |
| P3 | I13–I24 | 回顾已有工作 · 个体获益缺少直接真值 | 梳理专门的评价指标→对照各自评价对象 |
| P4 | I25–I32 | 扩展范围 · 专用评价还能如何扩展 | 从已有评价框架扩展到参与者级生存资料 |
| P5 | I33–I35 | 归纳或导航 · 哪些例子支撑评价 | 用模拟和实例说明后续评价顺序 |

[返回论文索引](../README.md)

## S8

[Assessing Covariate Balance with Small Sample Sizes](https://doi.org/10.1002/sim.70212)

Hripcsak et al. (2025) · [预印本 · medRxiv v3](https://www.medrxiv.org/content/10.1101/2024.04.23.24306230v3.full.pdf) · [引言分段依据](https://pmc-oa-opendata.s3.amazonaws.com/PMC11071580.3/PMC11071580.3.xml) · 参考组

### 摘要逐句读

| 句序 | 写作功能 | 本句作用 | 定位词 |
|---|---|---|---|
| A1 | 背景 | 引入倾向评分调整 | stratification |
| A2 | 已有工作 | 强调调整后诊断 | diagnostics |
| A3 | 说明例子 | 说明常用阈值 | covariate |
| A4 | 缺口 | 小样本会误报 | chance |
| A5 | 数值研究 | 展示问题规模 | real-world |
| A6 | 缺口 | 引入新的使用障碍 | precision |
| A7 | 方法构造 | 提出新诊断 | standardized |
| A8 | 数值研究 + 实证应用 | 模拟与真实资料 | real-world |
| A9 | 数值研究 | 核查多数据库情形 | meta-analysis |
| A10 | 解释与边界 | 说明对研究审查的意义 | diagnostics |

### 引言如何展开

从观察性研究可信度谈到分析流程的自由度，再说明诊断如何约束重复尝试。先让诊断有用途，再谈算法。

| 段落 | 句序 | 与前段的衔接 | 段内逻辑 |
|---|---|---|---|
| P1 | I1–I10 | 建立背景 | 分析路径众多→预先约定方案与诊断→识别可能偏倚的研究 |
| P2 | I11–I17 | 缩小范围 · 诊断具体检查什么 | 回到混杂与倾向评分→用标准化差异检查平衡 |
| P3 | I18–I20 | 区分概念 · 描述性统计如何支持取舍 | 描述失衡与决定能否继续分析有不同要求 |
| P4 | I21–I27 | 引出限制 · 偶然失衡也会被误判 | 偶然波动也会触发告警→区分系统与随机失衡 |
| P5 | I28–I29 | 比较方案 · 大样本的相反情形 | 大样本反过来突出微小差异→说明固定阈值的用途 |
| P6 | I30–I38 | 引出限制 · 小样本叠加多重检查 | 小样本和大量协变量叠加→需要权衡误报与功效 |
| P7 | I39–I43 | 扩展范围 · 检查扩展到多个数据库 | 多数据库重复检查→综合结果可能受到影响 |
| P8 | I44–I48 | 缩小范围 · 哪些协变量参与检查 | 到底检查哪些变量→不同集合的取舍 |
| P9 | I49–I51 | 接续展开 · 确定变量仍要解释失败 | 即使集合固定仍要决定如何解释未通过 |
| P10 | I52–I60 | 归纳或导航 · 怎样评价诊断 | 从诊断规则到模拟和实际数据比较 |

分段说明　使用 PMC11071580.3 对应的第三版。

[返回论文索引](../README.md)

## S9

[A double-Cox model for non-proportional hazards survival analysis with frailty](https://doi.org/10.1002/sim.9760)

Begun, Kulinskaya & Ncube (2023) · [期刊正文](https://pmc.ncbi.nlm.nih.gov/articles/PMC10946853/) · [引言分段依据](https://pmc.ncbi.nlm.nih.gov/articles/PMC10946853/) · 练习组

### 摘要逐句读

| 句序 | 写作功能 | 本句作用 | 定位词 |
|---|---|---|---|
| A1 | 已有工作 | 引入常规生存回归 | semi-parametric |
| A2 | 定义与条件 | 明确比例风险条件 | requirement |
| A3 | 方法构造 | 加入第二个回归项 | non-proportional |
| A4 | 关键原理 + 比较与取舍 | 说明与既有形式的关系 | hazard |
| A5 | 方法构造 | 命名新模型 | double-cox |
| A6 | 方法构造 | 限定分布和推断对象 | double-cox |
| A7 | 数值研究 | 展示覆盖表现 | likelihood-based |
| A8 | 数值研究 + 比较与取舍 | 核对简化情形 | over-parametrized |
| A9 | 实证应用 | 糖尿病实例 | illustrated |
| A10 | 软件与资源 | 附实现入口 | double-cox |

### 引言如何展开

先把常用半参数模型放回整个生存建模工具中，下一段再对照参数模型。适用于要解释扩展来自哪里。

| 段落 | 句序 | 与前段的衔接 | 段内逻辑 |
|---|---|---|---|
| P1 | I1–I3 | 建立背景 | 失效时间数据→两类建模工具→常用半参数基准 |
| P2 | I4–I7 | 比较方案 · 何时值得指定基线分布 | 是否知道基线形状→两类模型的取舍 |
| P3 | I8–I11 | 扩展范围 · 怎样处理簇内异质性 | 加入个体或簇间异质性→脆弱性 |
| P4 | I12–I20 | 引出限制 · 比例风险假设仍可能失效 | 比例风险在实际资料中受限→回顾已有修正 |
| P5 | I21–I26 | 回应困难 · 如何让形状随特征改变 | 让协变量同时影响尺度和形状→解释模型名称 |
| P6 | I27–I29 | 具体举例 · 哪些分布能这样解释 | 用具体分布说明参数化及等待时间含义 |
| P7 | I30–I37 | 归纳或导航 · 如何把既有应用发展为完整推断 | 从应用先例转到本文推断、验证和软件 |

[返回论文索引](../README.md)
