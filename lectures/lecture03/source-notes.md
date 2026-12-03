# 第 3 讲 · 检索增强生成（RAG）：资料说明

核对资料时发现的出入、没有查到的地方，以及页面上由整理时推断或计算出来的内容的来历。这些内容原来在各页末尾，2026-12-03 移到这里，页面上不再显示。

## 一 为什么检索

这一节记录核对资料时发现的出入和没有查到的地方。前面各节的结论已经按核对的结果来写。



- 成绩表里 DPR 一行各列用的是哪种检索。这是对照 DPR 论文的表 4 得出的。那张表按训练数据分成两组：只用单个数据集训练，和把多个数据集放在一起训练。每一组里都有只用 DPR 检索和 BM25 加 DPR 混合检索两行。Natural Questions 一列的 41.5 和只用 DPR 检索的成绩相同，两组里都是这个数。TriviaQA、WebQuestions、CuratedTrec 三列的 57.9、41.1、50.6 和多个数据集放在一起训练那一组里 BM25 加 DPR 一行的数相同。出处：Lewis 等，2020 (https://arxiv.org/abs/2005.11401)，表 1；Karpukhin 等，2020 (https://arxiv.org/abs/2004.04906)，表 4。

- RAG 的 6.26 亿个参数是怎么数出来的。论文附录是这样数的：DPR 的查询编码器和文档编码器各 1.1 亿个参数，BART-large 有 4.06 亿个，合计 6.26 亿个。论文正文把 BART-large 写成 4 亿参数，是取整的说法。文档编码器在 RAG 的训练里固定不动，论文仍把它算在可训练的参数里，并拿 6.26 亿这个数和 T5-11B 的 110 亿个可训练的参数比较。出处：Lewis 等，2020 (https://arxiv.org/abs/2005.11401)，附录。

- 成绩表里 REALM 一行的三个数来自两个版本。CuratedTrec 一列的 46.8 来自用维基百科预训练的版本，Natural Questions 和 WebQuestions 两列的数来自用新闻语料预训练的版本。

- 「后来的三种形态」一节里「融合」的解释。Gao 等人的综述只在介绍模块化 RAG 的新模块时说明了融合。那里它指一种叫 RAG-Fusion 的做法：把一个查询扩展成几个不同角度的查询，分别检索，再把几份结果重新排序。配图里进阶 RAG 检索之后的那一格也写着融合，综述的正文没有另外解释这一格。出处：Gao 等，2024 (https://arxiv.org/abs/2312.10997)。

## 二 切块

这一节记录核对资料时发现的出入和没有查到的地方。前面各节的结论已经按核对的结果来写。



- 效果表里「相对降低」一列的来历。35%、49%、67% 是原文给的数。约 12% 是按配图上的 5.7% 和 5.0% 算出来的，原文没有写。出处：Anthropic，2024 (https://www.anthropic.com/engineering/contextual-retrieval)。

- 重叠的百分比按什么算。Databricks 社区的切块指南只写了重叠 10% 到 20%，没有写明百分比是相对什么算的。指南的三个代码示例里，块长 1,000 个字符时重叠 200 个字符，块长 500 个字符时重叠 100 个字符，块长 100 个字符时重叠 15 个字符，重叠的长度是块长的 15% 到 20%。这一页按块的长度来写。出处：Databricks 社区的切块指南 (https://community.databricks.com/t5/technical-blog/the-ultimate-guide-to-chunking-strategies-for-rag-applications/ba-p/113089)。

- Anthropic 的测试里每个查询有几块相关的内容。文章附录里的例子，每个查询都只标了一块应该被找回来的内容。是否所有查询都是这样，原文没有写明。所以检索失败率和 Failed@k 在这组测试里是否完全相等，无法确认。

- 块很小时 late chunking 高出多少。「将近 30 个百分点」是按柱状图上柱子的高度估出来的。每块 8 个 token 时，SummScreenFD 上通常的切块约 64%，late chunking 约 91%。QMSum 上两者约 33% 和 61%。出处：Günther 等，2024 (https://arxiv.org/abs/2409.04701)，图 4。

- WikiMultiHopQA 上两种做法差多少。下面的数是从配图上按柱子的高度估读的，论文正文没有给出。每块 8 个 token 时，通常的切块约 90%，late chunking 约 97%。每块 16 个 token 时，两者约 88% 和 96%。这两种块大小上两者差得最多。块更大时，两者的差距在 1 到 4 个百分点之间。各种块大小上，通常的切块都在 85% 以上，late chunking 都比它高。这个数据集在论文的图 4 和配图上写作 WikiMultiHopQA，在论文的图 3 上写作 2WikiMultiHopQA。出处：Günther 等，2024 (https://arxiv.org/abs/2409.04701)，图 3 和图 4。

- late chunking 的论文用的三个向量模型。三个模型是 jina-embeddings-v2-small、jina-embeddings-v3 和 nomic-embed-text-v1。论文只写了第一个一次最多能读 8,192 个 token，另外两个能读多长，论文正文没有写出数字。出处：Günther 等，2024 (https://arxiv.org/abs/2409.04701)，第 3 节和第 4.1 节。

- 论文测的重叠占一块的多少。约 6% 是按论文的数算出来的：重叠 16 个 token，每块 256 个 token，16 除以 256 是 6.25%。出处：Günther 等，2024 (https://arxiv.org/abs/2409.04701)，附录 A.2。

- 交给语言模型多少块的对比在哪里。Anthropic 的文章正文只写了 20 块在 5 块、10 块、20 块三种里效果最好，对比的数放在附录里。附录里有三页结果，标题分别是 1 minus recall @ 20 results、1 minus recall @ 10 results、1 minus recall @ 5 results，另有一页的标题是 NDCG Results。出处：Anthropic，2024 (https://www.anthropic.com/engineering/contextual-retrieval)，附录二。

- 两处「页」的换算不一样。Anthropic 的文章把 20 万个 token 说成大约 500 页，合每页约 400 个 token。Late chunking 的论文把 8,192 个 token 说成大约十页普通的文字，合每页约 800 个 token。两个页数都是原文的粗略说法，各自的一页有多大，原文没有写明，每页的 token 数是按原文的数相除得到的。出处：Anthropic，2024 (https://www.anthropic.com/engineering/contextual-retrieval)；Günther 等，2024 (https://arxiv.org/abs/2409.04701)。

## 三 索引结构

这一节记录核对资料时发现的出入和没有查到的地方。前面各节的结论已经按核对的结果来写。



- RAPTOR 的摘要占所概括内容的 28% 是怎么来的。论文附录的原话是，摘要的长度和它的全部子节点长度之和的比例，在所有数据集上平均是 0.28。同一处还给了三个平均数：摘要约 131 个 token，每个子节点约 86 个 token，每个父节点有 6.7 个子节点。拿这三个平均数相除，131 除以 6.7 乘 86 的积，得到约 23%，和 28% 不相等。论文没有说明 28% 具体是怎么平均的。出处：Sarthi 等，2024 (https://arxiv.org/abs/2401.18059)，附录。

- DPR 建 HNSW 索引的三个数对应哪三个参数。DPR 论文的脚注写的是向量搜索库 FAISS 的设置：每个点存 512 个邻居，建图时的搜索深度是 200，查询时的搜索深度是 128。DPR 公开的代码把这三个数依次传给 FAISS 的 HNSW 索引的 M、efConstruction 和 efSearch，efSearch 就是这一页说的 ef。出处：Karpukhin 等，2020 (https://arxiv.org/abs/2004.04906)，第 5.4 节的脚注；DPR 的代码 (https://github.com/facebookresearch/DPR/blob/main/dpr/indexer/faiss_indexers.py)；FAISS 的文档 (https://github.com/facebookresearch/faiss/wiki/Faiss-indexes)。

## 五 重排

这一节记录核对资料时发现的出入和没有查到的地方。前面各节的结论已经按核对的结果来写。



- DPR 的查询速度。DPR 论文里没有找到单次查询要多少毫秒的数，所以对比表里 DPR 一行写的是吞吐量。论文报告的是：用 HNSW 索引（一种近似搜索的索引，见第三部分 (structure.html#hnsw)），在一台服务器上每秒处理 995 个问题，每个问题返回 100 个段落。同一台机器上 BM25 每个 CPU 线程每秒处理 23.7 个问题。原文没有写明 995 这个数是否包含用 BERT 编码问题的时间。出处：Karpukhin 等，2020 (https://arxiv.org/abs/2004.04906)，第 5.4 节。

- 重排表里没有摘的一行。ColBERT 论文的重排表里有两行 BERT-base 交叉编码器。一行是此前的研究训练的，MRR@10 是 34.7，这一页的表摘的是这一行。另一行在论文里标作 BERT-base (our training)，是论文作者照前一个模型的设置、改用和 ColBERT 相同的损失函数重新训练的，损失函数是训练时衡量模型的输出离目标差多远的式子。论文说这样可以和 ColBERT 比得更直接。这一行的 MRR@10 是 36.0，比 ColBERT 的 34.9 高 1.1 分，重排 1,000 个段落的时间同样是 10,700 毫秒。论文对 ColBERT 的评价是：它不比原来的 BERT-base 交叉编码器差，只比 BERT-large 和重新训练的 BERT-base 略低。这一页说 ColBERT 和 BERT-base 交叉编码器的成绩接近，比的是 34.7 的那一行。出处：Khattab 和 Zaharia，2020 (https://arxiv.org/abs/2004.12832)，表 1 和第 4.2 节。

- Anthropic 测试里四个失败率的来历。「先检索，再重排」一节的表里，2.9% 和 1.9% 是文章正文给的数，5.0% 和 3.5% 读自文章里的图。出处：Anthropic，2024 (https://www.anthropic.com/engineering/contextual-retrieval)。

## 六 agentic RAG

这一节记录核对资料时发现的出入和没有查到的地方。前面各节的结论已经按核对的结果来写。



- Search-R1 摘要里的提高幅度。arXiv 是研究者公开发布论文的网站，同一篇论文可以先后更新出几个版本，Search-R1 的论文在上面有五个版本。摘要里以 Qwen2.5-7B 为基础模型的提高幅度，第一版写的是 26%，第三版是 41%，第四版和第五版的 PDF 里是 24%。每篇论文在 arXiv 上另有一个摘要页，直接显示摘要的文字，这篇论文的摘要页和 PDF 不一致，显示的仍是 41%。三个数都是七个数据集平均完全匹配率的相对提高。按各版本表里的数推算，变化有两个原因。第三版更新了 Search-R1 自己的结果。第四版加进了 Rejection Sampling 这个更强的基线，比较的对象从 RAG（0.304）换成了它（0.348）。第三版的 41% 比的是 Search-R1 的 0.431 和 RAG 的 0.304，按这两个数算是 41.8%，摘要写成 41%，论文没有给出算式。出处：Jin 等，2025 (https://arxiv.org/abs/2503.09516)。

- Search-R1 名字里的 R1。Search-R1 论文第一版的摘要把 Search-R1 称为 DeepSeek-R1 的扩展，后来的版本在正文里说它可以看作 DeepSeek-R1-Zero 的扩展。DeepSeek-R1-Zero 是 DeepSeek-R1 那篇论文里介绍的另一个模型，只用强化学习训练，前面没有监督微调这一步。监督微调指用带标准答案的样本把已有的模型接着训练一轮。按那篇论文的摘要，DeepSeek-R1 的训练分成多个阶段，强化学习之前还用了一批预先准备的数据。两个模型的差别在这里。出处：两种说法见 Jin 等，2025 (https://arxiv.org/abs/2503.09516)的各个版本，DeepSeek-R1-Zero 的介绍见 DeepSeek-R1 论文第一版的摘要 (https://arxiv.org/abs/2501.12948v1)。

- 训练曲线图上的 Valid Search。Search-R1 的论文正文把它称为有效的搜索引擎调用次数，没有写明什么样的调用算有效。出处：Jin 等，2025 (https://arxiv.org/abs/2503.09516)，第 5.3 节。

- CRAG 的数字取自哪一版。CRAG 一节的两张表用的是论文 2024 年 10 月的第三版，和第一版里的数字不同。出处：Yan 等，2024 (https://arxiv.org/abs/2401.15884)。

## 七 出错的地方

这一节记录核对资料时没有查到的地方。前面各节的结论已经按核对的结果来写。



- 索引过期的影响。除了 RAG 论文里换索引的那个实验，没有找到专门量化索引过期影响的研究。

- 错误累积的速度。按步数量化「错误怎样逐步放大」的研究，没有找到。
