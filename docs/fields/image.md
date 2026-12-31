[Awesome One Second](../../README.md) / [All categories](../../README.md#fields) / Image Generation & Editing

<a id="overview"></a>

# Image Generation & Editing

Synthesis, style transfer, colorization and image fitting.

**9 projects** · [Filter in explorer](https://leng-mx.github.io/awesome-one-second/#field=image) · [Timing definitions](../method.md#clock)

[Crumple](#p-47361) · [FoldGI](#p-22691) · [DreamLite2](#p-12225) · [RnV](#p-12476) · [One-Step Inversion](#p-17929) · [PixelPrism](#p-27478) · [ColorMF](#p-46793) · [ML-2DGS](#p-05695) · [GaussLM](#p-03592)

<a id="p-47361"></a>

## Crumple

[Photorealism Is Overrated: Cheap 2.5D Synthesis Matches Path-Traced Rendering for SKU Recognition from Thumbnails](https://arxiv.org/abs/2612.47361v1) · 2026-12-29

| Metric | Benchmark |
|:---|:---|
| Full task | Render 14 matched training views from a product thumbnail |
| Time | 16 s → [**3.6 s**](https://arxiv.org/html/2612.47361v1#S5.SS2.SSS0.Px1.p1.1) |
| Baseline | Path tracing the same sheets |
| Setup | Blender rasterization and path tracing with identical crumpled sheets and viewpoints, including startup. The rendering setup uses a Tesla T4. |
| Method | Deform a textured sheet from the product silhouette and rasterize it under varied lights and rotations. |
| Trade-offs | This is the whole 14-view set. The path-traced images give the DINOv3 classifier a 0.1 percentage point advantage over five seeds. |

[Paper](https://arxiv.org/abs/2612.47361v1) · [Repo](https://github.com/snap2insight/sku-render-bench) · [Section 5.2, matched renderers](https://arxiv.org/html/2612.47361v1#S5.SS2.SSS0.Px1.p1.1) · [Retail product recognition](../topics.md#t-retail) · [↑ Index](#overview)

<a id="p-22691"></a>

## FoldGI

[FoldGI: Folding Iterative Optimization into Feedforward Prediction and Learned Refinement for Fast 2D Gaussian Image Representation](https://arxiv.org/abs/2612.22691v1) · 2026-12-14

| Metric | Benchmark |
|:---|:---|
| Full task | Fit 2D Gaussians to an image |
| Time | 2.6 s → [**220 ms**](https://arxiv.org/html/2612.22691v1#S4.T2) |
| Baseline | GaussianImage-RS, 1,250 iterations |
| Setup | RTX 4090, 24 Kodak images at 768 × 512, K = 8 |
| Method | A feed-forward model initializes the Gaussians and a learned update rule refines them in eight rounds. |
| Trade-offs | PSNR moved from 35.01 to 35.00 dB and LPIPS from 0.056 to 0.033. On CLIC images with a 2,048-pixel long edge, time rose to 840 ms. |

[Paper](https://arxiv.org/abs/2612.22691v1) · [Table 2, §4.3](https://arxiv.org/html/2612.22691v1#S4.T2) · [Gaussian splatting and rendering](../topics.md#t-gs) · [↑ Index](#overview)

<a id="p-12225"></a>

## DreamLite2

[DreamLite2: Efficient On-Device Image Generation and Editing with Hybrid Diffusion Transformer](https://arxiv.org/abs/2612.12225v1) · 2026-12-08

| Metric | Benchmark |
|:---|:---|
| Full task | Generate a 1024 × 1024 image on an iPhone |
| Time | [**1.926 s**](https://arxiv.org/html/2612.12225v1#S5.T6) |
| Baseline | No complete prior-model time on the same device |
| Setup | iPhone 17 Pro, four steps, end to end, 1,791 MiB peak memory |
| Method | A 390M-parameter hybrid attention backbone supports generation and editing with fewer denoising steps and a cheaper decoder. |
| Trade-offs | Denoising alone took 953 ms. Editing with one reference took 2.782 s and with four references took 5.333 s. |

[Paper](https://arxiv.org/abs/2612.12225v1) · [Project](https://echrao.github.io/DreamLite2/) · [Table 6](https://arxiv.org/html/2612.12225v1#S5.T6) · [Text-to-image generation](../topics.md#t-t2i) · [↑ Index](#overview)

<a id="p-12476"></a>

## RnV

[Reconstruct and Verify: One-Step Diffusion for High-Fidelity Makeup Transfer](https://arxiv.org/abs/2612.12476v1) · 2026-12-08

| Metric | Benchmark |
|:---|:---|
| Full task | Transfer makeup between portraits |
| Time | 5.92 s → [**630 ms**](https://arxiv.org/html/2612.12476v1#S4.T3) |
| Baseline | ART-Qwen on the same backbone |
| Setup | A800 80 GB, 512 × 512, one pair at a time, warm mean over ten pairs |
| Method | Separate constraints on makeup detail and identity allow a single Qwen-Image evaluation to replace 40. |
| Trade-offs | MSim-G increased from 7.10 to 9.28 while IDSim-G fell from 9.47 to 9.32. At 1024 × 1024, inference took 2.37 s. |

[Paper](https://arxiv.org/abs/2612.12476v1) · [Project](https://csbowei.github.io/RnV) · [Table 3, Appendix B](https://arxiv.org/html/2612.12476v1#S4.T3) · [Image editing and colorization](../topics.md#t-editing) · [↑ Index](#overview)

<a id="p-17929"></a>

## One-Step Inversion

[Fast Cross-Domain Image Composition via One-Step Inversion](https://arxiv.org/abs/2612.17929v1) · 2026-12-11

| Metric | Benchmark |
|:---|:---|
| Full task | Blend a foreground into a different visual style |
| Time | 8.28 s → [**980 ms**](https://arxiv.org/html/2612.17929v1#S3.T1) |
| Baseline | AIComposer |
| Setup | RTX 3090, 1024 × 1024, mean per image on the extended cross-domain test set |
| Method | A learned one-step inverter aligns content and style before a frozen SANA-Sprint model composes the image. |
| Trade-offs | CLIP-T rose from 29.08 to 29.70 and PSNR fell from 29.32 to 28.51 dB. The mean gives no tail-latency guarantee. |

[Paper](https://arxiv.org/abs/2612.17929v1) · [Table 1, §4.1](https://arxiv.org/html/2612.17929v1#S3.T1) · [Image editing and colorization](../topics.md#t-editing) · [↑ Index](#overview)

<a id="p-27478"></a>

## PixelPrism

[PixelPrism: Efficient High-Res Pixel Diffusion with High-Fidelity Preview](https://arxiv.org/abs/2612.27478v1) · 2026-12-16

| Metric | Benchmark |
|:---|:---|
| Full task | Generate a 1K image consistent with its preview |
| Time | 3.91 s → [**1.89 s**](https://arxiv.org/html/2612.27478v1#S4.T1) |
| Baseline | DeCo at 1024 × 1024 |
| Setup | A100, batch 1, G10k, 1024 × 1024 |
| Method | The backbone stays on a 512 grid. A small branch adds high-frequency detail at each step and reuses the preview. |
| Trade-offs | Preview consistency rose from 14.89 to 36.99 dB. Running the branch for only the last seven steps took 1.33 s at some cost to local detail. |

[Paper](https://arxiv.org/abs/2612.27478v1) · [Table 1, Figure 6](https://arxiv.org/html/2612.27478v1#S4.T1) · [Text-to-image generation](../topics.md#t-t2i) · [↑ Index](#overview)

<a id="p-46793"></a>

## ColorMF

[One Step, Many Colors: Pixel Mean Flows for Diverse Image Colorization](https://arxiv.org/abs/2612.46793v1) · 2026-12-29

| Metric | Benchmark |
|:---|:---|
| Amortized | Colorize a grayscale image |
| Time | 2.72 s → [**2.5 ms**](https://arxiv.org/html/2612.46793v1#A3.T13) |
| Baseline | CtrlColor, 20 steps, batch 8 |
| Setup | RTX 4090, 256 × 256, ColorMF-B+D, BF16, per image in a batch of 64 |
| Method | A single pass maps luminance and random noise to chrominance. Changing the noise produces alternative colorizations. |
| Trade-offs | CLIP distance approaches deterministic DDColor. Inception FID trails by 0.42. Single-image latency requires a separate measurement. |
| Comparison | Batch sizes differ, 8 versus 64. |

[Paper](https://arxiv.org/abs/2612.46793v1) · [Repo](https://github.com/AdelZakirov/ColorMF) · [Table 13, abstract](https://arxiv.org/html/2612.46793v1#A3.T13) · [Image editing and colorization](../topics.md#t-editing) · [↑ Index](#overview)

<a id="p-05695"></a>

## ML-2DGS

[ML-2DGS: Real-Time 2D Gaussian Image Fitting for Individual Targets via Learned Gradient Dynamics](https://arxiv.org/abs/2612.05695v1) · 2026-12-03

| Metric | Benchmark |
|:---|:---|
| Full task | Fit 50,000 2D Gaussians to a new image |
| Time | 1.0014 s → [**73.7 ms**](https://arxiv.org/html/2612.05695v1#S5.T3) |
| Baseline | Fast-2DGS refinement and rendering |
| Setup | RTX 4090, all 44 Image-GS images at 512 × 512, eight rounds |
| Method | After content-aware initialization, a shared network uses rendering gradients to predict Gaussian parameter updates. |
| Trade-offs | PSNR changed from 35.396 to 34.639 dB and LPIPS-A from 0.0250 to 0.0206. The baseline excludes its prior network. A 50-round variant took 895.1 ms. |

[Paper](https://arxiv.org/abs/2612.05695v1) · [Table III](https://arxiv.org/html/2612.05695v1#S5.T3) · [Gaussian splatting and rendering](../topics.md#t-gs) · [↑ Index](#overview)

<a id="p-03592"></a>

## GaussLM

[GaussLM: Real-Time 2D Gaussian Image Fitting by Learned Levenberg-Marquardt Steps on Exact Per-Gaussian Curvature](https://arxiv.org/abs/2612.03592v1) · 2026-12-02

| Metric | Benchmark |
|:---|:---|
| Full task | Fit 30,000 2D Gaussians to a single image |
| Time | budget 1 s → [**17 ms**](https://arxiv.org/html/2612.03592v1#S5.T2) |
| Baseline | Fast 2DGS optimization budget |
| Setup | RTX 4090, 512 × 512 Kodak crops, five steps measured at 16–17 ms |
| Method | Per-Gaussian curvature, learned damping and step sizes prioritize regions with large residuals. |
| Trade-offs | Kodak PSNR reached 37.47 dB versus 33.79 dB under a 1 s budget. Only the new timing includes initialization and rendering. |
| Comparison | The baseline is a time budget. |

[Paper](https://arxiv.org/abs/2612.03592v1) · [Table II](https://arxiv.org/html/2612.03592v1#S5.T2) · [Gaussian splatting and rendering](../topics.md#t-gs) · [↑ Index](#overview)
