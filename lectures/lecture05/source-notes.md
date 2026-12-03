# 第 5 讲 · 框架与编排：资料说明

核对资料时发现的出入、没有查到的地方，以及页面上由整理时推断或计算出来的内容的来历。这些内容原来在各页末尾，2026-12-03 移到这里，页面上不再显示。

## 总览

这一节记录核对资料时发现的出入和没有查到的地方。前面各节的结论已经按核对的结果来写。



- 把 agent 当工程来做要有的「五样」。「五样」这个数目是这一页归纳的，配图上没有。配图在第一部分列的是数据、系统、评估三样。第六部分小结的配图说，「搭一个 agent」和「把 agent 当工程来做」的分界在于有没有搭好评估、监控、持久化执行这些东西，配图上的英文在这三项后面带着 etc.，没有把它们列全。持久化执行（durable execution）是第六部分讲的 Temporal 的做法：服务端保存程序的执行进度，进程中断之后可以从中断的地方接着跑。这一页把监控对应到可观测性，把持久化执行对应到可靠的运行，再和第一部分的三样合在一起，写成五样。

## 一 工程化

这一节记录核对资料时发现的出入和没有查到的地方。前面各节的结论已经按核对的结果来写。



- 全部主题的那张图。图里只列主题，不含嘉宾讲座，所以从第 10 个主题起，主题的次序和讲次的编号不再一一对应。

- 三个代码仓库的 star 数。配图上的 star 数是截图时的数，截图的日期配图上没有标出。2026 年 11 月 16 日从 GitHub 的接口重新查了一次，两次的数列在下面的表里。三个仓库在查询的前三天内都有新的提交。

- 招聘截图里的职位数量。配图上两条搜索结果里的职位数量是搜索摘要里的数字，没有逐一核对。在搜索引擎里搜 agent 工程的职位，能看到有的职位把 DSPy、LangGraph 列为必需或优先的技能。



代码仓库 | 配图截图时的 star 数 | 2026 年 11 月 16 日的 star 数 | 


