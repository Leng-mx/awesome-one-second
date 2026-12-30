[Awesome One Second](../../README.md) / [All categories](../../README.md#fields) / Search & Retrieval

<a id="overview"></a>

# Search & Retrieval

Document retrieval, vector search and question answering.

**8 projects** · [Filter in explorer](https://leng-mx.github.io/awesome-one-second/#field=retrieval) · [Timing definitions](../method.md#clock)

[RelScan](#p-22760) · [SFR](#p-02064) · [MARS](#p-04573) · [MAGNET](#p-16618) · [EdgeVDB](#p-07423) · [MusicMind](#p-16518) · [HighwayRAG](#p-36907) · [Constella Zero](#p-32363)

<a id="p-22760"></a>

## RelScan

[RelScan: Open-Vocabulary Object Relations for 3D Scans with Query-Time Semantic Cracking](https://arxiv.org/abs/2612.22760v1) · 2026-12-14

| Metric | Benchmark |
|:---|:---|
| Full task | Query spatial relations in an indexed room |
| Time | 8.8 s → [**0.8 ms**](https://arxiv.org/html/2612.22760v1#S7.SS4.p1.1) |
| Baseline | Reprocess the 3D scan |
| Setup | S3DIS rooms, precomputed relations, 1.98 MB table per room |
| Method | Precomputed visual and spatial relations turn recurring queries such as which chairs are near the whiteboard into table lookups. |
| Trade-offs | Each room needs 2.3 s of encoding and 6.6 s to build relations. The up-front cost favors repeated questions. |
| Comparison | Requires a prebuilt relation table. |

[Paper](https://arxiv.org/abs/2612.22760v1) · [Repo](https://github.com/suhanpahari/RelScan) · [Figure 10, §7.4](https://arxiv.org/html/2612.22760v1#S7.SS4.p1.1) · [3D reconstruction and scene understanding](../topics.md#t-3d) · [↑ Index](#overview)

<a id="p-02064"></a>

## SFR

[Select Sentences, Not Reasoning Chains: Efficient Evidence Completion via Selective Feedback Retrieval](https://arxiv.org/abs/2612.02064v1) · 2026-12-01

| Metric | Benchmark |
|:---|:---|
| Full task | Retrieve documents for a multi-hop question |
| Time | 2.7066 s → [**41.9 ms**](https://arxiv.org/html/2612.02064v1#S4.T1) |
| Baseline | Search-R1 + E5 |
| Setup | One L40S, batch 1, HotpotQA, question to candidate set |
| Method | Selected sentences from the first pass adjust the query vector for a second retrieval without generating intermediate reasoning. |
| Trade-offs | EM@70 rose from 84.58% to 87.27%. Search-R1 covered more evidence on MuSiQue. Answer generation follows retrieval. |
| Comparison | The retrievers differ. |

[Paper](https://arxiv.org/abs/2612.02064v1) · [Table 1, §4.1](https://arxiv.org/html/2612.02064v1#S4.T1) · [Retrieval and multi-hop QA](../topics.md#t-rag) · [↑ Index](#overview)

<a id="p-04573"></a>

## MARS

[MARS: Multi-Vector Retrieval with Fine-Grained Filtering on CPUs and SSDs](https://arxiv.org/abs/2612.04573v1) · 2026-12-02

| Metric | Benchmark |
|:---|:---|
| Full task | Run a multi-vector document search |
| Time | 222 ms → [**9.7 ms**](https://arxiv.org/html/2612.04573v1#S1.F1) |
| Baseline | LEMUR |
| Setup | MS MARCO, in-memory index, 48 CPU cores with one concurrent query per core, mean latency |
| Method | Partitioned reductions combine partial scores, leaving few documents for expensive reranking. Matrix units accelerate MaxSim. |
| Trade-offs | Recall@100 reached at least 0.95. Another optimized baseline took 43 ms. SSD deployments can be bandwidth-limited. |

[Paper](https://arxiv.org/abs/2612.04573v1) · [Figure 1, Table 8](https://arxiv.org/html/2612.04573v1#S1.F1) · [Vector search](../topics.md#t-vector) · [↑ Index](#overview)

<a id="p-16618"></a>

## MAGNET

[MAGNET: Accurate and Efficient Multi-Hop Question Answering via Evidence-Conditioned State Tracking](https://arxiv.org/abs/2612.16618v1) · 2026-12-10

| Metric | Benchmark |
|:---|:---|
| Stage | Select complementary evidence and answer a question |
| Time | 10.78 s → [**2.16 s**](https://arxiv.org/html/2612.16618v1#S4.p5.1) |
| Baseline | Hugging Face implementation of the same method |
| Setup | One H100 80 GB, mean online time over several settings, after question decomposition |
| Method | Prior evidence guides attention at each hop. Reusable document KV states and direct access to vLLM attention statistics reduce work. |
| Trade-offs | Mean F1 rose from 0.4995 to 0.5035. ICR on the same engine took 2.10 s with lower accuracy. |

[Paper](https://arxiv.org/abs/2612.16618v1) · [Figure 3, §4](https://arxiv.org/html/2612.16618v1#S4.p5.1) · [Retrieval and multi-hop QA](../topics.md#t-rag) · [↑ Index](#overview)

<a id="p-07423"></a>

## EdgeVDB

[EdgeVDB: A 324 KB Vector Database for Sub-Millisecond On-Device RAG](https://arxiv.org/abs/2612.07423v1) · 2026-12-04

| Metric | Benchmark |
|:---|:---|
| Full task | Find ten nearest neighbors on a phone |
| Time | 1.13 ms → [**0.48 ms**](https://arxiv.org/html/2612.07423v1#S6.T3) |
| Baseline | hnswlib interpolated at matched recall |
| Setup | Snapdragon 8 Gen 3, 57,638 FiQA vectors, median query time |
| Method | HNSW adjacency lists keep long-range edges pointing in different directions to limit search cost on memory-constrained devices. |
| Trade-offs | Recall@10 was 0.994. The clock covers retrieval only, excluding question encoding and answer generation. |
| Comparison | The baseline interpolates between neighboring search widths. |

[Paper](https://arxiv.org/abs/2612.07423v1) · [Repo](https://github.com/XformAI/EDGEVDB) · [Tables 3 and 1](https://arxiv.org/html/2612.07423v1#S6.T3) · [Vector search](../topics.md#t-vector) · [↑ Index](#overview)

<a id="p-16518"></a>

## MusicMind

[One Model, Two Query Worlds: Unifying Keyword and Natural-Language Query Understanding at NetEase Cloud Music](https://arxiv.org/abs/2612.16518v1) · 2026-12-10

| Metric | Benchmark |
|:---|:---|
| Full task | Serve a natural-language music search |
| Time | [**≈ 500 ms**](https://arxiv.org/html/2612.16518v1#S4.SS5.p2.1) |
| Baseline | External LLM taking 1–2 s plus search validation |
| Setup | NetEase Cloud Music, live MusicMind traffic, 14-day A/B test, approximate service latency |
| Method | Joint training on keywords and natural-language requests replaces repeated prompts and a second retrieval check. |
| Trade-offs | The platform’s effective consumption rate rose from 28.37% to 33.81%. The report omits tail latency and cross-platform retrieval tests. |

[Paper](https://arxiv.org/abs/2612.16518v1) · [§4.5](https://arxiv.org/html/2612.16518v1#S4.SS5.p2.1) · [Retrieval and multi-hop QA](../topics.md#t-rag) · [↑ Index](#overview)

<a id="p-36907"></a>

## HighwayRAG

[HighwayRAG: Compiling Entity-Mediated Walks into a Passage Graph for Millisecond Multi-Hop Retrieval](https://arxiv.org/abs/2612.36907v1) · 2026-12-22

| Metric | Benchmark |
|:---|:---|
| Full task | Retrieve passages for one multi-hop question |
| Time | 6.569 ms → [**2.242 ms**](https://arxiv.org/html/2612.36907v1#A2.T12) |
| Baseline | Original-graph personalized PageRank |
| Setup | MuSiQue, 1,000 warm independent queries on one V100S 32 GB, mean including GPU scoring and synchronization, excluding query encoding |
| Method | A precompiled passage graph incorporates entity-mediated walks offline. The passage-only configuration uses one propagation step at query time. |
| Trade-offs | Recall@20 moved from 76.53% to 76.35%. Single-query p95 fell from 6.969 to 2.570 ms. The lower 1.483 ms batch average is a different measurement. |

[Paper](https://arxiv.org/abs/2612.36907v1) · [Tables 12 and 5](https://arxiv.org/html/2612.36907v1#A2.T12) · [Retrieval and multi-hop QA](../topics.md#t-rag) · [↑ Index](#overview)

<a id="p-32363"></a>

## Constella Zero

[Constella: Reducing the Cost of Dense Retrieval on a Frozen Index](https://arxiv.org/abs/2612.32363v1) · 2026-12-19

| Metric | Benchmark |
|:---|:---|
| Full task | Encode a query and search one million passages |
| Time | 21.335 ms → [**1.113 ms**](https://arxiv.org/html/2612.32363v1#S0.T2) |
| Baseline | Stella on the same binary index |
| Setup | Apple M5 Pro, Qdrant 1.19.1, MS MARCO. Median of per-query sums from separate encoding and search runs. |
| Method | Replace the query encoder with a lookup table while keeping the passage index frozen. |
| Trade-offs | The two searches use different candidate budgets. nDCG@10 falls from 0.7226 to 0.6116. Table 3 separately times a full request at 1.11 ms. |

[Paper](https://arxiv.org/abs/2612.32363v1) · [Repo](https://github.com/Dylancouzon/asymmetric-dual-encoders) · [Table 2, binary index](https://arxiv.org/html/2612.32363v1#S0.T2) · [Vector search](../topics.md#t-vector) · [↑ Index](#overview)
