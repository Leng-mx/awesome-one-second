[Awesome One Second](../../README.md) / [All categories](../../README.md#fields) / Human Motion

<a id="overview"></a>

# Human Motion

Human pose, mesh refinement and motion synthesis.

**3 projects** · [Filter in explorer](https://leng-mx.github.io/awesome-one-second/#field=motion) · [Timing definitions](../method.md#clock)

[RoomActor](#p-08348) · [PocketTAKE](#p-20783) · [FastScoreHMR](#p-12390)

<a id="p-08348"></a>

## RoomActor

[RoomActor: Metric Human Motion from a Single Photograph and a Sentence](https://arxiv.org/abs/2612.08348v1) · 2026-12-04

| Metric | Benchmark |
|:---|:---|
| Full task | Generate human motion from RGB-D and text |
| Time | 2.2 s → [**120 ms**](https://arxiv.org/html/2612.08348v1#S3.T2) |
| Baseline | Single-view LINGO |
| Setup | RTX PRO 5000, HUMANISE test scenes, per motion |
| Method | A height map guides target localization before the model generates motion in meters. Training uses verified synthetic video. |
| Trade-offs | Single-view success rose from 50.9% to 74.4% with scanned depth. With depth estimated from RGB, the paper reports about 68%. |

[Paper](https://arxiv.org/abs/2612.08348v1) · [Project](https://jingong-chen.github.io/RoomActor/) · [Table 2, abstract](https://arxiv.org/html/2612.08348v1#S3.T2) · [Human motion generation](../topics.md#t-motion) · [↑ Index](#overview)

<a id="p-20783"></a>

## PocketTAKE

[PocketTAKE: Directing Whole-Body Motion in the Palm of Your Hand](https://arxiv.org/abs/2612.20783v1) · 2026-12-13

| Metric | Benchmark |
|:---|:---|
| Full task | Generate five seconds of full-body joint motion |
| Time | 1.333 s → [**336.5 ms**](https://arxiv.org/html/2612.20783v1#S6.T7) |
| Baseline | Same generator with DDIM64 |
| Setup | RTX 3060, fixed weights, DDIM16, median of 20 warm runs with conditioning ready |
| Method | The sampler reuses a four-frame body representation and cuts the sampling schedule from 64 to 16 steps. |
| Trade-offs | 3D foot sliding rose from 6.82% to 7.01% and reached 19.72% at eight steps. Starting with new text and including encoding took 471 ms at p50. |

[Paper](https://arxiv.org/abs/2612.20783v1) · [Repo](https://github.com/ColddFlame/pockettakes) · [Tables 7 and 3](https://arxiv.org/html/2612.20783v1#S6.T7) · [Human motion generation](../topics.md#t-motion) · [↑ Index](#overview)

<a id="p-12390"></a>

## FastScoreHMR

[Efficient 3D Human Mesh Recovery via Shortcut Score-Guided Diffusion](https://arxiv.org/abs/2612.12390v1) · 2026-12-08

| Metric | Benchmark |
|:---|:---|
| Stage | Refine a predicted 3D body mesh |
| Time | 50 ms → [**2.5 ms**](https://arxiv.org/html/2612.12390v1#S4.T3) |
| Baseline | ScoreHMR |
| Setup | 3DPW, HMR 2.0 initialization, incremental refinement time, device unspecified |
| Method | Short diffusion trajectories approximate repeated score-guided corrections on top of an existing pose estimator. |
| Trade-offs | PA-MPJPE increased from 51.1 to 51.4 mm. HMR 2.0 itself takes about 25 ms. Traditional SMPLify adds about a minute in the same table. |

[Paper](https://arxiv.org/abs/2612.12390v1) · [Table 3](https://arxiv.org/html/2612.12390v1#S4.T3) · [Human pose and mesh recovery](../topics.md#t-body) · [↑ Index](#overview)
