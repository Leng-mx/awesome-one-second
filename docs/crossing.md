[Awesome One Second](../README.md#fields)

# Subsecond tasks

**43 complete tasks** with a baseline above one second and a reported result at or below one second. Inputs, devices and preprocessing can differ. Each project links to the exact conditions.

[Filter in explorer](https://leng-mx.github.io/awesome-one-second/#scope=Task&time=cross) · [Timing definitions](method.md#clock)

## 3D Reconstruction

| Project | Task | Baseline → Result | Links |
|:---|:---|---:|:---|
| [FlashSfM](fields/space.md#p-45186) | Train a 3D Gaussian scene from photos (warm start) | 349 s → [**950 ms**](https://arxiv.org/html/2612.45186v1#S4.T4) | [Paper](https://arxiv.org/abs/2612.45186v1) · [Repo](https://github.com/harryzhangzhx/FlashSfM) |
| [InstantGS](fields/space.md#p-29510) | Fit 3D Gaussians to posed images | 820 s → [**600 ms**](https://arxiv.org/html/2612.29510v1#S4.T1) | [Paper](https://arxiv.org/abs/2612.29510v1) · [Repo](https://github.com/jonggul2/InstantGS) |
| [TokenBrush](fields/space.md#p-13194) | Restyle a 3D Gaussian human avatar | 1793 s → [**710 ms**](https://arxiv.org/html/2612.13194v1#S4.T1) | [Paper](https://arxiv.org/abs/2612.13194v1) · [Project](https://visionary-laboratory.github.io/TokenBrush) |
| [SampleSplat](fields/space.md#p-34595) | Reconstruct a Gaussian scene from a single image | 3.20308 s → [**90.97 ms**](https://arxiv.org/html/2612.34595v1#S4.T5) | [Paper](https://arxiv.org/abs/2612.34595v1) |
| [SDFer](fields/space.md#p-07916) | Recover and query a 3D signed distance field | 3.42 s → [**116 ms**](https://arxiv.org/html/2612.07916v1#S4.SS1.p6.1) | [Paper](https://arxiv.org/abs/2612.07916v1) |
| [LiTE](fields/space.md#p-32394) | Complete a 3D scene from sparse LiDAR | 2.83 s → [**970 ms**](https://arxiv.org/html/2612.32394v1#A8.p2.1) | [Paper](https://arxiv.org/abs/2612.32394v1) · [Repo](https://github.com/Chandery/LiTE-LiDAR-Trajectory-Evolution) |

## Image Generation & Editing

| Project | Task | Baseline → Result | Links |
|:---|:---|---:|:---|
| [FoldGI](fields/image.md#p-22691) | Fit 2D Gaussians to an image | 2.6 s → [**220 ms**](https://arxiv.org/html/2612.22691v1#S4.T2) | [Paper](https://arxiv.org/abs/2612.22691v1) |
| [RnV](fields/image.md#p-12476) | Transfer makeup between portraits | 5.92 s → [**630 ms**](https://arxiv.org/html/2612.12476v1#S4.T3) | [Paper](https://arxiv.org/abs/2612.12476v1) · [Project](https://csbowei.github.io/RnV) |
| [One-Step Inversion](fields/image.md#p-17929) | Blend a foreground into a different visual style | 8.28 s → [**980 ms**](https://arxiv.org/html/2612.17929v1#S3.T1) | [Paper](https://arxiv.org/abs/2612.17929v1) |
| [ML-2DGS](fields/image.md#p-05695) | Fit 50,000 2D Gaussians to a new image | 1.0014 s → [**73.7 ms**](https://arxiv.org/html/2612.05695v1#S5.T3) | [Paper](https://arxiv.org/abs/2612.05695v1) |

## Video & World Models

| Project | Task | Baseline → Result | Links |
|:---|:---|---:|:---|
| [AXEL](fields/video.md#p-41284) | Generate 81 frames of 448p video | 2.01 s → [**720 ms**](https://arxiv.org/html/2612.41284v1#S3.T1) | [Paper](https://arxiv.org/abs/2612.41284v1) |

## Vision & OCR

| Project | Task | Baseline → Result | Links |
|:---|:---|---:|:---|
| [KU²OCR](fields/vision.md#p-39435) | Transcribe a page of historical Japanese cursive | 42.94706 s → [**722.08 ms**](https://arxiv.org/pdf/2612.39435v1#page=19) | [Paper](https://arxiv.org/abs/2612.39435v1) · [Project](https://ruiyangju.github.io/KU2OCR) |
| [EfficientStream](fields/vision.md#p-17232) | Answer a question about a live stream | 1.91 s → [**850 ms**](https://arxiv.org/html/2612.17232v1#S3.T2) | [Paper](https://arxiv.org/abs/2612.17232v1) |
| [screen2tex](fields/vision.md#p-32425) | Convert printed equations to LaTeX at p95 | 4.311 s → [**458 ms**](https://arxiv.org/html/2612.32425v1#S7.T10) | [Paper](https://arxiv.org/abs/2612.32425v1) · [Model](https://huggingface.co/wei2hu0/screen2tex-student-104m) |

## Human Motion

| Project | Task | Baseline → Result | Links |
|:---|:---|---:|:---|
| [RoomActor](fields/motion.md#p-08348) | Generate human motion from RGB-D and text | 2.2 s → [**120 ms**](https://arxiv.org/html/2612.08348v1#S3.T2) | [Paper](https://arxiv.org/abs/2612.08348v1) · [Project](https://jingong-chen.github.io/RoomActor/) |
| [PocketTAKE](fields/motion.md#p-20783) | Generate five seconds of full-body joint motion | 1.333 s → [**336.5 ms**](https://arxiv.org/html/2612.20783v1#S6.T7) | [Paper](https://arxiv.org/abs/2612.20783v1) · [Repo](https://github.com/ColddFlame/pockettakes) |

## Planning & Navigation

| Project | Task | Baseline → Result | Links |
|:---|:---|---:|:---|
| [Frozen Eyes](fields/planning.md#p-06637) | Plan a Push-T move between two images | 131.8 s → [**632 ms**](https://arxiv.org/html/2612.06637v1#S7.T9) | [Paper](https://arxiv.org/abs/2612.06637v1) |
| [DexReach](fields/planning.md#p-17331) | Plan a collision-free reach into a box | 14.55 s → [**600 ms**](https://arxiv.org/html/2612.17331v1#S6.T6) | [Paper](https://arxiv.org/abs/2612.17331v1) |
| [AMoMo](fields/planning.md#p-29449) | Predict a contact point and a 3D manipulation path | 3.91 s → [**352 ms**](https://arxiv.org/html/2612.29449v1#S4.SS2.SSS0.Px3.p1.1) | [Paper](https://arxiv.org/abs/2612.29449v1) · [Project](https://yubel426.github.io/AMoMo) |
| [FLINT](fields/planning.md#p-00757) | Solve arm trajectories around spherical obstacles | 3.15 s → [**41 ms**](https://arxiv.org/html/2612.00757v1#S7.T2) | [Paper](https://arxiv.org/abs/2612.00757v1) · [Project](https://roahmlab.github.io/FLINT/) |

## Speech & Audio

| Project | Task | Baseline → Result | Links |
|:---|:---|---:|:---|
| [PACT-TTS](fields/speech.md#p-43749) | Synthesize a complete long-form English passage | 6.83 s → [**630 ms**](https://arxiv.org/html/2612.43749v1#S4.T1) | [Paper](https://arxiv.org/abs/2612.43749v1) |

## Language Models & Agents

| Project | Task | Baseline → Result | Links |
|:---|:---|---:|:---|
| [Unwrite](fields/language.md#p-04321) | Remove a context record and answer a question | 1.42 s → [**370 ms**](https://arxiv.org/pdf/2612.04321v1#page=54) | [Paper](https://arxiv.org/abs/2612.04321v1) · [Repo](https://github.com/yihao-qiao/Unwrite) |

## Search & Retrieval

| Project | Task | Baseline → Result | Links |
|:---|:---|---:|:---|
| [RelScan](fields/retrieval.md#p-22760) | Query spatial relations in an indexed room | 8.8 s → [**0.8 ms**](https://arxiv.org/html/2612.22760v1#S7.SS4.p1.1) | [Paper](https://arxiv.org/abs/2612.22760v1) · [Repo](https://github.com/suhanpahari/RelScan) |
| [SFR](fields/retrieval.md#p-02064) | Retrieve documents for a multi-hop question | 2.7066 s → [**41.9 ms**](https://arxiv.org/html/2612.02064v1#S4.T1) | [Paper](https://arxiv.org/abs/2612.02064v1) |

## Developer Tools

| Project | Task | Baseline → Result | Links |
|:---|:---|---:|:---|
| [gpucc](fields/dev.md#p-gpucc) | Compile SQLite 3.47 from C to an object file | ≈ 3.8 s → [**≈ 60 ms**](https://github.com/kklemon/gpucc/blob/15c7fcf6ddff818b627531815f4acb3fce88c94c/README.md#L26-L37) | [Repo](https://github.com/kklemon/gpucc) |
| [Gouri](fields/dev.md#p-gouri) | Rebuild OpenPencil after a one-line change | 3.32 s → [**540 ms**](https://github.com/choism4/gouri/blob/5d91e970c6f0a42b2e5b0d236069a75df58c14a7/README.md#L57-L70) | [Repo](https://github.com/choism4/gouri) |

## Systems & Inference

| Project | Task | Baseline → Result | Links |
|:---|:---|---:|:---|
| [Moodist](fields/systems.md#p-45769) | Reshard 671B model weights across racks | 16.08 s → [**496 ms**](https://arxiv.org/html/2612.45769v1#S4.T3) | [Paper](https://arxiv.org/abs/2612.45769v1) · [Repo](https://github.com/facebookresearch/moodist) |
| [AgentENV](fields/systems.md#p-35218) | Start an executable sandbox for a coding agent | 3.22 s → [**590 ms**](https://arxiv.org/html/2612.35218v1#S8.SS2.SSS0.Px4.p1.1) | [Paper](https://arxiv.org/abs/2612.35218v1) |
| [Picobox](fields/systems.md#p-16603) | Clone a Python agent environment with 2 GB of live memory | 1.065 s → [**3.4 ms**](https://arxiv.org/html/2612.16603v1#S5.T3) | [Paper](https://arxiv.org/abs/2612.16603v1) · [Repo](https://github.com/picovm/picobox) |
| [MirrorDesk (Eidolon)](fields/systems.md#p-21689) | Fork a running desktop for a speculative GUI action | 2.8794 s → [**51.8 ms**](https://arxiv.org/html/2612.21689v1#S6.T2) | [Paper](https://arxiv.org/abs/2612.21689v1) |

## Electronic Design

| Project | Task | Baseline → Result | Links |
|:---|:---|---:|:---|
| [Multiport PCB Extraction](fields/eda.md#p-32981) | Extract PCB parasitics at eight frequencies | 35.985 s → [**537 ms**](https://arxiv.org/html/2612.32981v1#S5.T2) | [Paper](https://arxiv.org/abs/2612.32981v1) |

## Networking

| Project | Task | Baseline → Result | Links |
|:---|:---|---:|:---|
| [ICC-AIRMap-CA](fields/networks.md#p-02118) | Calibrate a radio map from 128 measurements | 1.1975 s → [**56.6 ms**](https://arxiv.org/html/2612.02118v1#S5.T2) | [Paper](https://arxiv.org/abs/2612.02118v1) |

## File Systems & Storage

| Project | Task | Baseline → Result | Links |
|:---|:---|---:|:---|
| [blsd](fields/storage.md#p-blsd) | List 100,000 files in long format and pipe the output | 5.35453 s → [**746.56 ms**](https://github.com/stolinski/blsd/blob/74ac3e258143ca48e1bbe8d625f668f3d75c143d/BENCHMARKS.md#L21-L35) | [Repo](https://github.com/stolinski/blsd) |

## Computational Imaging

| Project | Task | Baseline → Result | Links |
|:---|:---|---:|:---|
| [SegLite-CT](fields/imaging.md#p-32524) | Segment 117 structures in a whole-body CT | 13.5 s → [**550 ms**](https://arxiv.org/html/2612.32524v1#S3.T2) | [Paper](https://arxiv.org/abs/2612.32524v1) · [Repo](https://github.com/uw-rad-mitrp/seglite-ct) |
| [GenGR](fields/imaging.md#p-22206) | Build a continuous cardiac MRI from sparse slices | 17 s → [**270 ms**](https://arxiv.org/html/2612.22206v1#S4.T1) | [Paper](https://arxiv.org/abs/2612.22206v1) |
| [DRF](fields/imaging.md#p-43352) | Fuse panchromatic and multispectral satellite images | 25.49 s → [**71 ms**](https://arxiv.org/html/2612.43352v1#as1_A2.T1) | [Paper](https://arxiv.org/abs/2612.43352v1) · [Repo](https://github.com/KonmaKanSinPack/DRF-Pansharpening) |

## Scientific Computing

| Project | Task | Baseline → Result | Links |
|:---|:---|---:|:---|
| [STATE](fields/science.md#p-48897) | Estimate tsunami arrival times at 14 sites in the Banda Arc | 148.36 s → [**580 ms**](https://arxiv.org/html/2612.48897v1#S4.T2) | [Paper](https://arxiv.org/abs/2612.48897v1) |
| [AmoRET](fields/science.md#p-06445) | Infer a hot Jupiter’s atmosphere from a spectrum | ≈ 30 min → [**50 ms**](https://arxiv.org/html/2612.06445v1#S3.SS3.SSS3.p3.1) | [Paper](https://arxiv.org/abs/2612.06445v1) |
| [NG-RC](fields/science.md#p-07658) | Retrain a day-ahead electricity price forecaster | 86.33 s → [**720 ms**](https://arxiv.org/html/2612.07658v1#Sx2.T2) | [Paper](https://arxiv.org/abs/2612.07658v1) |
| [DABS](fields/science.md#p-22657) | Simulate 88 quarters of the French economy | 39.84 s → [**228 ms**](https://arxiv.org/html/2612.22657v1#S5.T4) | [Paper](https://arxiv.org/abs/2612.22657v1) |
| [Fit2Mix](fields/science.md#p-04974) | Forecast an unseen time series | 2.2336 s → [**66.8 ms**](https://arxiv.org/html/2612.04974v1#S6.SS3.p1.1) | [Paper](https://arxiv.org/abs/2612.04974v1) · [Repo](https://github.com/Oryxo/Fit2Mix) |

## Optimization

| Project | Task | Baseline → Result | Links |
|:---|:---|---:|:---|
| [deblais](fields/compute.md#p-10976) | Solve exact transport between two 100k-point sets | 770 s → [**662 ms**](https://arxiv.org/html/2612.10976v1#S12.T3) | [Paper](https://arxiv.org/abs/2612.10976v1) · [Repo](https://github.com/keckj/deblais) |
| [FrugalCube](fields/compute.md#p-07292) | Search for short solutions to a 3×3×3 cube | 15.9 s → [**890 ms**](https://arxiv.org/html/2612.07292v1#A3.T10) | [Paper](https://arxiv.org/abs/2612.07292v1) · [Repo](https://github.com/Kiyogen24/FrugalCube) |
