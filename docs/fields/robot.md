[Awesome One Second](../../README.md) / [All categories](../../README.md#fields) / Robot Manipulation

<a id="overview"></a>

# Robot Manipulation

Robot policies, action generation, failure detection and adaptation.

**19 projects** · [Filter in explorer](https://leng-mx.github.io/awesome-one-second/#field=robot) · [Timing definitions](../method.md#clock)

[Pen Spinning (Jiayi Weng)](#p-weng) · [Lento 1.0](#p-18627) · [EdgeWAM](#p-08581) · [Spec-WAM](#p-29141) · [PyRUA-Coder 1.0](#p-17172) · [ReFlex](#p-42731) · [LongContextVLA](#p-03534) · [CoRe-WAM](#p-36925) · [FlashRobo](#p-36461) · [WM4VLA](#p-17132) · [SPAR-9B](#p-22941) · [vla-hip](#p-13120) · [PodeRUA-2B](#p-45377) · [LiteVA](#p-07734) · [FAR](#p-07966) · [CUE-VLA](#p-01383) · [FocalRoute](#p-16444) · [Fast-RUA](#p-06021) · [Glancer](#p-24607)

<a id="p-weng"></a>

## Pen Spinning (Jiayi Weng)

[Beating Neural Nets with Code (Jiayi Weng)](https://trinkle23897.github.io/beating-neural-nets/) · 2026-12-24 · updated 2026-12-28

| Metric | Benchmark |
|:---|:---|
| Full task | Adapt a pen-spinning policy to a 10% thicker pen |
| Time | [**1.3 s**](https://trinkle23897.github.io/beating-neural-nets/#en-appendix-unitree) |
| Baseline | Original grip transferred unchanged, no retraining time |
| Setup | Simulation, eight seconds of recorded motion as input, joint-angle recomputation and code output, hardware unspecified |
| Method | A 365-byte loop encodes the spinning motion. Changing the grip adapts it to a new diameter without trial drops on the new pen. |
| Trade-offs | The author reports 84.9% to 90.1% success on 1,024 paired drops. The time excludes policy discovery, trajectory capture and the 60 s evaluation. |
| Comparison | Jiayi Weng gives no time for a new search from scratch. |

[Blog](https://trinkle23897.github.io/beating-neural-nets/) · [Repo](https://github.com/Trinkle23897/beating-neural-nets/tree/bbf62bc062c414a93d293769867ca0a9adfae2ae/unitree) · [Dec 28 update, Appendix A.4](https://trinkle23897.github.io/beating-neural-nets/#en-appendix-unitree) · [Dexterous manipulation](../topics.md#t-dex) · [Reproduction](../lab.md#pen) · [↑ Index](#overview)

<a id="p-18627"></a>

## Lento 1.0

[Lento 1.0: Unlocking Real-time Generalist Robot-Use Agents via Minimal-Complete Interfaces](https://arxiv.org/abs/2612.18627v1) · 2026-12-11

| Metric | Benchmark |
|:---|:---|
| One step | Issue a robot command from a tabletop observation |
| Time | 2.53 s → [**890 ms**](https://arxiv.org/html/2612.18627v1#S3.T3) |
| Baseline | Base Qwen |
| Setup | Physical Franka, 8 × H100 in the cloud, 40 trials, observation arrival to action packet |
| Method | A compact semantic scene description lets the model invoke existing robot skills with short Python snippets. |
| Trade-offs | Success rose from 30% to 82.5%. Timing excludes initial warmup and upload. A full episode took 70.8 s. |

[Paper](https://arxiv.org/abs/2612.18627v1) · [Project](https://lento-1.github.io) · [Table 3, Appendix 14.1](https://arxiv.org/html/2612.18627v1#S3.T3) · [Robot agents and manipulation](../topics.md#t-rua) · [↑ Index](#overview)

<a id="p-08581"></a>

## EdgeWAM

[EdgeWAM: An Efficient One-Step World Action Model for Low-Cost Edge Device Manipulation](https://arxiv.org/abs/2612.08581v1) · 2026-12-05

| Metric | Benchmark |
|:---|:---|
| One step | Generate bimanual actions on an edge device |
| Time | 1.0444 s → [**122 ms**](https://arxiv.org/html/2612.08581v1#S4.T4) |
| Baseline | π₀.₅ |
| Setup | Jetson Orin NX 16 GB, three physical tasks, 200 runs after ten warmups |
| Method | Grouped readouts from shallow video layers feed a one-step decoder that incorporates kinematics. |
| Trade-offs | Memory fell from 8.1 to 6.0 GB. Mean success on the three tasks fell from 76.7% to 71.7% with a regression on pick-and-place. |

[Paper](https://arxiv.org/abs/2612.08581v1) · [Table 4, Appendix Table A9](https://arxiv.org/html/2612.08581v1#S4.T4) · [World models](../topics.md#t-world) · [↑ Index](#overview)

<a id="p-29141"></a>

## Spec-WAM

[Spec-WAM: Efficient World-Action Models with Feedback-Grounded Speculative Inference](https://arxiv.org/abs/2612.29141v1) · 2026-12-17

| Metric | Benchmark |
|:---|:---|
| One step | Respond to a fresh robot observation |
| Time | 5.0095 s → [**146.68 ms**](https://arxiv.org/html/2612.29141v1#S4.T2) |
| Baseline | Native Next Forcing inference |
| Setup | RoboTwin 2.0, one H100 for the baseline and two H100s for Spec-WAM, uncompiled mean |
| Method | The model proposes future frames and actions in advance. Incoming observations trigger verification and recomputation only when needed. |
| Trade-offs | Mean success moved from 93.46% to 93.23%. With one GPU, four video steps and batched action solving, Table 5 reports 328.08 to 157.85 ms. |
| Comparison | GPU counts differ. |

[Paper](https://arxiv.org/abs/2612.29141v1) · [Tables 2 and 5, §5.1](https://arxiv.org/html/2612.29141v1#S4.T2) · [World models](../topics.md#t-world) · [↑ Index](#overview)

<a id="p-17172"></a>

## PyRUA-Coder 1.0

[PyRUA-Coder 1.0: Towards a Real-Time Open-World Robot-Use Agent](https://arxiv.org/abs/2612.17172v1) · 2026-12-10

| Metric | Benchmark |
|:---|:---|
| One step | Plan multiple arm commands in one Python turn |
| Time | 12.9 s → [**910 ms**](https://arxiv.org/html/2612.17172v1#S5.SS1.p3.1) |
| Baseline | Published PEAR figure on RTX 5090 |
| Setup | LIBERO, 48 GB RTX 4090 shared with segmentation and stereo depth |
| Method | Short programs replace verbose reasoning. A multi-token head trained on robot code proposes blocks for verification. |
| Trade-offs | Mean output dropped from 2,850 to 154 tokens per turn. The arm still needs to execute the program. |
| Comparison | Cross-device comparison. |

[Paper](https://arxiv.org/abs/2612.17172v1) · [Repo](https://github.com/DAGroup-PKU/PyRUA-Lean/tree/Coder) · [Figure 8, §5.1](https://arxiv.org/html/2612.17172v1#S5.SS1.p3.1) · [Robot agents and manipulation](../topics.md#t-rua) · [↑ Index](#overview)

<a id="p-42731"></a>

## ReFlex

[ReFlex: Real-Time Failure Monitoring and Pose-Adaptive Recovery Across Tasks](https://arxiv.org/abs/2612.42731v1) · 2026-12-26

| Metric | Benchmark |
|:---|:---|
| One step | Detect robot failure and request intervention |
| Time | 2.4 s → [**180 ms**](https://arxiv.org/html/2612.42731v1#S3.T2) |
| Baseline | VLM monitor excluding network overhead |
| Setup | RTX 5090, LIBERO-Object, 60 episodes measured three times each, matched false alarms |
| Method | A risk monitor learns from failures and calibrates on a few demonstrations. Recovery adapts to current object positions. |
| Trade-offs | Both methods raised 3 false alarms in 20 trials. Failures detected rose from 25/40 to 27/40. Detection still lagged actual failure by 1.4 s on average. |

[Paper](https://arxiv.org/abs/2612.42731v1) · [Table II, §III-B](https://arxiv.org/html/2612.42731v1#S3.T2) · [Robot agents and manipulation](../topics.md#t-rua) · [↑ Index](#overview)

<a id="p-03534"></a>

## LongContextVLA

[LongContextVLA: Scaling Robot Memory to Hundreds of Images via Reasoning](https://arxiv.org/abs/2612.03534v1) · 2026-12-02

| Metric | Benchmark |
|:---|:---|
| One step | Choose an action with a million visual tokens |
| Time | 370.6 s → [**824 ms**](https://arxiv.org/html/2612.03534v1#S5.SS0.SSS0.Px2.p1.1) |
| Baseline | Full history recomputation |
| Setup | One H100, about 13,900 historical images, cached prefix |
| Method | Incremental visual and state updates preserve history while grouped decoding runs reasoning and action generation in parallel. |
| Trade-offs | The initial cache fill is separate. Mean success on two physical memory tasks was 74.4%. This does not establish that the policy uses every token. |

[Paper](https://arxiv.org/abs/2612.03534v1) · [Project](https://jwbkim.github.io/longcontextvla/) · [§5 Q2, Figure 6](https://arxiv.org/html/2612.03534v1#S5.SS0.SSS0.Px2.p1.1) · [Vision-language-action models](../topics.md#t-vla) · [↑ Index](#overview)

<a id="p-36925"></a>

## CoRe-WAM

[CoRe-WAM: Condition-Aligned Distillation and Recurrent Action Refinement for Efficient World-Action Models](https://arxiv.org/abs/2612.36925v1) · 2026-12-22

| Metric | Benchmark |
|:---|:---|
| One step | Predict video and arm actions together |
| Time | 5.4437 s → [**281.38 ms**](https://arxiv.org/html/2612.36925v1#S4.T4) |
| Baseline | LingBot-VA teacher |
| Setup | NVIDIA PRO 6000, RoboTwin 2.0, mean per recurrent chunk after initialization |
| Method | Training aligns conditioning between video and action branches so a single action evaluation can use predicted visual information. |
| Trade-offs | Video and action took 143.81 and 137.58 ms. Table 1 reports 83.39% success for the one-step setting and 91.25% for the teacher. |

[Paper](https://arxiv.org/abs/2612.36925v1) · [Repo](https://github.com/feiyangfu/CoRe-WAM) · [Tables 4 and 1](https://arxiv.org/html/2612.36925v1#S4.T4) · [World models](../topics.md#t-world) · [↑ Index](#overview)

<a id="p-36461"></a>

## FlashRobo

[FlashRobo: Your VLM is a Robot Policy via Real-Time Reasoning](https://arxiv.org/abs/2612.36461v1) · 2026-12-22

| Metric | Benchmark |
|:---|:---|
| Stage | Shorten the reasoning phase of a robot policy |
| Time | 4.3 s → [**est. 1.3 s**](https://arxiv.org/html/2612.36461v1#S4.SS0.SSS0.Px1.p1.1) |
| Baseline | Deployed PEAR-27B |
| Setup | LIBERO, 27B, 15k context, estimate from measured throughput and mean output length |
| Method | Shorter reasoning, a draft model with higher token acceptance and fused decoding kernels reduce the cost per turn. |
| Trade-offs | The 1.3 s figure combines component measurements. The 18.2 s figure elsewhere refers to unoptimized autoregressive decoding. Motion time is separate. |
| Comparison | Estimated from component measurements. |

[Paper](https://arxiv.org/abs/2612.36461v1) · [Repo](https://github.com/xiyuanyang45/FlashRobo) · [Figure 6, §4](https://arxiv.org/html/2612.36461v1#S4.SS0.SSS0.Px1.p1.1) · [Robot agents and manipulation](../topics.md#t-rua) · [↑ Index](#overview)

<a id="p-17132"></a>

## WM4VLA

[Real-Time VLAs with World Model Foresight](https://arxiv.org/abs/2612.17132v1) · 2026-12-10

| Metric | Benchmark |
|:---|:---|
| Stage | Predict a future frame for a robot policy |
| Time | 4.1787 s → [**31.3 ms**](https://arxiv.org/html/2612.17132v1#S5.T4) |
| Baseline | Base world model |
| Setup | RTX 4090, visual prediction before policy inference |
| Method | DMD2 distills denoising to one step. A lightweight VAE decodes only the future frame needed for the decision. |
| Trade-offs | PSNR against actual future frames rose from 34.43 to 37.33 dB. A separate conveyor grasp test reached 62% success with 18.04 s mean completion time. |

[Paper](https://arxiv.org/abs/2612.17132v1) · [Tables 4 and 3](https://arxiv.org/html/2612.17132v1#S5.T4) · [World models](../topics.md#t-world) · [↑ Index](#overview)

<a id="p-22941"></a>

## SPAR-9B

[Scaling Native Robot Control in Foundation Models from Pre-Training to Real-Time Deployment](https://arxiv.org/abs/2612.22941v1) · 2026-12-14

| Metric | Benchmark |
|:---|:---|
| One step | Infer a robot action from multiple cameras |
| Time | 1.8229 s → [**148.7 ms**](https://arxiv.org/html/2612.22941v1#S5.T10) |
| Baseline | Dual-GPU BF16 HTTP service |
| Setup | One RTX 5090D, batch 1, reasoning disabled, aggregate over three suites |
| Method | Prefix caching, speculative decoding of the action suffix and persistent fused kernels reduce work while retaining precision in recurrent state. |
| Trade-offs | The two-camera LIBERO subset alone took 92 ms. In a closed-loop audit the quantized setting reached 97.8% success versus 98.7% with cached BF16. |
| Comparison | The baseline uses two GPUs. |

[Paper](https://arxiv.org/abs/2612.22941v1) · [Repo](https://github.com/manyuan97/spar) · [Table 10, Figure 14](https://arxiv.org/html/2612.22941v1#S5.T10) · [Vision-language-action models](../topics.md#t-vla) · [↑ Index](#overview)

<a id="p-13120"></a>

## vla-hip

[vla-hip: Real-Time Vision-Language-Action Inference on an AMD APU with HIP Kernels and Reference-Gated Numerics](https://arxiv.org/abs/2612.13120v1) · 2026-12-08

| Metric | Benchmark |
|:---|:---|
| One step | Run a π₀.₅ policy on integrated graphics |
| Time | 1.586 s → [**129.4 ms**](https://arxiv.org/html/2612.13120v1#S6.T3) |
| Baseline | vla.cpp on 16 CPU threads |
| Setup | Ryzen AI Max+ 395, Radeon 8060S, BF16, two views and 50 actions |
| Method | Specialized HIP kernels fuse policy operations. An independent CPU implementation checks numerical agreement per model. |
| Trade-offs | Mean success across four LIBERO suites rose from 71.9% to 72.8%. PyTorch on the same integrated GPU took 442 ms. |
| Comparison | GPU versus CPU. |

[Paper](https://arxiv.org/abs/2612.13120v1) · [Repo](https://github.com/rocPAI-Forge/vla-hip) · [Tables 3 and 4](https://arxiv.org/html/2612.13120v1#S6.T3) · [Vision-language-action models](../topics.md#t-vla) · [↑ Index](#overview)

<a id="p-45377"></a>

## PodeRUA-2B

[PodeRUA: Pointing and Coding Turn Small VLMs into Robot-Use Agents](https://arxiv.org/abs/2612.45377v1) · 2026-12-28

| Metric | Benchmark |
|:---|:---|
| One step | Generate executable pointing and manipulation code |
| Time | 1.17 s → [**220 ms**](https://arxiv.org/html/2612.45377v1#S5.T4) |
| Baseline | Same model with 16-bit weights |
| Setup | RTX A6000, batch 1, greedy vLLM decoding, per replayed turn |
| Method | A smaller vocabulary and quantized weights reduce cost. Repeated program templates guide speculative decoding. |
| Trade-offs | LIBERO-PRO success moved from 58.5% to 58.3%. Successful LIBERO tasks accumulated about 600 ms of model time plus physical execution. |

[Paper](https://arxiv.org/abs/2612.45377v1) · [Table 4, Figure 6](https://arxiv.org/html/2612.45377v1#S5.T4) · [Robot agents and manipulation](../topics.md#t-rua) · [↑ Index](#overview)

<a id="p-07734"></a>

## LiteVA

[LiteVA: A Compact Task-Conditioned Vision-Action Policy for Real-Time Industrial Manipulation](https://arxiv.org/abs/2612.07734v1) · 2026-12-04

| Metric | Benchmark |
|:---|:---|
| One step | Produce a 50-action chunk on a Jetson |
| Time | 113.9 ms → [**14.2 ms**](https://arxiv.org/html/2612.07734v1#A7.p10.1) |
| Baseline | SmolVLA BF16 |
| Setup | Jetson AGX Orin, MAXN, TensorRT BF16, batch 1 |
| Method | A compact vision network uses task IDs from a production scheduler to predict whole action chunks. |
| Trade-offs | Includes about 6.45 ms of preprocessing. A separate 500-case RoboTwin comparison reports 78.5% versus 30.3% success. Requires a predefined task set. |

[Paper](https://arxiv.org/abs/2612.07734v1) · [Repo](https://github.com/aitu-tech/LiteVA) · [Appendix G, Tables 15–17, Figure 1](https://arxiv.org/html/2612.07734v1#A7.p10.1) · [Vision-language-action models](../topics.md#t-vla) · [↑ Index](#overview)

<a id="p-07966"></a>

## FAR

[A Simple World Action Model](https://arxiv.org/abs/2612.07966v1) · 2026-12-04

| Metric | Benchmark |
|:---|:---|
| One step | Generate an action chunk from a visual world model |
| Time | 46.74 ms → [**7.81 ms**](https://arxiv.org/html/2612.07966v1#S4.T5) |
| Baseline | Native eager execution |
| Setup | H100, LIBERO, I-JEPA-H, single example, end-to-end median |
| Method | CUDA Graphs and selective compilation reduce dispatch overhead. Fixed task conditioning moves offline. |
| Trade-offs | The model retains the original numerical precision. The lower 5.70 ms figure omits external preprocessing and postprocessing, which are included here. |

[Paper](https://arxiv.org/abs/2612.07966v1) · [Project](https://haodong2000.github.io/FAR) · [Table 5](https://arxiv.org/html/2612.07966v1#S4.T5) · [World models](../topics.md#t-world) · [↑ Index](#overview)

<a id="p-01383"></a>

## CUE-VLA

[CUE-VLA: Adaptive Reuse and Grounded Refinement for Efficient and Reliable Manipulation](https://arxiv.org/abs/2612.01383v1) · 2026-12-01

| Metric | Benchmark |
|:---|:---|
| One step | Select the next robot control action |
| Time | 35.74 ms → [**11.18 ms**](https://arxiv.org/html/2612.01383v1#S4.T2) |
| Baseline | TurboVLA with dense queries |
| Setup | RTX 4090, single example, 9,600 steps across 50 RoboTwin 2.0 tasks |
| Method | A gate requests full inference only when a new action may diverge from a corrected cached action. |
| Trade-offs | Mean success reached 91.00%, up 2.94 percentage points. The average includes skipped queries. A full query alone took 27.19 ms. |

[Paper](https://arxiv.org/abs/2612.01383v1) · [Repo](https://github.com/chelseaalex/CUEVLA) · [Table 2, abstract](https://arxiv.org/html/2612.01383v1#S4.T2) · [Vision-language-action models](../topics.md#t-vla) · [↑ Index](#overview)

<a id="p-16444"></a>

## FocalRoute

[FocalRoute: Where to Focus, What to Preserve for Visual Token Compression in Vision-Language-Action Models](https://arxiv.org/abs/2612.16444v1) · 2026-12-10

| Metric | Benchmark |
|:---|:---|
| One step | Infer manipulation commands from two views |
| Time | 27.39 ms → [**16.76 ms**](https://arxiv.org/html/2612.16444v1#S4.T1) |
| Baseline | π₀.₅ with all 512 visual tokens |
| Setup | RTX 4090, LIBERO, 128 visual tokens, full policy inference |
| Method | Routing keeps the 96 most relevant tokens and summarizes remaining context in 32 more. |
| Trade-offs | Mean success rose from 97.00% to 97.05%. Using 64 tokens took 15.57 ms with success falling to 95.60%. |

[Paper](https://arxiv.org/abs/2612.16444v1) · [Repo](https://github.com/leoboynju/focalroute) · [Table 1](https://arxiv.org/html/2612.16444v1#S4.T1) · [Vision-language-action models](../topics.md#t-vla) · [↑ Index](#overview)

<a id="p-06021"></a>

## Fast-RUA

[Fast-RUA: Post-Training a Real-Time Robot-Use Agent](https://arxiv.org/abs/2612.06021v1) · 2026-12-03

| Metric | Benchmark |
|:---|:---|
| One step | Return a complete tool call from a robot observation |
| Time | [**&lt; 1 s**](https://arxiv.org/html/2612.06021v1#S4.SS2.p2.1) |
| Baseline | PEAR and remote models, no precise matched time |
| Setup | Qwen3.8-27B, observation submission to tool call, device unspecified |
| Method | Resident Python tools handle geometry and kinematics. Post-training teaches the model to produce concise plans and tool calls. |
| Trade-offs | Held-out RoboLab success rose from 20.0% with the base model and tools to 50.8%. The upper bound excludes arm execution. |

[Paper](https://arxiv.org/abs/2612.06021v1) · [Repo](https://github.com/roboterax/Fast-RUA) · [§4.2, Figure 5d](https://arxiv.org/html/2612.06021v1#S4.SS2.p2.1) · [Robot agents and manipulation](../topics.md#t-rua) · [↑ Index](#overview)

<a id="p-24607"></a>

## Glancer

[Done or Gone Wrong, at a Glance: An Online Judge for Closed-Loop Embodied Agents](https://arxiv.org/abs/2612.24607v1) · 2026-12-15

| Metric | Benchmark |
|:---|:---|
| One step | Check a robot subtask for completion or failure |
| Time | 210.7 ms → [**29 ms**](https://arxiv.org/html/2612.24607v1#S3.T12) |
| Baseline | PyTorch judge at the same training resolution |
| Setup | One A800. Mean after warm-up with two new frames per camera, 256 × 256 budget or 384 × 384 for spatial queries. |
| Method | Cache overlapping video context and answer completion and failure questions with one model pass. |
| Trade-offs | A standalone accelerated check takes 52.4 ms. On RoboCerebra the training resolution loses 8.42 points of balanced accuracy against full resolution. |

[Paper](https://arxiv.org/abs/2612.24607v1) · [Repo](https://github.com/Jackie-Li-0228/Glancer) · [Table S12, two new frames](https://arxiv.org/html/2612.24607v1#S3.T12) · [Vision-language-action models](../topics.md#t-vla) · [↑ Index](#overview)
