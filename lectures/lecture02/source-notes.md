# 第 2 讲 · 给搭建者讲的 LLM：资料说明

核对资料时发现的出入、没有查到的地方，以及页面上由整理时推断或计算出来的内容的来历。这些内容原来在各页末尾，2026-12-03 移到这里，页面上不再显示。

## 一 语言模型

这一节记录核对资料时发现的出入和没有查到的地方。前面各节的结论已经按核对的结果来写。



- 两组示例概率是哪个模型算的。「The class was about agents.」这句话的六个条件概率，和「The class was about」「The class was about to」之后下一个 token 的两张概率表，图上都没有标出是哪个模型算的。讲 temperature 的那张图里「I am tired, I will take a ___」的四组概率，也没有在图片出处的原文 (https://towardsdatascience.com/decoding-the-temperature-parameter-in-llms/)里核对到是哪个模型算的。这些数在正文里只用来演示算法。

## 二 Transformer

这一节记录核对资料时发现的出入和没有查到的地方。前面各节的结论已经按核对的结果来写。



- 大号版英译法的 BLEU。论文的摘要和表 2 写的都是 41.8。论文正文 6.1 节有一句写的是 41.0，并且只说它超过了此前发表的所有单个模型。「2017 年的结果」一节的表和「比 ConvS2S 集成模型高大约 0.5 分」是按 41.8 写的。按 41.0 算，大号版在英译法上低于 ConvS2S 集成模型的 41.29。出处：Vaswani 等，2017 (https://arxiv.org/abs/1706.03762)。

## 三 线性注意力

这一节记录核对资料时发现的出入和没有查到的地方。前面各节的结论已经按核对的结果来写。



- RULER 图上 RWKV 和 Mamba 的成绩。RULER 的论文只在图上画出了这两个模型的成绩，没有给出对应的表格，正文里只有前面引的两句结论。「代价」一节写的 4K 时 RWKV 大约 50%、Mamba 不到 20%，8K 时 RWKV 10% 出头、Mamba 接近 0，都是从图上读出来的近似值。Llama2-7B 在 4K 时的 85.6% 是论文的表里给出的数，它在 8K 时接近 0 也是从图上读的。出处：RULER (https://arxiv.org/abs/2404.06654)。

- Kimi K3 的 24 层标准注意力的计算量。「这 24 层 Gated MLA 的计算量仍然随长度的平方增长」是按标准注意力的计算量随长度的平方增长推出来的。Kimi K3 的技术报告里没有找到直接讲计算量怎样随长度增长的句子。出处：Kimi K3 的技术报告 (https://arxiv.org/abs/2607.24653)。

## 四 训练

这一节记录核对资料时发现的出入和没有查到的地方。前面各节的结论已经按核对的结果来写。



- Marin 的代理训练次数。Marin 的文章开头说做了 1000 多次代理训练，讲热力图时写的是 872 次，两个数的关系文章没有说明。出处：Open Athena，2026 年 9 月 (https://openathena.ai/blog/marin-data-pipeline-overview/#3-learn-the-data-mixture)。

- Flan 的 9.4 是两个平均分相减的差。论文摘要写的是「+9.4% on average」，没有说明是两个分数相减的差还是相对提高。论文正文的表 3 里，5400 亿参数的 PaLM 微调前的平均分是 49.1，微调后是 58.5，相差 9.4，正文也把它叫作绝对提高。所以前面写成高 9.4 分。出处：Chung 等，2022 (https://arxiv.org/abs/2210.11416)。

- 模型每天生成的文字量。「每天生成的 token 以万亿计」是一个粗略的估计，这个估计没有公开的出处，也没有说明统计的是哪些模型。由它算出的「最多几十天」也只是按量级粗算的结果。

## 五 推理

这一节记录核对资料时发现的出入和没有查到的地方。前面各节的结论已经按核对的结果来写。



- 推测解码表里第一行的加速倍数。XSum 摘要、top-p 抽样这一行，用表里的两个耗时相除，14.1 毫秒除以 7.52 毫秒约为 1.88，和论文表 1 写的 1.92 倍略有出入，论文没有说明原因。前面的表照论文写的 1.92 倍列出。出处：Chen 等，2023 (https://arxiv.org/abs/2302.01318)。

- 推测解码的输出和只用大模型时是否逐字相同。「用 greedy 时结果和只用大模型时相同」和「每个 token 被选中的概率相同」都是按算法得出的结论。论文提醒，即使用 greedy，只要有一个 token 因为浮点运算的误差而不同，后面的两段输出就可能相差很远，所以不能指望两种做法的输出逐字相同。论文的说法是，两种做法的输出在浮点运算的误差以内来自同一个分布，并用测试成绩来验证：论文的表 1 里，XSum 上用 greedy 时，只用大模型的 ROUGE-2 分数是 0.157，推测解码是 0.156。ROUGE-2 是衡量摘要质量的分数。出处：Chen 等，2023 (https://arxiv.org/abs/2302.01318)。

## 六 多花算力

这一节记录核对资料时发现的出入和没有查到的地方。前面各节的结论已经按核对的结果来写。



- Agents' Last Exam 的得分怎么算。OpenAI 的发布页只介绍了这个基准测试评估什么，图的纵轴只标着 Score，没有说明算法。这个基准测试自己的论文报告两个指标：各个任务得分的平均值，和拿到满分的任务所占的比例。发布页的图用的是哪一个，没有核对到。出处：OpenAI 的 GPT-6 Sol 和 Luna 发布页 (https://openai.com/index/introducing-gpt-6-sol-and-luna/)；Agents' Last Exam 的论文 (https://arxiv.org/abs/2606.05405)。

- Inkling 的奖励公式。配图上的公式 R(e) = R_task − λ(e) × N_tokens 出自 Raschka 的文章，原话是奖励「很可能大致是这个样子」，并说明 Thinking Machines 没有公开确切的奖励公式和系数。出处：Raschka 的文章 (https://magazine.sebastianraschka.com/p/controlling-reasoning-effort-in-llms)。

- Inkling 公开的两点出自哪篇文章。Raschka 的文章转述这两点时，把来源叫作 Inkling 的技术报告。这两点在 Thinking Machines 的发布文章里能核对到，所以前面写成发布文章。出处：Inkling 的发布文章 (https://thinkingmachines.ai/news/introducing-inkling/)；Raschka 的文章 (https://magazine.sebastianraschka.com/p/controlling-reasoning-effort-in-llms)。

- Kimi K3 的档位名字。配图上写的是 High、Med、Low。技术报告写的是 low、high、max。出处：Kimi K3 的技术报告 (https://arxiv.org/abs/2607.24653)第 4.1 节。

- Kimi K3 的负 1 分规则。配图上写的是「答对得 1 分，答错得 0 分，答错并且超预算得负 1 分」。技术报告的规则是：只要超过预算，就把任务奖励改成负 1。答对得 1、答错得 0 这两个数，没有在技术报告里核对到。出处：Kimi K3 的技术报告 (https://arxiv.org/abs/2607.24653)第 4.1 节。

## 七 结构化输出

这一节记录核对资料时发现的出入和没有查到的地方。前面各节的结论已经按核对的结果来写。



- DSPy 和约束解码怎样配合。「用 prompt 规定格式」一节说两种办法可以叠加。DSPy 和约束解码的库具体怎样配合，没有在文档里核对到。出处：DSPy 文档 (https://dspy.ai/current/getting-started/first-program/)。

- SGLang 的 6.4 倍出自哪里。论文只写了吞吐量最高是对比系统的 6.4 倍，没有写明这个数出自哪一种任务、是和哪一个系统比出来的。出处：Zheng 等，2023 (https://arxiv.org/abs/2312.07104)。

- System One 模型的对比对象和指标。Contrastive Language Models 的项目页面只写了对比的模型叫 Jev，没有介绍它是谁做的、是什么模型。概述里讲成绩和延迟的那句话没有写明表现用的是哪一个指标，也没有写明九分之一的延迟出自哪一类任务。出处：项目页面 (https://contrastive-lm.notion.site/)。
