[Awesome One Second](../../README.md) / [All categories](../../README.md#fields) / Language Models and Agents

<a id="overview"></a>

# Language Models and Agents

Context, memory, user interfaces and agent evaluation.

**7 projects** · [Filter in explorer](https://leng-mx.github.io/awesome-one-second/#field=language) · [Timing definitions](../method.md#clock)

[Unwrite](#p-04321) · [IntentSum](#p-13160) · [BlinkAgent](#p-26032) · [GuardMem](#p-12439) · [FABLoc](#p-17924) · [ESPA](#p-29160) · [ICL vs FT](#p-03778)

<a id="p-04321"></a>

## Unwrite

[Unwrite: Deleting Records from Linear Attention Memory without Replay](https://arxiv.org/abs/2612.04321v1) · 2026-12-02

| Metric | Benchmark |
|:---|:---|
| Full task | Remove a context record and answer a question |
| Time | 1.42 s → [**370 ms**](https://arxiv.org/pdf/2612.04321v1#page=54) |
| Baseline | Replay from a checkpoint and answer |
| Setup | One H200, Gated DeltaNet 1.3B, 16K tokens after the record, 12-token greedy answer |
| Method | The model tracks a compressed difference from the state it would have without a record. Applying the difference avoids rereading later tokens. |
| Trade-offs | Deletion alone fell from 1,055.6 to 1.43 ms. Tracking adds read cost. Truncation leaves residuals, so this gives no guarantee of complete forgetting. |

[Paper](https://arxiv.org/abs/2612.04321v1) · [Repo](https://github.com/yihao-qiao/Unwrite) · [Table 28, PDF p. 54, Figure 6](https://arxiv.org/pdf/2612.04321v1#page=54) · [Agent and model memory](../topics.md#t-agentmem) · [↑ Index](#overview)

<a id="p-13160"></a>

## IntentSum

[IntentSum: User Intent Summarization from GUI Trajectories with Lightweight Text Models](https://arxiv.org/abs/2612.13160v1) · 2026-12-08

| Metric | Benchmark |
|:---|:---|
| Full task | Summarize intent from a phone interaction trace |
| Time | 2.534 s → [**1.014 s**](https://arxiv.org/html/2612.13160v1#S3.T1) |
| Baseline | SummAct 7B + OCR |
| Setup | One RTX A6000, AitZ, mean per trace after initialization |
| Method | Compact text representations of screens and actions feed a fine-tuned 247M-parameter FLAN-T5 model. |
| Trade-offs | OCR took 679 ms and can affect summary quality. Training costs are separate. |

[Paper](https://arxiv.org/abs/2612.13160v1) · [Repo](https://github.com/marlcplhra/IntentSum) · [Table 1, §3.3](https://arxiv.org/html/2612.13160v1#S3.T1) · [GUI agents and interaction](../topics.md#t-gui) · [↑ Index](#overview)

<a id="p-26032"></a>

## BlinkAgent

[BlinkAgent: Rethinking On-Device VLM Inference for Low-Latency Mobile GUI Agents](https://arxiv.org/abs/2612.26032v1) · 2026-12-16

| Metric | Benchmark |
|:---|:---|
| One step | Choose the next phone action on device |
| Time | [**2.05 s**](https://arxiv.org/html/2612.26032v1#S5.SS2.p1.1) |
| Baseline | Fastest on-device baseline, reported 2.2× speedup |
| Setup | Galaxy S26 Ultra, average across three benchmarks, single-step model inference |
| Method | A small set of learned tokens compresses screen history. Prefill predicts actions directly, reserving autoregressive generation for speech. |
| Trade-offs | Task success reached 49.33%, 10.7 percentage points above the most accurate baseline. Ten consecutive tasks took 347.97 s. |

[Paper](https://arxiv.org/abs/2612.26032v1) · [§5.2, Table 1](https://arxiv.org/html/2612.26032v1#S5.SS2.p1.1) · [GUI agents and interaction](../topics.md#t-gui) · [↑ Index](#overview)

<a id="p-12439"></a>

## GuardMem

[GuardMem: A Risk-Aware Gated Long-Term Memory System for IoT Edge Agents](https://arxiv.org/abs/2612.12439v1) · 2026-12-08

| Metric | Benchmark |
|:---|:---|
| First output | Start a reply during memory maintenance at p95 |
| Time | 1.4013 s → [**637.1 ms**](https://arxiv.org/html/2612.12439v1#S4.T6) |
| Baseline | Synchronous blocking memory maintenance |
| Setup | Jetson AGX Orin at 30 W, Qwen3.5-2B, 120 foreground requests, p95 time to first token |
| Method | Token-level preemption lets foreground requests interrupt background maintenance. |
| Trade-offs | Mean background completion time rose from 2.59 to 9.58 s. The same scheduler on Qwen2.5-1.5B still took 1,812.1 ms at p95. |

[Paper](https://arxiv.org/abs/2612.12439v1) · [Repo](https://github.com/sungkites/GuardMem) · [Table VI](https://arxiv.org/html/2612.12439v1#S4.T6) · [Agent and model memory](../topics.md#t-agentmem) · [↑ Index](#overview)

<a id="p-17924"></a>

## FABLoc

[FABLoc: Forward Alarm Triggering and Backward Error Localization for Online Auditing of Multi-Agent Systems](https://arxiv.org/abs/2612.17924v1) · 2026-12-11

| Metric | Benchmark |
|:---|:---|
| One step | Locate errors after each multi-agent action |
| Time | 5.9683 s → [**14.7 ms**](https://arxiv.org/html/2612.17924v1#A5.T10) |
| Baseline | Prompt-based Llama 3.2-3B audit |
| Setup | RTX PRO 6000, AFTraj-2K, per observed step |
| Method | A frozen encoder compares observed and predicted states. An alarm triggers a backward search for the likely first mistake. |
| Trade-offs | Exact-F1 reached 74.33%, 7.89 percentage points above AgentForesight-7B. Correction and replay require additional time. |

[Paper](https://arxiv.org/abs/2612.17924v1) · [Repo](https://github.com/taiyu-zhu/FABLoc) · [Tables 10 and 1](https://arxiv.org/html/2612.17924v1#A5.T10) · [Agent systems](../topics.md#t-agents) · [↑ Index](#overview)

<a id="p-29160"></a>

## ESPA

[ESPA: An Efficient and Secure Personal Assistant Powered by Trillion-Parameter Models on Consumer Devices](https://arxiv.org/abs/2612.29160v1) · 2026-12-17

| Metric | Benchmark |
|:---|:---|
| First output | Return a first token on a follow-up turn |
| Time | ≈ 3 s → [**50–80 ms**](https://arxiv.org/html/2612.29160v1#S4.SS4.SSS0.Px2.p1.1) |
| Baseline | Recompute the prefix each turn, about 3 s |
| Setup | MacBook Pro, Qwen3.6, KV retained across turns |
| Method | An append-only context layout concentrates trimming and folding into occasional turns, preserving reusable prefixes. |
| Trade-offs | Later turns took 50–80 ms with identical output. The initial long-context read remains a separate expense. |

[Paper](https://arxiv.org/abs/2612.29160v1) · [Repo](https://github.com/DAGroup-PKU/ESPA) · [§4.4, Table 7](https://arxiv.org/html/2612.29160v1#S4.SS4.SSS0.Px2.p1.1) · [Long-context inference](../topics.md#t-context) · [↑ Index](#overview)

<a id="p-03778"></a>

## ICL vs FT

[Where Self-Hosted Fine-Tuning Overtakes Frontier In-Context Learning: A Measured Crossover on a Bounded Classification Task](https://arxiv.org/abs/2612.03778v1) · 2026-12-02

| Metric | Benchmark |
|:---|:---|
| First output | Start a response for a fixed classification task |
| Time | 1.44 s → [**380 ms**](https://arxiv.org/html/2612.03778v1#S5.T2) |
| Baseline | Cloud model with a 4k-token rulebook |
| Setup | Local M4 Max with 128 GB versus a remote API, 978 tests, median time to first token |
| Method | A LoRA adapter fine-tuned on examples of fixed rules removes the long prompt at inference. |
| Trade-offs | Exact match rose from 84.8% to 85.8%. Training took about 6.1 hours. Label changes can leave the model following stale rules. |
| Comparison | Hardware and network paths differ. |

[Paper](https://arxiv.org/abs/2612.03778v1) · [Repo](https://github.com/besanson/icl-vs-ft) · [Table 2, §4.5](https://arxiv.org/html/2612.03778v1#S5.T2) · [Fine-tuning and in-context learning](../topics.md#t-lora) · [↑ Index](#overview)
