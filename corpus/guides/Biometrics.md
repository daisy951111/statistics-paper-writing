# Biometrics

[全部论文](../README.md) · [写作功能表](../roles.tsv) · [逐句数据](../moves.tsv)

A 标记摘要句序，I 标记引言句序。P 是原文自然段，L 是单列清单。表中内容为中文阅读批注，定位词只用于回查原文。

[M1](#m1)　[M2](#m2)　[M3](#m3)　[M5](#m5)　[M6](#m6)　[M7](#m7)　[M8](#m8)　[M9](#m9)

## M1

[Causal effect estimation in survival analysis with high dimensional confounders](https://doi.org/10.1093/biomtc/ujae110)

Jiang et al. (2024) · [期刊正文](https://academic.oup.com/biometrics/article/80/4/ujae110/7821101) · [引言分段依据](https://pmc.ncbi.nlm.nih.gov/articles/PMC11472547/) · 参考组

### 摘要逐句读

| 句序 | 写作功能 | 本句作用 | 定位词 |
|---|---|---|---|
| A1 | 背景 | 高维混杂的来源 | number |
| A2 | 缺口 | 匹配缺有效推断 | high-dimensional |
| A3 | 方法构造 | 引出处理比较目标 | survival |
| A4 | 方法构造 | 构造两类评分 | score |
| A5 | 方法构造 + 定义与条件 | 形成核估计的均值差 | kernel |
| A6 | 理论结果 + 比较与取舍 | 联系匹配并给出渐近性质 | normality |
| A7 | 实证应用 | 回到淋巴瘤资料 | analyzing |

### 引言如何展开

从实际的两组治疗和随访结局出发，让有限事件数与待调整因素的矛盾自然出现。迁移时保留设计约束，省去无关病例数。

| 段落 | 句序 | 与前段的衔接 | 段内逻辑 |
|---|---|---|---|
| P1 | I1–I7 | 建立背景 | 淋巴瘤两种治疗的生存比较→混杂因素和可用事件→估计压力 |
| P2 | I8–I17 | 回顾已有工作 · 事件有限时怎样调整混杂 | 因果比较为何需要可比组→常规匹配遇到维度问题 |
| P3 | I18–I27 | 比较方案 · 高维下直接匹配困难 | 降维和评分各解决哪一步→生存资料的推断仍受限 |
| P4 | I28–I40 | 回应困难 · 需要兼顾降维和生存推断 | 构造充分方向与匹配→生存对比量→条件与贡献 |

[返回论文索引](../README.md)

## M2

[Discrete-time competing-risks regression with or without penalization](https://doi.org/10.1093/biomtc/ujaf040)

Meir & Gorfine (2025) · [预印本 · 2303.01186v3](https://arxiv.org/pdf/2303.01186v3) · [引言分段依据](https://arxiv.org/html/2303.01186v3) · 参考组

### 摘要逐句读

| 句序 | 写作功能 | 本句作用 | 定位词 |
|---|---|---|---|
| A1 | 背景 | 引入生存分析 | incorporates |
| A2 | 已有工作 | 指出软件默认连续时间 | analyzing |
| A3 | 缺口 + 说明例子 | 说明离散时间情形 | discrete |
| A4 | 方法构造 | 提出估计程序 | discrete-time |
| A5 | 比较与取舍 | 概括实际收益 | integration |
| A6 | 数值研究 | 数值对照 | comprehensive |
| A7 | 实证应用 | 展示应用 | hospitalized |
| A8 | 软件与资源 | 给出软件 | applying |

### 引言如何展开

让记录时间的精度先改变统计表示，再在下一段加入多种结局。无需在开头同时解释所有障碍。

| 段落 | 句序 | 与前段的衔接 | 段内逻辑 |
|---|---|---|---|
| P1 | I1–I6 | 建立背景 | 连续时间惯例→访视或按月登记使时间离散→实际例子 |
| P2 | I7–I12 | 扩展范围 · 时间离散之外还有不同结局 | 加入竞争事件→照搬连续时间处理可能影响估计与覆盖 |
| P3 | I13–I20 | 具体举例 · 用住院时间呈现两者并存 | 住院时长研究→说明离散天数和事件类型 |
| P4 | I21–I31 | 回顾已有工作 · 如何给离散记录建模 | 回顾离散回归的不同表示→比较参数解释 |
| P5 | I32–I36 | 区分概念 · 能否分别拟合每种结局 | 分原因估计何时有问题→已有似然和扩展 |
| P6 | I37–I40 | 引出限制 · 联合估计随原因数变难 | 多种事件与协变量相乘→联合计算负担 |
| P7 | I41–I44 | 回应困难 · 哪些运算可以拆开 | 拆分估计→让筛选进入离散时间分析 |
| P8 | I45–I51 | 给出证据 · 为什么仍需保留离散结构 | 预回应连续近似是否足够→用数值对照说明后果 |

[返回论文索引](../README.md)

## M3

[Multiple tests for restricted mean time lost with competing risks data](https://doi.org/10.1093/biomtc/ujaf086)

Munko, Dobler & Ditzhaus (2025) · [期刊正文](https://academic.oup.com/biometrics/article-pdf/81/3/ujaf086/63892436/ujaf086.pdf) · [引言分段依据](https://academic.oup.com/biometrics/article/81/3/ujaf086/8219136) · 参考组

### 摘要逐句读

| 句序 | 写作功能 | 本句作用 | 定位词 |
|---|---|---|---|
| A1 | 背景 | 提出可解释性需求 | desirable |
| A2 | 已有工作 | 引出限制平均损失时间 | candidate |
| A3 | 定义与条件 | 用曲线面积解释目标 | cumulative |
| A4 | 方法构造 + 缺口 | 扩展组别与事件数 | types |
| A5 | 比较与取舍 | 放宽连续性条件 | restrictive |
| A6 | 解释与边界 + 说明例子 | 解释为何能处理并列 | practical |
| A7 | 方法构造 | 构造小样本置换法 | comparisons |
| A8 | 方法构造 | 推广到多重比较 | comparisons |
| A9 | 关键原理 | 利用检验间依赖 | incorporate |
| A10 | 数值研究 + 实证应用 | 模拟和病例展示 | transplantation |

### 引言如何展开

从易解释的时间尺度出发，借曲线面积完成生存时间到损失时间的转换，最后指出为什么要分原因。

| 段落 | 句序 | 与前段的衔接 | 段内逻辑 |
|---|---|---|---|
| P1 | I1–I7 | 建立背景 | 风险比解释受限→限制平均生存时间与损失时间互补→按原因分解 |
| P2 | I8–I15 | 引出限制 · 分原因的损失时间如何比较 | 既有检验的分布前提及小样本限制→全局检验任务 |
| P3 | I16–I22 | 扩展范围 · 全局差异未定位具体对比 | 总体拒绝后仍需定位差异→联合处理多重对比 |
| P4 | I23–I32 | 归纳或导航 · 两类检验的证据分工 | 按全局检验、后续比较、验证及软件组织 |

[返回论文索引](../README.md)

## M5

[Causal inference for time-to-event data with a cured subpopulation](https://doi.org/10.1093/biomtc/ujae028)

Wang et al. (2024) · [期刊正文](https://doi.org/10.1093/biomtc/ujae028) · [引言分段依据](https://academic.oup.com/biometrics/article-pdf/80/2/ujae028/57415518/ujae028.pdf) · 参考组

### 摘要逐句读

| 句序 | 写作功能 | 本句作用 | 定位词 |
|---|---|---|---|
| A1 | 背景 | 从治愈人群出发 | experience |
| A2 | 缺口 | 删失掩盖治愈状态 | challenging |
| A3 | 已有工作 + 缺口 | 现有模型欠缺因果含义 | interpretations |
| A4 | 方法构造 + 定义与条件 | 提出分层效应 | difference |
| A5 | 解释与边界 | 解释目标人群 | always-uncured |
| A6 | 理论结果 + 定义与条件 | 陈述识别条件 | identifiability |
| A7 | 方法构造 | 引入估计路径 | mixture |
| A8 | 实证应用 | 应用于移植研究 | transplantation |
| A9 | 解释与边界 | 交代决策意义 | insightful |

### 引言如何展开

用长期不发生事件的人群检验常见假设的合理性。先解释为何要改变模型，第三段再追问因果解释。

| 段落 | 句序 | 与前段的衔接 | 段内逻辑 |
|---|---|---|---|
| P1 | I1–I4 | 建立背景 | 传统生存模型的远期假设→存在治愈人群→跨领域用途 |
| P2 | I5–I10 | 接续展开 · 治愈人群如何进入模型 | 典型混合模型分成两个过程→回顾估计与识别 |
| P3 | I11–I18 | 引出限制 · 这些参数能否回答因果问题 | 关联参数难回答因果比较→删失又掩盖治愈状态 |
| P4 | I19–I23 | 比较方案 · 已有因果目标比较了谁 | 现有因果方案比较的人群→明确其效果的含义 |
| P5 | I24–I32 | 回应困难 · 如何使比较落在同一人群 | 引入主分层→审视单调性等限制→放宽比较条件 |
| P6 | I33–I40 | 接续展开 · 更灵活的假设如何形成估计目标 | 定义两类因果目标→说明识别、估计与实际用途 |
| P7 | I41–I47 | 归纳或导航 · 从识别到应用的顺序 | 由目标人群到敏感性分析及移植实例 |

分段说明　跨页比较接回第 4 段。

[返回论文索引](../README.md)

## M6

[Principal stratification analysis of noncompliance with time-to-event outcomes](https://doi.org/10.1093/biomtc/ujad016)

Liu, Wruck & Li (2024) · [期刊正文](https://academic.oup.com/biometrics/article-pdf/80/1/ujad016/56450653/ujad016.pdf) · [引言分段依据](https://academic.oup.com/biometrics/article/80/1/ujad016/7589563) · 参考组

### 摘要逐句读

| 句序 | 写作功能 | 本句作用 | 定位词 |
|---|---|---|---|
| A1 | 背景 | 引入随机化后事件 | events |
| A2 | 已有工作 | 主分层已有用途 | stratification |
| A3 | 缺口 | 生存结局工具不足 | stratification |
| A4 | 研究目标 | 聚焦不依从 | noncompliance |
| A5 | 定义与条件 + 理论结果 | 界定目标并交代识别 | stratification |
| A6 | 方法构造 | 引入混合模型 | mixture |
| A7 | 软件与资源 | 说明后验计算 | programming |
| A8 | 理论结果 | 交代解析或数值求值 | analytical |
| A9 | 实证应用 | 回到试验 | aspirin |
| A10 | 软件与资源 | 给出软件包 | package |

### 引言如何展开

先给出随机试验理想的比较，再引入随机化后的不依从，落到常用分析回答的不同问题。

| 段落 | 句序 | 与前段的衔接 | 段内逻辑 |
|---|---|---|---|
| P1 | I1–I6 | 建立背景 | 随机试验→干预后事件→意向治疗与按实际治疗分析的区别 |
| P2 | I7–I12 | 回顾已有工作 · 不依从时效应应对谁定义 | 工具变量识别特定人群效应→转向主分层 |
| P3 | I13–I21 | 引出限制 · 识别思路落地还有障碍 | 主分层的应用需求→生存结局与实施障碍 |
| P4 | I22–I34 | 回应困难 · 选定生存结局的不依从情形 | 限定不依从情境→整合目标、模型、软件、模拟和实例 |

[返回论文索引](../README.md)

## M7

[An efficient joint model for high dimensional longitudinal and survival data via generic association features](https://doi.org/10.1093/biomtc/ujae149)

Nguyen et al. (2024) · [预印本 · 2309.03714v2](https://arxiv.org/pdf/2309.03714v2) · [引言分段依据](https://arxiv.org/html/2309.03714v2) · 参考组

### 摘要逐句读

| 句序 | 写作功能 | 本句作用 | 定位词 |
|---|---|---|---|
| A1 | 方法构造 | 直接命名预测法 | longitudinal |
| A2 | 已有工作 | 并列联合模型两条路径 | joint |
| A3 | 方法构造 | 解释组合思路 | automatically |
| A4 | 方法构造 | 给出估计算法 | implementation |
| A5 | 数值研究 + 实证应用 | 说明评估来源 | demonstrated |
| A6 | 数值研究 + 比较与取舍 | 比较精度和速度 | state-of-the-art |
| A7 | 解释与边界 | 指出特征解释用途 | automatically |

### 引言如何展开

从病历中反复出现的测量解释预测何以需要更新。联合建模是前面两个信息来源合流的结果。

| 段落 | 句序 | 与前段的衔接 | 段内逻辑 |
|---|---|---|---|
| P1 | I1–I5 | 建立背景 | 医疗记录不断积累→动态预测→连接纵向轨迹与生存结局 |
| P2 | I6–I10 | 接续展开 · 为什么联合使用两类信息 | 展开联合建模→与按预测时点另行训练的做法比较 |
| P3 | I11–I15 | 缩小范围 · 两个过程靠什么相连 | 两个过程怎样关联→图示两类选择 |
| P4 | I16–I18 | 引出限制 · 纵向指标太多时的开销 | 多个纵向指标→高维计算瓶颈 |
| P5 | I19–I24 | 回应困难 · 怎样让关联结构易于计算 | 用通用特征连接过程→相应的拟合步骤 |
| P6 | I25–I26 | 扩展范围 · 进一步筛选纵向指标 | 增加稀疏性→区别既有预测设定 |
| P7 | I27 | 归纳或导航 · 把各项设计带回患者监测 | 用患者监测概括高维预测的用途 |
| P8 | I28–I34 | 归纳或导航 · 怎样复用和核对 | 章节安排→数据比较与软件入口 |

[返回论文索引](../README.md)

## M8

[Nonparametric predictive model for sparse and irregular longitudinal data](https://doi.org/10.1093/biomtc/ujad023)

Wang et al. (2024) · [期刊正文](https://academic.oup.com/biometrics/article-pdf/80/1/ujad023/56700255/ujad023.pdf) · [引言分段依据](https://academic.oup.com/biometrics/article/80/1/ujad023/7610190) · 参考组

### 摘要逐句读

| 句序 | 写作功能 | 本句作用 | 定位词 |
|---|---|---|---|
| A1 | 方法构造 | 明确不规则数据的预测目标 | irregularly |
| A2 | 关键原理 | 用轨迹相似解释核权重 | trajectories |
| A3 | 关键原理 | 引入乘法结构 | multiplicative |
| A4 | 解释与边界 | 说明降维与选择作用 | significance |
| A5 | 理论结果 | 交代渐近分析 | investigated |
| A6 | 数值研究 + 实证应用 | 模拟和队列应用 | flexibility |

### 引言如何展开

先把历史轨迹与未来结局放在不同时间窗。该文较早引入公式，应用稿可只借时间顺序，把公式留给方法节。

| 段落 | 句序 | 与前段的衔接 | 段内逻辑 |
|---|---|---|---|
| P1 | I1–I5 | 建立背景 | 纵向重复观测→划分时间窗→用早期轨迹定义预测目标 |
| P2 | I6–I9 | 具体举例 · 未来结局可以是什么类型 | 举离散和连续结局→说明不同类型预测量 |
| P3 | I10–I17 | 回顾已有工作 · 这种轨迹已有何种预测方式 | 函数型预测的既有途径→复杂度与拟合困难 |
| P4 | I18–I21 | 回应困难 · 如何直接利用轨迹相似性 | 抓住相似个体的未来轨迹→核加权思想 |
| P5 | I22–I27 | 接续展开 · 多个相似度带来维数困难 | 乘法结构与变换减少维度压力→推断和实现 |

分段说明　以网页中公式后的解释另列一段，PDF 版面可能不同。

[返回论文索引](../README.md)

## M9

[Sensitivity analysis for studies transporting prediction models](https://doi.org/10.1093/biomtc/ujae129)

Steingrimsson et al. (2024) · [预印本 · 2306.08084v1](https://arxiv.org/pdf/2306.08084v1) · [引言分段依据](https://arxiv.org/html/2306.08084v1) · 练习组

### 摘要逐句读

| 句序 | 写作功能 | 本句作用 | 定位词 |
|---|---|---|---|
| A1 | 研究目标 | 界定目标人群的模型表现 | population |
| A2 | 定义与条件 | 缺结局时依赖条件 | population |
| A3 | 缺口 | 指出假设的不确定性 | controversial |
| A4 | 解释与边界 | 引出敏感性分析 | sensitivity |
| A5 | 方法构造 | 给出指数倾斜路径 | independence |
| A6 | 理论结果 + 方法构造 | 连接识别与估计 | ischemic |

### 引言如何展开

从使用模型的人真正关心谁写起。用便利样本与目标人群的反差建立背景，避免先列方法。

| 段落 | 句序 | 与前段的衔接 | 段内逻辑 |
|---|---|---|---|
| P1 | I1–I3 | 建立背景 | 模型准备服务的人群→可得验证样本来源→表现未必能迁移 |
| P2 | I4–I6 | 引出限制 · 何时可以迁移表现 | 迁移需要额外条件→说明争议来自何处 |
| P3 | I7–I10 | 比较方案 · 如何检查迁移假设 | 对照既有敏感性分析→区分预测表现与其他目标 |
| P4 | I11–I15 | 回应困难 · 目标人群表现的敏感性分析 | 给出敏感性分析范围、识别和心脏病应用 |

[返回论文索引](../README.md)
