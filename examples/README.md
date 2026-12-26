# 从精读到检查自己的稿件

下面的命令在项目根目录运行。所有检查均可离线完成。

## 读同一篇论文的两种开头

~~~sh
python3 scripts/moves.py J3 --section A
python3 scripts/paragraphs.py J3 --opening --sentences
~~~

[Fei 等的论文](https://doi.org/10.1080/01621459.2021.1957900)提供了一个对照。摘要的 A3–A5 从已有推断的缺口写到构造和原理。引言的 I1–I5 却从肺癌队列写到不同生存分位上的关联。I6 开始讨论模型。试着把 I5 和 I6 连起来读，找出作者为什么选这个模型。

换一篇练习。运行下面的命令，先读 J11 的首段批注，遮住次段。写出你预计下一段还需交代的事实，再与原文核对。

~~~sh
python3 scripts/paragraphs.py J11 --opening
~~~

## 如何审阅一个段落

下面是虚构的设备巡检场景，仅用于写作练习。

> A manufacturer compares component lifetimes across production lines. Inspectors record whether each component is working at scheduled visits. The proposed procedure is more accurate than existing methods.

可以给写作助手以下任务。

> 请定位从研究背景到方法结论之间缺失的依据，保留已知事实。只重写首段最后一句，再说明下段怎样接续。

一种读法是，前两句只交代了比较对象和巡检方式。第三句突然声称精度更高，缺少比较方法、评价指标和证据。可改为下句。

> For components found to have failed after a successful inspection, the records locate failure between the two visits.

下段可沿着这段时间区间引出区间删失模型。若研究比较的是早期失效概率，还需在此明确时间点。不能根据巡检记录本身推出新估计方法更精确。

## 检查 LaTeX 和模拟结果

~~~sh
python3 scripts/check_draft.py examples/fragment.tex --closed
python3 scripts/simcheck.py examples/runs.csv --planned 3
~~~

[演示片段](fragment.tex) 故意省略了 `tab:benchmark` 的定义，并使用需要证据的比较表述。脚本能提示标签和措辞，比较是否成立仍需核对实际结果。自己的论文若只传入个别章节，应去掉 `--closed`。

[人工演示数据](runs.csv) 为每种方法安排三次重复。方法 A 有两个可评估的点估计，Bias 为 0.05，但只有一个可用区间。方法 B 有一次失败。两种方法共同可评价的重复只有一次。覆盖分母、点估计分母和配对分母必须分别说明。这些极小样本无力评价方法优劣。
