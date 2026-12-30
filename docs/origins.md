[Awesome One Second](../README.md#fields) / [Reproduction](lab.md)

# Benchmark comparisons

<a id="photo"></a>

## 3D reconstruction

| Project | Required input | Output | Time | Conditions |
|:---|:---|:---|---:|:---|
| [FlashSfM](fields/space.md#p-45186) | Photo files | Trained Gaussian scene | [**950 ms**](https://arxiv.org/html/2612.45186v1#S4.T4) | Warm RTX 4090, 13 scenes |
| [InstantGS](fields/space.md#p-29510) | Photos, poses and initial points | Trained Gaussian scene | [**600 ms**](https://arxiv.org/html/2612.29510v1#S4.T1) | RTX 5090, nine Mip-NeRF 360 scenes |
| [SpanSfM](fields/space.md#p-spansfm) | Photos and camera intrinsics | Camera poses and a colored point cloud | [**1.847 s**](https://github.com/Leng-mx/SpanSfM/blob/8ededd9a184532a3354485581c2ccac3c1fc51c8/benchmarks/results/README.md#latency) | Shared A100, 55 scenes |

These benchmarks use different scene sets and hardware. Their times cannot be added to estimate a complete pipeline.

### FlashSfM

[Table IV](https://arxiv.org/html/2612.45186v1#S4.T4) · [Timing protocol](https://arxiv.org/html/2612.45186v1#S4.SS1.p5.1)

| Configuration | SfM | Training | Total | PSNR ↑ | LPIPS ↓ |
|:---|---:|---:|---:|---:|---:|
| GLOMAP + InstantGS | 348 s | 840 ms | 349 s | 26.86 | 0.224 |
| Fastest | 360 ms | 590 ms | **950 ms** | 26.87 | 0.233 |
| Fine | 590 ms | 1.22 s | 1.81 s | 27.41 | 0.210 |

Same-scene warmup caches images. First reads of three new scenes added 0.1–0.3 s. First use of the process added roughly 0.5 s plus Python startup. Tuning and evaluation scenes overlap.

### InstantGS

[Table 1](https://arxiv.org/html/2612.29510v1#S4.T1) · [Setup](https://arxiv.org/html/2612.29510v1#S4.SS1)

| Configuration | Training | PSNR ↑ |
|:---|---:|---:|
| Original 3DGS | 820 s | 27.55 dB |
| LiteGS | 29.5 s | 27.57 dB |
| InstantGS fast | **600 ms** | 27.32 dB |
| InstantGS quality | 2.41 s | 28.17 dB |

The two presets are separate runs. SfM and about 4 ms of structure tensor precomputation fall outside the training time.

<a id="registration"></a>

### SpanSfM

[Upstream runs](https://github.com/Leng-mx/SpanSfM/blob/8ededd9a184532a3354485581c2ccac3c1fc51c8/benchmarks/results/README.md) · [Scene CSV](../data/lab/span.csv) · [Reanalysis](lab.md#span)

![Distribution of median scene times by dataset. Solid blue points denote complete registration and hollow orange points denote missing cameras.](../assets/span.svg)

| Budget | Median within budget | Within budget with every image registered | All three runs within budget |
|---:|---:|---:|---:|
| 1 s | 14 / 55 | **8 / 55** | 13 / 55 |
| 2 s | 37 / 55 | 20 / 55 | 34 / 55 |
| 3 s | 50 / 55 | **32 / 55** | 48 / 55 |
| 5 s | 53 / 55 | 34 / 55 | 53 / 55 |

The median scene took 1.571 s. Across all scenes, 10,173 of 10,305 images registered. Only 36 of 55 scenes registered every image. The ETH3D `meadow` scene took about 440 ms with 5 of 15 images registered. Registration alone cannot establish pose accuracy.

On a [separate nine-scene training split](https://github.com/Leng-mx/SpanSfM/blob/8ededd9a184532a3354485581c2ccac3c1fc51c8/README.md), GLOMAP took 624.81 s with 1,694 of 1,694 images registered. SpanSfM took 1.95 s with 1,683 registered. Matching strategies differ.

<a id="pen"></a>

## Pen spinning

[Jiayi Weng’s article](https://trinkle23897.github.io/beating-neural-nets/) · [English appendix](https://trinkle23897.github.io/beating-neural-nets/#en-appendix-unitree) · [Policy and evaluator](https://github.com/Trinkle23897/beating-neural-nets/tree/bbf62bc062c414a93d293769867ca0a9adfae2ae/unitree) · [Reproduction](lab.md#pen)

| Quantity | Value |
|:---|:---|
| Published / amended | 24 / 28 December 2026 |
| Policy | 365-byte loop, eight poses, 22 joint targets per pose |
| Change | Pen diameter from 16 to 17.6 mm |
| Author timing | **1.3 s** to read eight seconds of simulated motion, recompute joint angles and write code |
| Outside the timer | Policy search, motion capture and 60 s of evaluation |
| Author result, 1,024 thick-pen trials | 84.9% → 90.1% |
| Independent extension, 1,024 pairs | 873 / 1,024 → 905 / 1,024, **+3.125 percentage points** |

![Among 1,024 paired drops, only the new grip passed 71 times, only the original passed 39 times, both passed 834 times and both failed 80 times.](../assets/pen.svg)

The independent trials compare the two published policies. The adaptation script and its 1.3 s runtime were not independently reproduced.
