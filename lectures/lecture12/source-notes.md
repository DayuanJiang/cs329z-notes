# 第 12 讲 · 数据的挑选和质量：资料说明

核对资料时发现的出入、没有查到的地方，以及页面上由整理时推断或计算出来的内容的来历。这些内容原来在各页末尾，2026-12-03 移到这里，页面上不再显示。

## 一 为什么要挑

这一节记录核对资料时发现的出入和没有查到的地方。前面各节的结论已经按核对的结果来写。



- CWM 去重之前的轨迹条数。论文给的 300 万条是去掉近似重复之后剩下的数。去重之前一共生成了多少条，论文里没有找到。出处：CWM 的论文 (https://arxiv.org/abs/2510.02387)的第 2.3 节。

- 挑任务那一组用的是哪个模型。按回答的长度挑任务时用来解答任务的模型，论文在表 5 里写的是 GPT-5，在后面的第 4 节里写的是 gpt-5-nano，两处不一致。出处：Raoof 等，2026 (https://arxiv.org/abs/2606.24855)的表 5 和第 4 节。

- 论文说的「最多差 30 个百分点」。论文正文的原话是 up to 30 pp on SWE-Bench Verified-100，并注明比的是完整排名里的第 1 名和第 95 名。按论文附录的表 12 和表 13，这两种来源在这 100 题上的准确率是 32.33% 和 0.00%，是 95 种来源里最高和最低的两个，相差 32.33 个百分点，比正文写的 30 略多，论文没有解释。出处：Raoof 等，2026 (https://arxiv.org/abs/2606.24855)的第 3.1 节和附录 A.1。

## 二 任务对不对

这一节记录核对资料时发现的出入和没有查到的地方。前面各节的结论已经按核对的结果来写。



- GPT-4o 在原来的 SWE-bench 上的 16%。这个数是在 SWE-bench 用来评测的全部任务上测的，还是在其中一部分上测的，原文没有写明。出处：OpenAI，Introducing SWE-bench Verified (https://openai.com/index/introducing-swe-bench-verified/)。

- 「测试太窄」和「测试太宽」的解释。2024 年的标注标准里只有 3 档的那一句，没有展开这两个词。这一页的解释用的是 OpenAI 2026 年那篇文章的定义，那里把强制要求某种特定实现的测试叫 narrow test cases，把查了问题描述里没有要求的功能的测试叫 wide test cases。出处：OpenAI，2026 年 2 月 (https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified/)。

- o3 不能稳定做对的 138 道题。文章的原话是 did not consistently solve over 64 independent runs，没有写明 64 遍里做对多少遍以下算不能稳定做对。出处同上一条。

- APIGen 每一层筛掉的条数。Mixtral-8x7B 那一行的四个数加起来是 39,000，比 40,000 少 1,000，论文没有解释。出处：Liu 等，2024 (https://arxiv.org/abs/2406.18518)的表 1。

- APIGen 把筛掉的数据加回去之后下降的幅度。4.06、5.94、9.59 和 12.17 这四个数是从论文的图 5 上读出来的，论文正文没有给。按图里柱子的排列，每个数是相对于它左边那根柱子的下降，所以这一页把第二个数写成在第一次下降之后又降的幅度。图上没有标出下降之前和之后的总准确率。出处：Liu 等，2024 (https://arxiv.org/abs/2406.18518)的图 5。

- CodeMidas 每一步之后留下的任务数。六个数只出现在论文的图 1 里。哪个数对应哪一步，是按图里的连线读出来的，论文正文没有逐步列出。出处：Ye 等，2026 (https://arxiv.org/abs/2609.22068)的图 1。

- CodeMidas 按尝试结果筛选的细节。这一步里每个任务做几次、用的是哪个模型，论文里没有写明，只说是一个前沿模型做若干次。出处：Ye 等，2026 (https://arxiv.org/abs/2609.22068)的第 3.4 节。

## 三 任务难不难

这一节记录核对资料时发现的出入和没有查到的地方。前面各节的结论已经按核对的结果来写。



- DAPO 那张图纵轴的标注。图上纵轴写的是 avg@32 = 100%，论文的图注写的是准确率为 1 的题的比例，而训练时每道题采样 16 个回答。32 和 16 这两处写法的关系，论文没有解释。出处：Yu 等，2025 (https://arxiv.org/abs/2503.14476)的图 3(b)。

- DAPO 动态采样那张图的设置。论文的图注只说两次训练用的是 baseline setting，没有说明它包含哪几项改进。图上没用动态采样的那次训练最高到 43% 左右，和表 1 里加完其他四步、还没加动态采样的那一行的 42% 接近，比原始的 GRPO 算法的 30% 高得多。baseline setting 是否已经包含其他几项改进，论文没有说明，所以图和表不能逐个对照。出处：Yu 等，2025 (https://arxiv.org/abs/2503.14476)的图 6 和表 1。

- DAPO 处理超长回答的两步怎样一起生效。论文的表 1 把这两步写成先后叠加的两行。加上按长度扣分之后，被截断的回答是否仍然不计入损失，论文没有说明。出处：Yu 等，2025 (https://arxiv.org/abs/2503.14476)的第 3.4 节和表 1。

- LEGO-RL 验证器的缺陷占 2.5%。这个比例是基于多少个任务算出来的，论文里没有写明。出处：Du 等，2026 (https://arxiv.org/abs/2608.17393)的第 4.3 节。

- LEGO-RL 难度筛选留下的任务数。论文说 unscreened pool 里 72.7% 的任务一遍都没做对，13.4% 四遍全对。这一页把 unscreened pool 当作难度筛选之前的那 21,681 个任务，论文没有明说两者是同一批。按这两个比例，有对有错的任务应占 13.9%，而 2,699 除以 21,681 是 12.4%。两个数略有出入，论文没有解释，所以 2,699 不能直接用这两个比例推出来。出处同上。

- Claude Code 下不产生更新的任务合计占多少。论文正文给了 OpenHands SDK 和 OpenCode 下的合计，Claude Code 下的合计没有找到。出处：Du 等，2026 (https://arxiv.org/abs/2608.17393)的第 4.3 节和图 5。

- CWM 在强化学习阶段怎样按难度筛任务。训练之前的做法出自论文的第 5.3.1 节，原句是：We estimate the difficulty of each instance using the pass@1 score from CWM SFT, calculated over at least 32 samples. Instances with a pass@1 above 95% are filtered out as easy, while those with a non-zero pass@1 are included in the primary dataset. Instances with a 0% pass@1 are placed in a secondary dataset that is sampled less frequently at the beginning. To make these hard problems solvable, we augment their prompts by adding the hidden test as a hint. This augmentation increases the pass@1 rate from 0% to approximately 30%. Later in training, we remove hints from hard instances so the model learns to solve them from scratch. 强化学习第二阶段的做法出自第 5.4 节讲 Stage 2 的那一段，其中去掉提示和按解决率筛选的两句是：We further remove hints from the challenging SWE subset and oversample it in a 4 : 1 ratio when plugins are used, and reverse this ratio when plugins are disabled. Competitive programming and SWE datasources are filtered to include instances with a solve rate in [0.1, 0.7] only. 前一句写明去掉提示是在第二阶段，和第 5.3.1 节说的 later in training 对得上。这个解决率由谁做几遍量出来，论文没有写明。同一段接下来说，软件工程任务按解决率从 0 到 0.7 每 0.1 分成一组，越难的组抽得越多，这里的下限写的是 0，和前一句的 0.1 不一致。出处：CWM 的论文 (https://arxiv.org/abs/2510.02387)的第 5.3.1 节和第 5.4 节。

- WebRL 用哪些没做成的任务出新题。论文的引言写的是上一轮没做成的任务。附录里的算法 1 把每一轮没做成的任务累积在一起，附录 D 也写的是前面各轮没做成的任务。这里按算法写成前面几轮。出处：Qi 等，2025 (https://arxiv.org/abs/2411.02337)的第 1 节、附录 B 和附录 D。

## 五 失败的轨迹

这一节记录核对资料时发现的出入和没有查到的地方。前面各节的结论已经按核对的结果来写。



- NAT 论文的三个版本。arXiv 上的标题是《Learning From Failure: Integrating Negative Examples when Fine-tuning Large Language Models as Agents》，2024 年 2 月发布第 1 版，4 月发布第 2 版。NAACL 2025 的正式版改名为《NAT: Enhancing Agent Tuning with Negative Samples》，摘要和主要的表都重写过。NAT 一节的两张配图来自第 1 版，表里的数来自第 2 版。

- NAT 论文里比较标记写法的实验。五种写法的平均准确率出自论文的表 7：「正确、错误」是 63.55，两个词对调是 63.33，「好、坏」是 63.91，「A、B」是 63.15，两串随机的字符是 64.04。表和正文都没有写明这组实验用的模型大小和轨迹条数。出处：Wang 等，2024 (https://arxiv.org/abs/2402.11651)（arXiv 第 2 版）的第 5.4 节和表 7。

- NAT 论文里出错的动作怎么算。论文对这个指标只有一句说明：错误地调用工具的情况所占的百分比（the percent of incorrectly calling a tool）。分母是全部工具调用还是全部题目，怎样判定一次调用出错，论文都没有写明。所以前面例子里那种算式写错、计算器照常算出结果的调用是否计入，这里不能确定。出处：Wang 等，2024 (https://arxiv.org/abs/2402.11651)（arXiv 第 2 版）的第 5.3 节。

- EEF 论文里训练任务的个数。论文的表 1 只给了专家轨迹的条数，11,338 条里 4,106 条成功。训练任务有多少个、每个任务有几条专家轨迹，论文没有写明。出处：Lan 等，2025 (https://arxiv.org/abs/2504.13145)的表 1 和第 3.1 节。

- EEF 的第 2 到第 5 步重复几轮。论文几处的写法对不上。实验设置里写默认的参数是 I = 4，I 是微调的轮数。算法 1 里探索和训练的循环从 1 做到 I 减 1。表 2 的说明写 FT Iter 一栏是总的轮数 I，EEF 和 RFT 的几行填的是 3。所以前面只写「要重复做几轮」。出处：Lan 等，2025 (https://arxiv.org/abs/2504.13145)的算法 1、第 4.1 节和表 2。

- EEF 论文里的胜率。论文没有用文字定义胜率。它把胜率和平均奖励分成两列报告，把奖励为 1 的轨迹算作成功，所以这里把胜率理解成拿到满分奖励的测试任务占的比例。测试任务有多少个，论文正文里没有找到。出处：Lan 等，2025 (https://arxiv.org/abs/2504.13145)的表 3 和第 4.1 节。

## 六 多还是好

这一节记录核对资料时发现的出入和没有查到的地方。前面各节的结论已经按核对的结果来写。



- LIMI 论文里的「53.7 个百分点」。摘要写的是提高 53.7%，这是相对的比例。论文正文有一处把它写成了「53.7 个百分点」，和摘要不一致。两个分数的差是 25.7 个百分点。

- LIMI 论文里不用命令行工具时的平均分。不用命令行工具时，论文在七项其他的评测上给用 LIMI 的数据微调的 GLM-4.5 的平均分是 50.0%。按论文表里的七列重新算，这个模型的平均是 49.7%。

- AgencyBench 的版本和指标。LIMI 用的是第 1 版。后来发表的 AgencyBench 论文是第 2 版，有 138 个任务，指标也换了，所以 73.5% 不能和那篇论文里的分数比。第 1 版的第三个指标按定义是一个轮数，论文没有说明它怎样换算成 0 到 100 的分数。用 LIMI 的数据微调的 GLM-4.5 在三个指标上依次是 71.7、74.6 和 74.2，三个数取平均是 73.5。评测时的一轮，论文只说是 interaction round，每个任务最多 3 轮，没有说明一轮里人和模型怎样往来。

- Orchard 论文说的「大部分」。论文的原话是 even a small dose of high-quality SFT trajectories provides most of the structural lift over the base，没有写明 most 是和哪个数比。「约占其中一半」是这一页按论文的两个数算的：64.3 减 22.0 是 42.3，22 除以 42.3 约是 52%。这个比例论文里没有。出处：Peng 等，2026 (https://arxiv.org/abs/2605.15040)的第 3 版，第 3.6 节、第 3.8 节和表 8。

- Orchard 那张表的编号。条数和挑法的那张表在论文第 3 版里是表 10，在前两版里是表 9，数字相同。

- The Verification Horizon 表 10 的得分。表里的得分是在哪个基准测试上测的、单位是什么，论文里没有写明。从上下文看，很可能是 NL2Repo。NL2Repo 是一个基准测试，里面是要做很多步才能完成的代码生成任务，论文用它来检验评审 agent。评审筛过的条数，论文正文写的是 9,294，表里写的是 9,139。

- SWE-smith 最少的那一组有几个仓库。论文正文写的是 4 个，图的横轴标的是 5，两处不一致。这里按正文写。
