[Awesome One Second](../../README.md) / [All categories](../../README.md#fields) / Video & World Models

<a id="overview"></a>

# Video & World Models

Video generation, streaming, interactive worlds and codecs.

**10 projects** · [Filter in explorer](https://leng-mx.github.io/awesome-one-second/#field=video) · [Timing definitions](../method.md#clock)

[AXEL](#p-41284) · [TeleServe](#p-08979) · [SABER](#p-44427) · [Loxi-Edit](#p-12697) · [Relay Forcing](#p-43772) · [LynnReal Omni-Flash](#p-11071) · [StreamRender-H3](#p-39090) · [ClipFactor](#p-08177) · [LinearEWM](#p-10559) · [YiMu v1](#p-45409)

<a id="p-41284"></a>

## AXEL

[AXEL: Axial Attention with Centered Linear Compensation for Efficient Video Diffusion](https://arxiv.org/abs/2612.41284v1) · 2026-12-24

| Metric | Benchmark |
|:---|:---|
| Full task | Generate 81 frames of 448p video |
| Time | 2.01 s → [**720 ms**](https://arxiv.org/html/2612.41284v1#S3.T1) |
| Baseline | Three-step DMD |
| Setup | One H800, Wan 2.1 1.3B, 448 × 832, three steps |
| Method | Spatial and temporal axes use separate attention operations. A parallel branch captures long-range dependencies. |
| Trade-offs | VBench rose from 82.59 to 82.98. The undistilled 100-step model took 66.2 s. A three-step 14B backbone still took 4.98 s. |

[Paper](https://arxiv.org/abs/2612.41284v1) · [Table 1, §4.2](https://arxiv.org/html/2612.41284v1#S3.T1) · [Video generation](../topics.md#t-videogen) · [↑ Index](#overview)

<a id="p-08979"></a>

## TeleServe

[TeleServe: Serving Interactive Action-Conditioned World Models for Fast Visual Responses](https://arxiv.org/abs/2612.08979v1) · 2026-12-05

| Metric | Benchmark |
|:---|:---|
| One step | Show the effect of a user action in a video world |
| Time | 5.74 s → [**1.051 s**](https://arxiv.org/html/2612.08979v1#S5.T1) |
| Baseline | TurboServe |
| Setup | 4 × H100, 24 sessions, real interaction traces, ordered playback at 12 fps, median action-to-display latency |
| Method | Bounded lookahead, separate denoising and cache updates, and scheduling at sampling boundaries prioritize new actions. |
| Trade-offs | The p95 fell from 73.052 s to 1.648 s. Generation itself finished in 458 ms. Ordered playback accounts for the remaining wait. |
| Comparison | The result includes playback. |

[Paper](https://arxiv.org/abs/2612.08979v1) · [Table 1, realistic workload](https://arxiv.org/html/2612.08979v1#S5.T1) · [World models](../topics.md#t-world) · [↑ Index](#overview)

<a id="p-44427"></a>

## SABER

[SABER: Hierarchical Macro-to-Micro 2D Sprite Animation via Programmatic Block Editing and Palette-Aligned Pixel Refinement](https://arxiv.org/abs/2612.44427v1) · 2026-12-28

| Metric | Benchmark |
|:---|:---|
| Full task | Animate a pixel-art sprite from a text prompt |
| Time | 30 s–1 min → [**1.17 s**](https://arxiv.org/html/2612.44427v1#S7.p3.1) |
| Baseline | PixelLab v2 cloud API, 30–60 s |
| Setup | One RTX 3090, quantized 8B, 44 animations, batch 1, median of three runs |
| Method | A vision-language model programs large motions before a refinement pass adjusts colors and transparent edges within a discrete palette. |
| Trade-offs | Quantization changed the animation score from 50.92 to 50.03. The smaller 2B model took 510 ms. |
| Comparison | Remote API range versus local inference. |

[Paper](https://arxiv.org/abs/2612.44427v1) · [Table 3, §7, footnote 5](https://arxiv.org/html/2612.44427v1#S7.p3.1) · [Character animation](../topics.md#t-animation) · [↑ Index](#overview)

<a id="p-12697"></a>

## Loxi-Edit

[Loxi-Edit: Real-Time Reference-Guided Character Replacement for Live Video Streams](https://arxiv.org/abs/2612.12697v1) · 2026-12-08

| Metric | Benchmark |
|:---|:---|
| One step | Replace an actor in a live video stream |
| Time | [**397 ms**](https://arxiv.org/html/2612.12697v1#S4.F6) |
| Baseline | Offline clip editors without comparable live timings |
| Setup | 4 × RTX PRO 6000, 480 × 832, 24 fps input, mean steady-state frame latency |
| Method | Attention uses aligned driving frames and a short history. Four denoising steps run in two stages alongside dedicated codec work. |
| Trade-offs | Grouping four frames adds about 125 ms of buffering to 272 ms of processing. Throughput reaches 41 fps while viewers wait nearly 0.4 s. |

[Paper](https://arxiv.org/abs/2612.12697v1) · [Repo](https://github.com/Soul-AILab/Loxi-Edit) · [Figure 6, Table 9](https://arxiv.org/html/2612.12697v1#S4.F6) · [Video editing](../topics.md#t-videoedit) · [↑ Index](#overview)

<a id="p-43772"></a>

## Relay Forcing

[Relay Forcing: Real-Time Streaming Video Generation at 1.58 NFE](https://arxiv.org/abs/2612.43772v1) · 2026-12-27

| Metric | Benchmark |
|:---|:---|
| One step | Apply a new control to a streaming video chunk |
| Time | 1.36 s → [**440 ms**](https://arxiv.org/html/2612.43772v1#S4.T1) |
| Baseline | ReWorld-5B |
| Setup | One H200, Wan2.2-TI2V-5B, 960 × 544, 15 s test, generation and decoding of one chunk |
| Method | A teacher trained for streaming produces short consecutive chunks. Distillation reduces sampling steps. |
| Trade-offs | The result is the minimum delay before controls take effect. Sustained throughput is 27.3 fps. A 22B backbone increases chunk latency to 950 ms. |

[Paper](https://arxiv.org/abs/2612.43772v1) · [Repo](https://github.com/mvp-ai-lab/Relay-Forcing) · [Table 1](https://arxiv.org/html/2612.43772v1#S4.T1) · [World models](../topics.md#t-world) · [↑ Index](#overview)

<a id="p-11071"></a>

## LynnReal Omni-Flash

[LynnReal-Omni 2.0: Scaling Agentic Multimodal Video Models with a Director LLM for 1080p Film Production and World Interaction](https://arxiv.org/abs/2612.11071v1) · 2026-12-07

| Metric | Benchmark |
|:---|:---|
| Full task | Generate and decode 22 frames at 540p |
| Time | 959 ms → [**479 ms**](https://arxiv.org/html/2612.11071v1#A2.T13) |
| Baseline | Standard variant of the same model |
| Setup | One H100, warm start, matched frame count and canvas |
| Method | Distillation reduces denoising to three passes. A lightweight VAE shortens decoding. |
| Trade-offs | Memory fell from 53.9 to 46.4 GiB. A five-second 768p clip still takes 7.661 s. |

[Paper](https://arxiv.org/abs/2612.11071v1) · [Repo](https://github.com/LynnReal-AI/LynnReal) · [Appendix B, Table 13](https://arxiv.org/html/2612.11071v1#A2.T13) · [Video generation](../topics.md#t-videogen) · [↑ Index](#overview)

<a id="p-39090"></a>

## StreamRender-H3

[StreamRender-H3: Interactive Coding Worlds with Real-time Streaming Diffusion Render](https://arxiv.org/abs/2612.39090v1) · 2026-12-23

| Metric | Benchmark |
|:---|:---|
| Stage | Denoise a driving simulation from engine semantics |
| Time | 799.66 ms → [**217.96 ms**](https://arxiv.org/html/2612.39090v1#S6.p1.1) |
| Baseline | Native PyTorch |
| Setup | 8 × GB200, two DiT denoising passes per streaming step, Sol-Engine |
| Method | Sequence-parallel attention, reusable KV buffers and metadata, and shape-specific kernels reduce overhead. |
| Trade-offs | The timing covers two denoising passes on eight GPUs. It omits the display queue. |

[Paper](https://arxiv.org/abs/2612.39090v1) · [Repo](https://github.com/NVlabs/Sana/tree/sol-engine/models/streamrender_h3) · [§6, Figure 13](https://arxiv.org/html/2612.39090v1#S6.p1.1) · [Video generation](../topics.md#t-videogen) · [↑ Index](#overview)

<a id="p-08177"></a>

## ClipFactor

[ClipFactor: Generative Video Compression with Shared Appearance and Compact Motion Latents](https://arxiv.org/abs/2612.08177v1) · 2026-12-04

| Metric | Benchmark |
|:---|:---|
| Amortized | Decode low-bitrate 1080p video per frame |
| Time | 534 ms → [**98 ms**](https://arxiv.org/html/2612.08177v1#S4.T4) |
| Baseline | YODA |
| Setup | One RTX PRO 6000, average decode cost per frame in groups of 16 |
| Method | The center frame stores shared appearance. Compact 3D spatiotemporal features represent changes. |
| Trade-offs | GVC1D took 195 ms in the same table. Dependencies on reference frames make this figure unsuitable for estimating live startup delay. |
| Comparison | Cost is averaged over a group. |

[Paper](https://arxiv.org/abs/2612.08177v1) · [Table 4](https://arxiv.org/html/2612.08177v1#S4.T4) · [Video coding and delivery](../topics.md#t-video) · [↑ Index](#overview)

<a id="p-10559"></a>

## LinearEWM

[LinearEWM: Linear-Time Action-Conditioned Embodied World Model as Robot Simulator](https://arxiv.org/abs/2612.10559v1) · 2026-12-07

| Metric | Benchmark |
|:---|:---|
| Full task | Predict 40 video frames from robot actions |
| Time | [**≈ 1 s**](https://arxiv.org/html/2612.10559v1#S1.p3.1) |
| Baseline | Full-attention world models without a matched timing |
| Setup | One RTX 4090, 480p, four distilled steps, approximate time |
| Method | Linear-time state updates process long histories while retaining cross-view information. Distillation reduces generation to four steps. |
| Trade-offs | The estimate applies to this short clip. Long robot rollouts still take tens of seconds. |

[Paper](https://arxiv.org/abs/2612.10559v1) · [§1, Figure 3, §4.4](https://arxiv.org/html/2612.10559v1#S1.p3.1) · [World models](../topics.md#t-world) · [↑ Index](#overview)

<a id="p-45409"></a>

## YiMu v1

[YiMu: Direct Your Avatar in Real Time with Versatile Control](https://arxiv.org/abs/2612.45409v1) · 2026-12-28

| Metric | Benchmark |
|:---|:---|
| First output | Start a live avatar stream at 768p |
| Time | [**900 ms**](https://arxiv.org/html/2612.45409v1#S5.SS0.SSS0.Px3.p1.1) |
| Baseline | Longer denoising schedules without parallel decoding |
| Setup | 1344 × 768, 24 fps, four denoising steps per chunk and eight-way sequence parallelism. GPU model unspecified in the timing section. |
| Method | Use FP8 projections and communication, BF16 attention and parallel frame decoding. |
| Trade-offs | The 900 ms figure is the renderer’s time to first output. Later gestures and edits wait for chunk boundaries about 708 ms apart. |

[Paper](https://arxiv.org/abs/2612.45409v1) · [§5, Parallel inference](https://arxiv.org/html/2612.45409v1#S5.SS0.SSS0.Px3.p1.1) · [Digital humans and avatars](../topics.md#t-avatar) · [↑ Index](#overview)
