[Awesome One Second](../../README.md) / [All categories](../../README.md#fields) / Computational Imaging

<a id="overview"></a>

# Computational Imaging

Medical imaging, reconstruction and remote sensing.

**9 projects** · [Filter in explorer](https://leng-mx.github.io/awesome-one-second/#field=imaging) · [Timing definitions](../method.md#clock)

[MarisSim](#p-48631) · [COWLS U-Net](#p-48100) · [SegLite-CT](#p-32524) · [GenGR](#p-22206) · [S-GRS](#p-12525) · [DRF](#p-43352) · [Lensless Live](#p-38406) · [ADAPT](#p-08723) · [KPSplat](#p-26326)

<a id="p-48631"></a>

## MarisSim

[MarisSim: A Physics-Based Simulator for Coherent Forward-Looking Sonar Imaging](https://arxiv.org/abs/2612.48631v1) · 2026-12-30

| Metric | Benchmark |
|:---|:---|
| One step | Simulate a single-band forward-looking sonar ping |
| Time | [**6.45 ms**](https://arxiv.org/html/2612.48631v1#S4.T3) |
| Baseline | Other simulators use different ray counts |
| Setup | RTX 3090, 256 beams and 32 rays per beam. Median wall time across 30 calls after five warmups, including Python dispatch and readback. |
| Method | Trace acoustic paths with OptiX and combine their phases on the GPU to form the sonar image. |
| Trade-offs | The 95th percentile is 9.59 ms. The full tank replay traces 524,288 rays per ping and takes 300.4 ms. |

[Paper](https://arxiv.org/abs/2612.48631v1) · [Repo](https://github.com/wusuosi/MarisSim) · [Table 3, single-band wall time](https://arxiv.org/html/2612.48631v1#S4.T3) · [Numerical and physical simulation](../topics.md#t-sim) · [↑ Index](#overview)

<a id="p-48100"></a>

## COWLS U-Net

[Decomposition of COWLS strong gravitational lenses into lens, source, and field light with a U-Net](https://arxiv.org/abs/2612.48100v1) · 2026-12-30

| Metric | Benchmark |
|:---|:---|
| Stage | Separate lens, source and field light in a four-band JWST image |
| Time | [**8.5 ms**](https://arxiv.org/html/2612.48100v1#S5) |
| Baseline | Full gravitational lens modelling solves a larger problem |
| Setup | Reported inference per lens system on one GPU using four NIRCam bands. The timing statement does not specify the GPU model. |
| Method | Predict three light components and lens parameters in a shared U-Net trained on simulated observations. |
| Trade-offs | This is a first pass for selecting systems for detailed modelling. Faint sources and close neighbours can bias the estimates. |

[Paper](https://arxiv.org/abs/2612.48100v1) · [Section 5, inference time per system](https://arxiv.org/html/2612.48100v1#S5) · [Computational imaging and inverse problems](../topics.md#t-inverse) · [↑ Index](#overview)

<a id="p-32524"></a>

## SegLite-CT

[SegLite-CT: Resource-Efficient Whole-Body CT Segmentation](https://arxiv.org/abs/2612.32524v1) · 2026-12-19

| Metric | Benchmark |
|:---|:---|
| Full task | Segment 117 structures in a whole-body CT |
| Time | 13.5 s → [**550 ms**](https://arxiv.org/html/2612.32524v1#S3.T2) |
| Baseline | TotalSegmentator at 3 mm |
| Setup | One TITAN V 12 GB, 89 cases, 3 mm model, median end-to-end time per case |
| Method | A small dilated convolutional network processes the volume in one pass and avoids overlapping windows. |
| Trade-offs | Dice rose from 0.806 to 0.812 while boundary NSD fell from 0.933 to 0.902. Changes in field of view can affect normalization. |

[Paper](https://arxiv.org/abs/2612.32524v1) · [Repo](https://github.com/uw-rad-mitrp/seglite-ct) · [Table 2, Appendix E10](https://arxiv.org/html/2612.32524v1#S3.T2) · [CT imaging and segmentation](../topics.md#t-ct) · [↑ Index](#overview)

<a id="p-22206"></a>

## GenGR

[From Fitting to Sampling: Fast and Controllable Generative Gaussian Representations for Sparse Cardiac MRI](https://arxiv.org/abs/2612.22206v1) · 2026-12-14

| Metric | Benchmark |
|:---|:---|
| Full task | Build a continuous cardiac MRI from sparse slices |
| Time | 17 s → [**270 ms**](https://arxiv.org/html/2612.22206v1#S4.T1) |
| Baseline | Per-subject Gaussian fitting |
| Setup | 100 test subjects, alternating short-axis slices as input, inference device unspecified |
| Method | Learning a conditional distribution over Gaussian parameters lets the model sample a representation for a new scan directly. |
| Trade-offs | Held-out short-axis PSNR rose from 15.67 to 21.88 dB. CaLID achieved lower LPIPS, so the distortion and perceptual metrics favor different methods. |

[Paper](https://arxiv.org/abs/2612.22206v1) · [Table 1](https://arxiv.org/html/2612.22206v1#S4.T1) · [Magnetic resonance imaging](../topics.md#t-mri) · [↑ Index](#overview)

<a id="p-12525"></a>

## S-GRS

[Cross-Geometry Supervised Projection Learning for CT in Generalized Radon Space](https://arxiv.org/abs/2612.12525v1) · 2026-12-08

| Metric | Benchmark |
|:---|:---|
| Stage | Rebin 90 fan-beam CT views to 180 parallel views |
| Time | 637 s → [**69 ms**](https://arxiv.org/html/2612.12525v1#S4.T11) |
| Baseline | CoIL + GRS fitted per subject |
| Setup | RTX 4090, single slice, Fan90 to Parallel180, projection estimation only |
| Method | A model trained offline transforms new projection geometries into target sinograms in one pass. |
| Trade-offs | Downstream reconstruction PSNR rose from 34.81 to 36.98 dB. Acquisition and final reconstruction fall outside the projection time. |
| Comparison | Offline training versus per-case fitting. |

[Paper](https://arxiv.org/abs/2612.12525v1) · [Tables XI and I](https://arxiv.org/html/2612.12525v1#S4.T11) · [CT imaging and segmentation](../topics.md#t-ct) · [↑ Index](#overview)

<a id="p-43352"></a>

## DRF

[DRF: Deterministic Residual Flow for Few-Step Pansharpening](https://arxiv.org/abs/2612.43352v1) · 2026-12-27

| Metric | Benchmark |
|:---|:---|
| Full task | Fuse panchromatic and multispectral satellite images |
| Time | 25.49 s → [**71 ms**](https://arxiv.org/html/2612.43352v1#as1_A2.T1) |
| Baseline | DDIF with 500 sampling steps |
| Setup | WV3, 256 × 256, one GPU, batch 1 |
| Method | A deterministic residual flow predicts missing detail in one network call, replacing iterative diffusion. |
| Trade-offs | Two-step ResShift with the same backbone took 270 ms with spectral angle 2.7596 versus 2.7183 for DRF. Two-step DDIF took 142 ms. |

[Paper](https://arxiv.org/abs/2612.43352v1) · [Repo](https://github.com/KonmaKanSinPack/DRF-Pansharpening) · [Appendix efficiency Table 1](https://arxiv.org/html/2612.43352v1#as1_A2.T1) · [Remote sensing and image fusion](../topics.md#t-remote) · [↑ Index](#overview)

<a id="p-38406"></a>

## Lensless Live

[Lensless Live: Real-Time Imaging with an Off-the-Shelf Camera](https://arxiv.org/abs/2612.38406v1) · 2026-12-23

| Metric | Benchmark |
|:---|:---|
| Full task | Return a reconstructed lensless photograph |
| Time | [**738.52 ms**](https://arxiv.org/html/2612.38406v1#S4.T1) |
| Baseline | Prior iterative solvers without a matched device time |
| Setup | RTX 5080, center 512 × 512 crop, 159 frames, mean shutter request to server response |
| Method | After mask calibration, Wiener deconvolution feeds a diffusion restoration model distilled to one forward pass. |
| Trade-offs | Reconstruction took about 73 ms. Capture and JPEG transfer used 344 ms. Browser rendering follows the measured response. |
| Comparison | The endpoint is the server. |

[Paper](https://arxiv.org/abs/2612.38406v1) · [Table 1, §4.1](https://arxiv.org/html/2612.38406v1#S4.T1) · [Computational imaging and inverse problems](../topics.md#t-inverse) · [↑ Index](#overview)

<a id="p-08723"></a>

## ADAPT

[ADAPT: Adaptive Discrepancy Alignment for Pretraining-Free Test-Time Low-Dose CT Restoration](https://arxiv.org/abs/2612.08723v1) · 2026-12-05

| Metric | Benchmark |
|:---|:---|
| One step | Denoise successive low-dose CT slices |
| Time | 9.86 s → [**472 ms**](https://arxiv.org/html/2612.08723v1#A1.T3) |
| Baseline | ZS-N2N |
| Setup | RTX 5090, AAPM-Mayo, a subsequent slice in a sequence, 32 updates |
| Method | Denoising and registration weights carry over from the previous slice. Aligned residuals determine whether to borrow neighboring information. |
| Trade-offs | PSNR reached 36.63 dB. Including the initial central slice fit brings the average to 648 ms per slice. Higher-quality adaptive stopping took 11.07 s. |

[Paper](https://arxiv.org/abs/2612.08723v1) · [Repo](https://github.com/cv-cho/ADAPT) · [Supplementary Table S2, Table 3](https://arxiv.org/html/2612.08723v1#A1.T3) · [CT imaging and segmentation](../topics.md#t-ct) · [↑ Index](#overview)

<a id="p-26326"></a>

## KPSplat

[Projection-domain splatting for accelerating few-spoke radial MRI reconstruction](https://arxiv.org/abs/2612.26326v1) · 2026-12-16

| Metric | Benchmark |
|:---|:---|
| Full task | Reconstruct a 32 dB MRI frame from 13 radial spokes |
| Time | 720 ms → [**370 ms**](https://arxiv.org/html/2612.26326v1#S4.SS2.SSS1.p1.1) |
| Baseline | Toeplitz |
| Setup | RTX A6000, single frame, matched PSNR threshold |
| Method | Projection-domain accumulation of sparse radial samples avoids convolution on a full oversampled grid at every iteration. |
| Trade-offs | Several radial operators reached 34 dB after 512 iterations. The advantage disappears with more spokes, and GROG reached 30 dB sooner. |

[Paper](https://arxiv.org/abs/2612.26326v1) · [Figure 3, §4.2](https://arxiv.org/html/2612.26326v1#S4.SS2.SSS1.p1.1) · [Magnetic resonance imaging](../topics.md#t-mri) · [↑ Index](#overview)