stanfordnlp/dspy (https://github.com/stanfordnlp/dspy) | 3.85 万 | 39,089 | 

langchain-ai/langgraph (https://github.com/langchain-ai/langgraph) | 4.28 万 | 45,024 | 

temporalio/temporal (https://github.com/temporalio/temporal) | 2.35 万 | 24,433 | 




三个代码仓库在两个时间的 star 数：配图截图时，和 2026 年 11 月 16 日重新查询时。

## 二 DSPy

这一节记录核对资料时发现的出入和没有查到的地方。前面各节的结论已经按核对的结果来写。



- DSPy 这个名字的全称。「Declarative Self-improving Python」这个全称出自代码仓库的说明 (https://github.com/stanfordnlp/dspy)，原句是 DSPy stands for Declarative Self-improving Python。论文在 arXiv 上的第一版里没有出现这个全称。

- 论文摘要里的 25% 和 65%。摘要只说比标准的 few-shot prompt「普遍高出 25% 和 65% 以上」，没有写明是哪一项指标，也没有写明是百分点还是相对比例。论文正文的两组评测用的是数学应用题数据集 GSM8K 和多步问答数据集 HotPotQA。出处：论文的摘要和第 1 节 (https://arxiv.org/abs/2310.03714)。

## 三 优化器

这一节记录核对资料时发现的出入和没有查到的地方。前面各节的结论已经按核对的结果来写。



- 《星际迷航》那篇论文用的优化器。论文只说用了 DSPy 的优化器，没有写明是哪一个。出处：The Unreasonable Effectiveness of Eccentric Automatic Prompts (https://arxiv.org/abs/2402.10949)。

## 五 运行框架

这一节记录核对资料时发现的出入和没有查到的地方。前面各节的结论已经按核对的结果来写。



- mini-SWE-agent 的说明和现在的代码有两处出入。仓库的说明写着 agent 的主体类只有大约 100 行 Python，按 2026 年 11 月的代码，这个类大约是 150 行。「每条命令开一个新进程」在说明里写的是用 subprocess.run，现在的代码换成了一个等价的写法，超时时能把子进程一并结束。出处：mini-SWE-agent 的说明 (https://github.com/SWE-agent/mini-swe-agent/blob/main/README.md)。

- OpenClaw 的定时运行和记忆整理改过几次。2026 年 6 月的文档里，表示「没事」的标记还是 HEARTBEAT_OK，到 10 月的文档里已经是 NO_REPLY。2026 年 10 月上旬，定时运行还是一个独立的内置机制，默认间隔是 30 分钟，用 Anthropic 的账号登录时默认间隔是 1 小时。2026 年 10 月 21 日之后，这个独立的机制被取消，换成一个普通的定时任务，要用户明确设置才会创建，默认仍是每 30 分钟一次。记忆整理从 2026 年 7 月底起默认开启，之前要用户自己打开。出处：OpenClaw 文档的 heartbeat (https://docs.openclaw.ai/gateway/heartbeat) 和 dreaming (https://docs.openclaw.ai/concepts/dreaming) 两节。

- OpenClaw 的四条做法各属于哪一类选择。「后两条讲的是记忆，前两条不在那四类里」是这一页拿「运行框架之间差在哪」一节的四类选择逐条对照得出的。配图只列了这四条做法，没有给它们归类。

- HarnessTax 的「高达 5 倍」出现在哪个模型上。文章的正文没有写明这个最大的倍数出现在哪个模型、哪个基准测试上。这一页「换一个运行框架，结果差多少」一节的表只列了四个 Claude 模型在 Terminal-Bench 2.0 上的结果，表里同一个模型花费最高的最多是最低的约 1.6 倍。出处：HarnessTax (https://arena.ai/blog/coding-agents-harness-tax)。

- Claude Haiku 4.5 那一组差值的置信区间。Claude Haiku 4.5 在 Pi 和 Codex 上相差 16.7 个百分点，这个差值的置信区间在文章的正文和图表附带的数据里都没有。数据里给每个 Claude 模型算好区间的只有 Claude Code 和 Pi 这一组比较，Claude Fable 5 的那个差值就属于这一组。

- 差值的置信区间是配对比较的结果。文章的正文只写了单个数的置信区间怎么算，这一页表里「成功率的 95% 置信区间」一列就是这一种。差值的区间取自文章页面里那张交互图表附带的数据，数据和画图的代码都是文章作者放在页面里的。对 Claude Code 和 Pi 这一组比较，数据逐个任务列出了两边各成功几次，并给出按任务配对算好的差值和区间，画图的代码把它标为配对的（paired）。「怎么读这张表」里 Claude Fable 5 的 4.4 个百分点和它的区间就是这样来的。数据里没有算好区间的两两比较，画图的代码改用两个组合各自的区间来近似，并标上「cell means, not paired」。这个标注的意思是按每一格的平均值算、没有配对，一格就是一个模型配一个运行框架的组合。这一页没有用这种近似的区间。配对之后区间为什么变窄，文章没有解释。「怎么读这张表」里「同一个任务上两边的结果往往一起好、一起差」是这一页按这份数据补的解释。Claude Fable 5 的这组比较里，数据把 30 个任务中的 26 个记为两边成功率相同，Claude Code 更高的有 3 个，Pi 更高的有 1 个。出处：HarnessTax (https://arena.ai/blog/coding-agents-harness-tax)。

- Meta-Harness 搜索循环的图里，存回文件系统的是什么。论文这张图的说明，第一步写的是 execution traces，第三步写的是 reasoning traces，图上第三步印的也是 Reasoning Traces。论文正文写的是：每个评估过的运行框架在文件系统里有一个目录，里面是它的源代码、分数和 execution traces。这一页把两处都写成运行记录。出处：Lee 等，2026 (https://arxiv.org/abs/2603.28052)。

- Meta-Harness 数学题实验里的五个模型。论文的摘要和表的说明写的是 five held-out models，字面意思是五个模型都没有在搜索里用过。正文写明，搜索时用 GPT-OSS-20B 这个模型来挑选运行框架，测试时除了它，另外四个模型在搜索时没有用过。这一页按正文来写。出处：Lee 等，2026 (https://arxiv.org/abs/2603.28052)。

## 六 编排与观测

这一节记录核对资料时发现的出入和没有查到的地方。前面各节的结论已经按核对的结果来写。



- METR 表里数值的来历。数值取自 METR 页面附带的数据文件，原始单位是分钟，表里换算成了秒和小时。GPT-2 的数来自旧版的任务集，没有在新版上重测。出处：METR 的时间跨度页面 (https://metr.org/time-horizons/)。

- MLflow 截图上的 0.01 秒。截图取自 Databricks 的一个示例 notebook。那里在调用模型之后只写了一句「可以查看 DSPy 自动记录下来的 trace」，然后放了这张截图，没有解释延迟为什么这么短。出处：DSPy + MLflow 示例 notebook (https://notebooks.databricks.com/devrel/mlflow/2024-11-27-dspy.html)。

- LangSmith 截图上的两个延迟数字。图上 P99 标的是 1.20 秒，P50 标的是 3.20 秒。同一批数据里 P99 不会小于 P50，所以这两个数很可能是示意用的。

## 2026-12-03 补充

- 第四部分说常量 END 的值是字符串 "__end__"。出处是 LangGraph 的源码 libs/langgraph/langgraph/constants.py，原文是 END = sys.intern("__end__") (https://github.com/langchain-ai/langgraph/blob/main/libs/langgraph/langgraph/constants.py)。
