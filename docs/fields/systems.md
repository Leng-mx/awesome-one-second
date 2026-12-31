[Awesome One Second](../../README.md) / [All categories](../../README.md#fields) / Systems & Inference

<a id="overview"></a>

# Systems & Inference

Model serving, distributed workloads, agent sandboxes and databases.

**9 projects** · [Filter in explorer](https://leng-mx.github.io/awesome-one-second/#field=systems) · [Timing definitions](../method.md#clock)

[AgentSession](#p-48137) · [Moodist](#p-45769) · [RSInfer](#p-05815) · [AgentENV](#p-35218) · [ESP (O₃)](#p-27524) · [Anydev-Auto](#p-10445) · [Yucca](#p-14394) · [Picobox](#p-16603) · [MirrorDesk (Eidolon)](#p-21689)

<a id="p-48137"></a>

## AgentSession

[AgentSession: A Session Protocol for Low-Overhead LLM Agent Serving](https://arxiv.org/abs/2612.48137v1) · 2026-12-30

| Metric | Benchmark |
|:---|:---|
| First output | Get the first token of a follow-up turn with 38k tokens of history |
| Time | 390 ms → [**253.2 ms**](https://arxiv.org/html/2612.48137v1#S6.SS1) |
| Baseline | Resend the full conversation directly |
| Setup | Qwen4-35B-A3B in BF16 on one A100 80 GB. Median over two rounds of two turns, with loopback networking. |
| Method | Send just the new message and splice it into the token history already held by the serving engine. |
| Trade-offs | A cold start with 38,410 tokens takes 2.812 s. This measurement covers the wait for the first token of a warm turn. |

[Paper](https://arxiv.org/abs/2612.48137v1) · [Section 6.1, variants A and C](https://arxiv.org/html/2612.48137v1#S6.SS1) · [LLM serving](../topics.md#t-serving) · [↑ Index](#overview)

<a id="p-45769"></a>

## Moodist

[Moodist: GPU Collectives as CPU-Driven Compiled Plans](https://arxiv.org/abs/2612.45769v1) · 2026-12-29

| Metric | Benchmark |
|:---|:---|
| Full task | Reshard 671B model weights across racks |
| Time | 16.08 s → [**496 ms**](https://arxiv.org/html/2612.45769v1#S4.T3) |
| Baseline | PyTorch DTensor |
| Setup | GB300 NVL72, 32 sending and 32 receiving GPUs, BF16, 1,250 GiB, median slowest-rank time |
| Method | Compiling the source and target sharding layouts into communication operations sends each shard directly to its destination. |
| Trade-offs | The initial compilation costs 74.2 s. A custom NCCL implementation takes 1.16 s. The compilation cost favors frequent synchronization. |
| Comparison | The transfer time excludes compilation. |

[Paper](https://arxiv.org/abs/2612.45769v1) · [Repo](https://github.com/facebookresearch/moodist) · [Table 3, §4.3](https://arxiv.org/html/2612.45769v1#S4.T3) · [Distributed training and communication](../topics.md#t-distributed) · [↑ Index](#overview)

<a id="p-05815"></a>

## RSInfer

[RSInfer: Re-architecting LLM Serving Engines for Fast, Safe, and Accountable Self-Improvement](https://arxiv.org/abs/2612.05815v1) · 2026-12-03

| Metric | Benchmark |
|:---|:---|
| Full task | Deploy an inference scheduler code change |
| Time | 70.89 s → [**1.53 s**](https://arxiv.org/html/2612.05815v1#A5.T6) |
| Baseline | Warm SGLang restart |
| Setup | Qwen3.8, one SM100 GPU, warm OS page cache, CUDA Graphs disabled, median of five runs |
| Method | Separating resident weights from execution logic allows dependency-aware rebuilding of only affected components. |
| Trade-offs | A vLLM restart took 96.29 s. Replacing weights on disk took 26.62 s, slower than SGLang at 24.83 s. |

[Paper](https://arxiv.org/abs/2612.05815v1) · [Repo](https://github.com/open-agent-infra/RSInfer) · [Supplementary Table S6, A2 and C1](https://arxiv.org/html/2612.05815v1#A5.T6) · [LLM serving](../topics.md#t-serving) · [↑ Index](#overview)

<a id="p-35218"></a>

## AgentENV

[AgentENV: Scaling Execution Environments for AI Agents](https://arxiv.org/abs/2612.35218v1) · 2026-12-21

| Metric | Benchmark |
|:---|:---|
| Full task | Start an executable sandbox for a coding agent |
| Time | 3.22 s → [**590 ms**](https://arxiv.org/html/2612.35218v1#S8.SS2.SSS0.Px4.p1.1) |
| Baseline | Docker image pull and extraction |
| Setup | Replayed DeepSWE and Terminal-Bench traces, concurrency 16, median |
| Method | Layered filesystem and memory snapshots load on demand so startup avoids downloading the entire image. |
| Trade-offs | At concurrency 118, time rose to 1.90 s. Deferred reads may move network latency into the first tool call. |

[Paper](https://arxiv.org/abs/2612.35218v1) · [§8.2](https://arxiv.org/html/2612.35218v1#S8.SS2.SSS0.Px4.p1.1) · [Agent systems](../topics.md#t-agents) · [↑ Index](#overview)

<a id="p-27524"></a>

## ESP (O₃)

[Optimal Optimization of Optimal Joins](https://arxiv.org/abs/2612.27524v1) · 2026-12-16

| Metric | Benchmark |
|:---|:---|
| Stage | Plan semijoins for a 1,000-table query |
| Time | 3.1 s → [**13.3 ms**](https://arxiv.org/html/2612.27524v1#S8.SS2.p2.1) |
| Baseline | RPT+ |
| Setup | Core i9-13900K, random tree queries, preloaded database, median of four runs |
| Method | A join tree orders semijoins without repeatedly scanning a growing set of relations during planning. |
| Trade-offs | This is a synthetic query. With 100 tables the difference shrank to 3.3 versus 0.43 ms. Data access and query execution are separate. |

[Paper](https://arxiv.org/abs/2612.27524v1) · [Repo](https://github.com/ucla-repl/o3) · [Figure 11, §8.2](https://arxiv.org/html/2612.27524v1#S8.SS2.p2.1) · [Database queries](../topics.md#t-db) · [↑ Index](#overview)

<a id="p-10445"></a>

## Anydev-Auto

[Anydev-Auto: A Self-Improving System, from Human-in-the-Loop to Fully Automatic. Recursive Self-Improvement for AI Inference Infrastructure](https://arxiv.org/abs/2612.10445v1) · 2026-12-07

| Metric | Benchmark |
|:---|:---|
| Stage | Run robot model inference on a Jetson |
| Time | 9.3095 s → [**920.9 ms**](https://arxiv.org/html/2612.10445v1#S4.SS1.p1.1) |
| Baseline | Original LingBot-VA BF16 |
| Setup | Jetson AGX Thor, FlashRT, after automatic tuning |
| Method | A coding agent rewrites inference routines. Speed and correctness checks feed the results of previous attempts back into the next evaluation. |
| Trade-offs | The coding agent alone took 2,762.7 ms. The benchmark excludes the initial code search and gives no direct measure of task success. |

[Paper](https://arxiv.org/abs/2612.10445v1) · [Table 4, §4.1](https://arxiv.org/html/2612.10445v1#S4.SS1.p1.1) · [GPU kernels and inference](../topics.md#t-gpu) · [↑ Index](#overview)

<a id="p-14394"></a>

## Yucca

[Life in the Fast Lane: Scaling Agent Sandboxes with Cross-Node Fan-Out](https://arxiv.org/abs/2612.14394v1) · 2026-12-09

| Metric | Benchmark |
|:---|:---|
| Full task | Fork a running agent sandbox to another host |
| Time | [**40–90 ms**](https://arxiv.org/html/2612.14394v1#S1.p11.1) |
| Baseline | E2B + DFS, reported speedup of 12.1–243.9× |
| Setup | Physical CXL 2.0 memory pool, 1–16 GB sandboxes, up to 16 concurrent children |
| Method | A shared memory pool exposes pages to remote children on demand with copy-on-write semantics, reducing snapshot transfers. |
| Trade-offs | Forks take 40–90 ms. Including model inference, the geometric mean speedup over E2B across eight workloads is 2.46×. |

[Paper](https://arxiv.org/abs/2612.14394v1) · [§1, Figure 12](https://arxiv.org/html/2612.14394v1#S1.p11.1) · [Agent systems](../topics.md#t-agents) · [↑ Index](#overview)

<a id="p-16603"></a>

## Picobox

[PicoVMs: Agent Environments as Deterministic State Machines](https://arxiv.org/abs/2612.16603v1) · 2026-12-10

| Metric | Benchmark |
|:---|:---|
| Full task | Clone a Python agent environment with 2 GB of live memory |
| Time | 1.065 s → [**3.4 ms**](https://arxiv.org/html/2612.16603v1#S5.T3) |
| Baseline | Kata Containers on Firecracker |
| Setup | Dual Xeon Silver 4314, 256 GB RAM, Linux 7.0. The Python process has touched 2 GB of RAM. |
| Method | Keep mutable state in guest memory and let branches share unchanged pages. |
| Trade-offs | The clock stops when the branch is ready. Copy-on-write shifts work to later writes. |

[Paper](https://arxiv.org/abs/2612.16603v1) · [Repo](https://github.com/picovm/picobox) · [Table 3, 2 GB row](https://arxiv.org/html/2612.16603v1#S5.T3) · [Agent systems](../topics.md#t-agents) · [↑ Index](#overview)

<a id="p-21689"></a>

## MirrorDesk (Eidolon)

[Eidolon: Accelerating OS Agent Serving with Speculative Action Execution](https://arxiv.org/abs/2612.21689v1) · 2026-12-14

| Metric | Benchmark |
|:---|:---|
| Full task | Fork a running desktop for a speculative GUI action |
| Time | 2.8794 s → [**51.8 ms**](https://arxiv.org/html/2612.21689v1#S6.T2) |
| Baseline | Whole-sandbox disk checkpoint and restore |
| Setup | Five GUI applications on 1920 × 1080 OSWorld desktops. Ubuntu 22.04, Xeon Gold 6442Y workers, 251 GiB RAM. |
| Method | Fork the desktop inside the sandbox kernel, share memory pages and bound garbage collection. |
| Trade-offs | The 55.5× gain applies to desktop cloning. The largest reported speedup for an entire agent step is 1.44×. |

[Paper](https://arxiv.org/abs/2612.21689v1) · [Table 2, MirrorDesk ablation](https://arxiv.org/html/2612.21689v1#S6.T2) · [GUI agents and interaction](../topics.md#t-gui) · [↑ Index](#overview)

## Reclassified projects

<a id="p-02118"></a>

[ICC-AIRMap-CA](networks.md#p-02118) · Networking

<a id="p-13668"></a>

[B-LEgato](networks.md#p-13668) · Networking
