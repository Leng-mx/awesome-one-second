<img align="right" width="64" height="64" src="assets/mark.svg" alt="">

# Awesome One Second

A curated list of papers and projects that cut latency to milliseconds or a few seconds.

**[Explore the list](https://leng-mx.github.io/awesome-one-second/)** · [Watch the film · 78s](https://leng-mx.github.io/awesome-one-second/#film=1) · [Latency map](https://leng-mx.github.io/awesome-one-second/#view=map) · [Compare 3D](https://leng-mx.github.io/awesome-one-second/#compare=45186,29510,spansfm)

[Latest additions](docs/recent.md) · [Subsecond tasks](docs/crossing.md) · [CSV](data/projects.csv) · [Contribute](CONTRIBUTING.md)

**156** projects · **19** categories · [12 added on 31 Dec 2026](https://leng-mx.github.io/awesome-one-second/#batch=2026-12-31)

<a id="fields"></a>

## Contents

- **Vision** · [3D Reconstruction](#cat-space) · [Image Generation & Editing](#cat-image) · [Video & World Models](#cat-video) · [Vision & OCR](#cat-vision)
- **Robotics** · [Human Motion](#cat-motion) · [Robot Manipulation](#cat-robot) · [Planning & Navigation](#cat-planning)
- **Language** · [Speech & Audio](#cat-speech) · [Language Models & Agents](#cat-language) · [Search & Retrieval](#cat-retrieval)
- **Engineering** · [Developer Tools](#cat-dev) · [Systems & Inference](#cat-systems) · [Electronic Design](#cat-eda) · [Networking](#cat-networks) · [File Systems & Storage](#cat-storage)
- **Science** · [Computational Imaging](#cat-imaging) · [Scientific Computing](#cat-science) · [Optimization](#cat-compute) · [Geospatial Analysis](#cat-geo)

Project names link to setup details. Results link to original measurements. [Timing guide](docs/method.md#clock)

<a id="cat-space"></a>

## 3D Reconstruction

| Project | Task | Baseline → Result | Links |
|:---|:---|---:|:---|
| [NeRF plane reader](docs/fields/space.md#p-49149) | Locate an object in a trained Tri-MipRF scene | 449.7 ms → [**11.5 ms**](https://arxiv.org/html/2612.49149v1#A1.T3) | [Paper](https://arxiv.org/abs/2612.49149v1) |
| [Afterfield](docs/fields/space.md#p-afterfield) | Display the first Gaussian map after starting an iPhone scan `First output` | [**170 ms**](https://github.com/Sixxxb/Afterfield/blob/256cd9938e43d39c3a8e4ed17c18b9ab03bae096/README.md#L85-L95) | [Repo](https://github.com/Sixxxb/Afterfield) |
| [FlashSfM](docs/fields/space.md#p-45186) | Train a 3D Gaussian scene from photos (warm start) | 349 s → [**950 ms**](https://arxiv.org/html/2612.45186v1#S4.T4) | [Paper](https://arxiv.org/abs/2612.45186v1) · [Repo](https://github.com/harryzhangzhx/FlashSfM) |
| [InstantGS](docs/fields/space.md#p-29510) | Fit 3D Gaussians to posed images | 820 s → [**600 ms**](https://arxiv.org/html/2612.29510v1#S4.T1) | [Paper](https://arxiv.org/abs/2612.29510v1) · [Repo](https://github.com/jonggul2/InstantGS) |
| [SpanSfM](docs/fields/space.md#p-spansfm) | Recover poses and a point cloud from calibrated photos | [**1.847 s**](https://github.com/Leng-mx/SpanSfM/blob/8ededd9a184532a3354485581c2ccac3c1fc51c8/benchmarks/results/README.md#latency) | [Repo](https://github.com/Leng-mx/SpanSfM) |
| [4K4World](docs/fields/space.md#p-01299) | Build a 4K novel-view scene from sparse photos | 226.57 s → [**2.16 s**](https://arxiv.org/html/2612.01299v1#S4.T2) | [Paper](https://arxiv.org/abs/2612.01299v1) · [Project](https://weiyixue999.github.io/4K4World.github.io/) |
| [DMap](docs/fields/space.md#p-35478) | Estimate poses for unordered photo collections | 189 s → [**3.9 s**](https://arxiv.org/html/2612.35478v1#S3.T1) | [Paper](https://arxiv.org/abs/2612.35478v1) · [Repo](https://github.com/cvg/dmap) |
| [FLiTo](docs/fields/space.md#p-29504) | Predict a 3D object latent from one image `Stage` | 4.9998 s → [**67.5 ms**](https://arxiv.org/html/2612.29504v1#A5.T4) | [Paper](https://arxiv.org/abs/2612.29504v1) · [Repo](https://github.com/apple-aiml-research/ml-flito) |
| [SurfInst-GS](docs/fields/space.md#p-45777) | Remove an object and fill holes in a Gaussian map | [**2–3 s**](https://arxiv.org/html/2612.45777v1#S3.SS4.p1.1) | [Paper](https://arxiv.org/abs/2612.45777v1) · [Repo](https://github.com/zhenzhongcao/SurfInst-GS) |
| [TokenBrush](docs/fields/space.md#p-13194) | Restyle a 3D Gaussian human avatar | 1793 s → [**710 ms**](https://arxiv.org/html/2612.13194v1#S4.T1) | [Paper](https://arxiv.org/abs/2612.13194v1) · [Project](https://visionary-laboratory.github.io/TokenBrush) |
| [SampleSplat](docs/fields/space.md#p-34595) | Reconstruct a Gaussian scene from a single image | 3.20308 s → [**90.97 ms**](https://arxiv.org/html/2612.34595v1#S4.T5) | [Paper](https://arxiv.org/abs/2612.34595v1) |
| [CADRoom3D](docs/fields/space.md#p-06233) | Recover an eight-object CAD layout from a room photo `Stage` | 2.5 s → [**63 ms**](https://arxiv.org/html/2612.06233v1#S4.T4) | [Paper](https://arxiv.org/abs/2612.06233v1) |
| [SplatWorlds](docs/fields/space.md#p-40948) | Re-render a robot interaction in a new 3D environment `Amortized` | 6645.6 s → [**3.2 s**](https://arxiv.org/html/2612.40948v1#S4.T1) | [Paper](https://arxiv.org/abs/2612.40948v1) · [Project](https://vpx-ecnu.github.io/SplatWorlds-web) |
| [PhysMap](docs/fields/space.md#p-01495) | Estimate material properties on a live object map `Stage` | 26 s → [**1.5 s**](https://arxiv.org/html/2612.01495v1#S3.T13) | [Paper](https://arxiv.org/abs/2612.01495v1) · [Repo](https://github.com/Lab-of-AI-and-Robotics/PhysMap) |
| [CamTrace](docs/fields/space.md#p-22282) | Align an image-generated 3D object to its camera `Stage` | 6.4 s → [**600 ms**](https://arxiv.org/html/2612.22282v1#S3.T1) | [Paper](https://arxiv.org/abs/2612.22282v1) · [Project](https://oscarbreiner.github.io/camtrace/) |
| [ZIPP](docs/fields/space.md#p-33552) | Refine multiview matches per image `Stage` | 3.46 s → [**11.3 ms**](https://arxiv.org/html/2612.33552v1#S4.SS2.p2.1) | [Paper](https://arxiv.org/abs/2612.33552v1) · [Project](https://xth430.github.io/zipp/) |
| [SDFer](docs/fields/space.md#p-07916) | Recover and query a 3D signed distance field | 3.42 s → [**116 ms**](https://arxiv.org/html/2612.07916v1#S4.SS1.p6.1) | [Paper](https://arxiv.org/abs/2612.07916v1) |
| [LiTE](docs/fields/space.md#p-32394) | Complete a 3D scene from sparse LiDAR | 2.83 s → [**970 ms**](https://arxiv.org/html/2612.32394v1#A8.p2.1) | [Paper](https://arxiv.org/abs/2612.32394v1) · [Repo](https://github.com/Chandery/LiTE-LiDAR-Trajectory-Evolution) |
| [FM-RAG Fusion](docs/fields/space.md#p-11304) | Update an open-vocabulary 3D map per frame `Step` | 1.17881 s → [**272.44 ms**](https://arxiv.org/html/2612.11304v1#S7.T8) | [Paper](https://arxiv.org/abs/2612.11304v1) |
| [Rigid 3D Alignment](docs/fields/space.md#p-08181) | Predict the rigid transform for part assembly | [**&lt; 1 s**](https://arxiv.org/html/2612.08181v1#S5.p2.1) | [Paper](https://arxiv.org/abs/2612.08181v1) · [Repo](https://github.com/MacPaw/rigid-3d-alignment) |

[↑ Contents](#fields)

<a id="cat-image"></a>

## Image Generation & Editing

| Project | Task | Baseline → Result | Links |
|:---|:---|---:|:---|
| [Crumple](docs/fields/image.md#p-47361) | Render 14 matched training views from a product thumbnail | 16 s → [**3.6 s**](https://arxiv.org/html/2612.47361v1#S5.SS2.SSS0.Px1.p1.1) | [Paper](https://arxiv.org/abs/2612.47361v1) · [Repo](https://github.com/snap2insight/sku-render-bench) |
| [FoldGI](docs/fields/image.md#p-22691) | Fit 2D Gaussians to an image | 2.6 s → [**220 ms**](https://arxiv.org/html/2612.22691v1#S4.T2) | [Paper](https://arxiv.org/abs/2612.22691v1) |
| [DreamLite2](docs/fields/image.md#p-12225) | Generate a 1024 × 1024 image on an iPhone | [**1.926 s**](https://arxiv.org/html/2612.12225v1#S5.T6) | [Paper](https://arxiv.org/abs/2612.12225v1) · [Project](https://echrao.github.io/DreamLite2/) |
| [RnV](docs/fields/image.md#p-12476) | Transfer makeup between portraits | 5.92 s → [**630 ms**](https://arxiv.org/html/2612.12476v1#S4.T3) | [Paper](https://arxiv.org/abs/2612.12476v1) · [Project](https://csbowei.github.io/RnV) |
| [One-Step Inversion](docs/fields/image.md#p-17929) | Blend a foreground into a different visual style | 8.28 s → [**980 ms**](https://arxiv.org/html/2612.17929v1#S3.T1) | [Paper](https://arxiv.org/abs/2612.17929v1) |
| [PixelPrism](docs/fields/image.md#p-27478) | Generate a 1K image consistent with its preview | 3.91 s → [**1.89 s**](https://arxiv.org/html/2612.27478v1#S4.T1) | [Paper](https://arxiv.org/abs/2612.27478v1) |
| [ColorMF](docs/fields/image.md#p-46793) | Colorize a grayscale image `Amortized` | 2.72 s → [**2.5 ms**](https://arxiv.org/html/2612.46793v1#A3.T13) | [Paper](https://arxiv.org/abs/2612.46793v1) · [Repo](https://github.com/AdelZakirov/ColorMF) |
| [ML-2DGS](docs/fields/image.md#p-05695) | Fit 50,000 2D Gaussians to a new image | 1.0014 s → [**73.7 ms**](https://arxiv.org/html/2612.05695v1#S5.T3) | [Paper](https://arxiv.org/abs/2612.05695v1) |
| [GaussLM](docs/fields/image.md#p-03592) | Fit 30,000 2D Gaussians to a single image | budget 1 s → [**17 ms**](https://arxiv.org/html/2612.03592v1#S5.T2) | [Paper](https://arxiv.org/abs/2612.03592v1) |

[↑ Contents](#fields)

<a id="cat-video"></a>

## Video & World Models

| Project | Task | Baseline → Result | Links |
|:---|:---|---:|:---|
| [AXEL](docs/fields/video.md#p-41284) | Generate 81 frames of 448p video | 2.01 s → [**720 ms**](https://arxiv.org/html/2612.41284v1#S3.T1) | [Paper](https://arxiv.org/abs/2612.41284v1) |
| [TeleServe](docs/fields/video.md#p-08979) | Show the effect of a user action in a video world `Step` | 5.74 s → [**1.051 s**](https://arxiv.org/html/2612.08979v1#S5.T1) | [Paper](https://arxiv.org/abs/2612.08979v1) |
| [SABER](docs/fields/video.md#p-44427) | Animate a pixel-art sprite from a text prompt | 30 s–1 min → [**1.17 s**](https://arxiv.org/html/2612.44427v1#S7.p3.1) | [Paper](https://arxiv.org/abs/2612.44427v1) |
| [Loxi-Edit](docs/fields/video.md#p-12697) | Replace an actor in a live video stream `Step` | [**397 ms**](https://arxiv.org/html/2612.12697v1#S4.F6) | [Paper](https://arxiv.org/abs/2612.12697v1) · [Repo](https://github.com/Soul-AILab/Loxi-Edit) |
| [Relay Forcing](docs/fields/video.md#p-43772) | Apply a new control to a streaming video chunk `Step` | 1.36 s → [**440 ms**](https://arxiv.org/html/2612.43772v1#S4.T1) | [Paper](https://arxiv.org/abs/2612.43772v1) · [Repo](https://github.com/mvp-ai-lab/Relay-Forcing) |
| [LynnReal Omni-Flash](docs/fields/video.md#p-11071) | Generate and decode 22 frames at 540p | 959 ms → [**479 ms**](https://arxiv.org/html/2612.11071v1#A2.T13) | [Paper](https://arxiv.org/abs/2612.11071v1) · [Repo](https://github.com/LynnReal-AI/LynnReal) |
| [StreamRender-H3](docs/fields/video.md#p-39090) | Denoise a driving simulation from engine semantics `Stage` | 799.66 ms → [**217.96 ms**](https://arxiv.org/html/2612.39090v1#S6.p1.1) | [Paper](https://arxiv.org/abs/2612.39090v1) · [Repo](https://github.com/NVlabs/Sana/tree/sol-engine/models/streamrender_h3) |
| [ClipFactor](docs/fields/video.md#p-08177) | Decode low-bitrate 1080p video per frame `Amortized` | 534 ms → [**98 ms**](https://arxiv.org/html/2612.08177v1#S4.T4) | [Paper](https://arxiv.org/abs/2612.08177v1) |
| [LinearEWM](docs/fields/video.md#p-10559) | Predict 40 video frames from robot actions | [**≈ 1 s**](https://arxiv.org/html/2612.10559v1#S1.p3.1) | [Paper](https://arxiv.org/abs/2612.10559v1) |
| [YiMu v1](docs/fields/video.md#p-45409) | Start a live avatar stream at 768p `First output` | [**900 ms**](https://arxiv.org/html/2612.45409v1#S5.SS0.SSS0.Px3.p1.1) | [Paper](https://arxiv.org/abs/2612.45409v1) |

[↑ Contents](#fields)

<a id="cat-vision"></a>

## Vision & OCR

| Project | Task | Baseline → Result | Links |
|:---|:---|---:|:---|
| [KU²OCR](docs/fields/vision.md#p-39435) | Transcribe a page of historical Japanese cursive | 42.94706 s → [**722.08 ms**](https://arxiv.org/pdf/2612.39435v1#page=19) | [Paper](https://arxiv.org/abs/2612.39435v1) · [Project](https://ruiyangju.github.io/KU2OCR) |
| [FasterOmni](docs/fields/vision.md#p-46762) | Answer a follow-up question about a video | 5.72 s → [**1.01 s**](https://arxiv.org/html/2612.46762v1#S5.F6) | [Paper](https://arxiv.org/abs/2612.46762v1) · [Repo](https://github.com/holEeast979/FasterOmni) |
| [EfficientStream](docs/fields/vision.md#p-17232) | Answer a question about a live stream | 1.91 s → [**850 ms**](https://arxiv.org/html/2612.17232v1#S3.T2) | [Paper](https://arxiv.org/abs/2612.17232v1) |
| [screen2tex](docs/fields/vision.md#p-32425) | Convert printed equations to LaTeX at p95 | 4.311 s → [**458 ms**](https://arxiv.org/html/2612.32425v1#S7.T10) | [Paper](https://arxiv.org/abs/2612.32425v1) · [Model](https://huggingface.co/wei2hu0/screen2tex-student-104m) |
| [GenesisPi](docs/fields/vision.md#p-05871) | Decode spatial coordinates and an answer `Stage` | 320 ms → [**110 ms**](https://arxiv.org/html/2612.05871v1#S4.T4) | [Paper](https://arxiv.org/abs/2612.05871v1) |
| [Crescent Moon](docs/fields/vision.md#p-09967) | Detect objects across 80 classes in one photo | 204 ms → [**90 ms**](https://arxiv.org/html/2612.09967v1#S2.T1) | [Paper](https://arxiv.org/abs/2612.09967v1) · [Repo](https://github.com/koogle/crescent-moon) |
| [Crop-window Assigner](docs/fields/vision.md#p-06804) | Assign mask labels during YOLO training `Stage` | 88.7 ms → [**7 ms**](https://arxiv.org/html/2612.06804v1#S4.T4) | [Paper](https://arxiv.org/abs/2612.06804v1) · [Repo](https://github.com/darkstar1227/bit-exact-mask-assigner) |
| [FALD-Stereo](docs/fields/vision.md#p-10300) | Estimate disparity from a stereo pair | 22 ms → [**19 ms**](https://arxiv.org/html/2612.10300v1#Sx3.T1) | [Paper](https://arxiv.org/abs/2612.10300v1) |

[↑ Contents](#fields)

<a id="cat-motion"></a>

## Human Motion

| Project | Task | Baseline → Result | Links |
|:---|:---|---:|:---|
| [RoomActor](docs/fields/motion.md#p-08348) | Generate human motion from RGB-D and text | 2.2 s → [**120 ms**](https://arxiv.org/html/2612.08348v1#S3.T2) | [Paper](https://arxiv.org/abs/2612.08348v1) · [Project](https://jingong-chen.github.io/RoomActor/) |
| [PocketTAKE](docs/fields/motion.md#p-20783) | Generate five seconds of full-body joint motion | 1.333 s → [**336.5 ms**](https://arxiv.org/html/2612.20783v1#S6.T7) | [Paper](https://arxiv.org/abs/2612.20783v1) · [Repo](https://github.com/ColddFlame/pockettakes) |
| [FastScoreHMR](docs/fields/motion.md#p-12390) | Refine a predicted 3D body mesh `Stage` | 50 ms → [**2.5 ms**](https://arxiv.org/html/2612.12390v1#S4.T3) | [Paper](https://arxiv.org/abs/2612.12390v1) |

[↑ Contents](#fields)

<a id="cat-robot"></a>

## Robot Manipulation

| Project | Task | Baseline → Result | Links |
|:---|:---|---:|:---|
| [Pen Spinning (Jiayi Weng)](docs/fields/robot.md#p-weng) | Adapt a pen-spinning policy to a 10% thicker pen | [**1.3 s**](https://trinkle23897.github.io/beating-neural-nets/#en-appendix-unitree) | [Blog](https://trinkle23897.github.io/beating-neural-nets/) · [Repo](https://github.com/Trinkle23897/beating-neural-nets/tree/bbf62bc062c414a93d293769867ca0a9adfae2ae/unitree) |
| [Lento 1.0](docs/fields/robot.md#p-18627) | Issue a robot command from a tabletop observation `Step` | 2.53 s → [**890 ms**](https://arxiv.org/html/2612.18627v1#S3.T3) | [Paper](https://arxiv.org/abs/2612.18627v1) · [Project](https://lento-1.github.io) |
| [EdgeWAM](docs/fields/robot.md#p-08581) | Generate bimanual actions on an edge device `Step` | 1.0444 s → [**122 ms**](https://arxiv.org/html/2612.08581v1#S4.T4) | [Paper](https://arxiv.org/abs/2612.08581v1) |
| [Spec-WAM](docs/fields/robot.md#p-29141) | Respond to a fresh robot observation `Step` | 5.0095 s → [**146.68 ms**](https://arxiv.org/html/2612.29141v1#S4.T2) | [Paper](https://arxiv.org/abs/2612.29141v1) |
| [PyRUA-Coder 1.0](docs/fields/robot.md#p-17172) | Plan multiple arm commands in one Python turn `Step` | 12.9 s → [**910 ms**](https://arxiv.org/html/2612.17172v1#S5.SS1.p3.1) | [Paper](https://arxiv.org/abs/2612.17172v1) · [Repo](https://github.com/DAGroup-PKU/PyRUA-Lean/tree/Coder) |
| [ReFlex](docs/fields/robot.md#p-42731) | Detect robot failure and request intervention `Step` | 2.4 s → [**180 ms**](https://arxiv.org/html/2612.42731v1#S3.T2) | [Paper](https://arxiv.org/abs/2612.42731v1) |
| [LongContextVLA](docs/fields/robot.md#p-03534) | Choose an action with a million visual tokens `Step` | 370.6 s → [**824 ms**](https://arxiv.org/html/2612.03534v1#S5.SS0.SSS0.Px2.p1.1) | [Paper](https://arxiv.org/abs/2612.03534v1) · [Project](https://jwbkim.github.io/longcontextvla/) |
| [CoRe-WAM](docs/fields/robot.md#p-36925) | Predict video and arm actions together `Step` | 5.4437 s → [**281.38 ms**](https://arxiv.org/html/2612.36925v1#S4.T4) | [Paper](https://arxiv.org/abs/2612.36925v1) · [Repo](https://github.com/feiyangfu/CoRe-WAM) |
| [FlashRobo](docs/fields/robot.md#p-36461) | Shorten the reasoning phase of a robot policy `Stage` | 4.3 s → [**est. 1.3 s**](https://arxiv.org/html/2612.36461v1#S4.SS0.SSS0.Px1.p1.1) | [Paper](https://arxiv.org/abs/2612.36461v1) · [Repo](https://github.com/xiyuanyang45/FlashRobo) |
| [WM4VLA](docs/fields/robot.md#p-17132) | Predict a future frame for a robot policy `Stage` | 4.1787 s → [**31.3 ms**](https://arxiv.org/html/2612.17132v1#S5.T4) | [Paper](https://arxiv.org/abs/2612.17132v1) |
| [SPAR-9B](docs/fields/robot.md#p-22941) | Infer a robot action from multiple cameras `Step` | 1.8229 s → [**148.7 ms**](https://arxiv.org/html/2612.22941v1#S5.T10) | [Paper](https://arxiv.org/abs/2612.22941v1) · [Repo](https://github.com/manyuan97/spar) |
| [vla-hip](docs/fields/robot.md#p-13120) | Run a π₀.₅ policy on integrated graphics `Step` | 1.586 s → [**129.4 ms**](https://arxiv.org/html/2612.13120v1#S6.T3) | [Paper](https://arxiv.org/abs/2612.13120v1) · [Repo](https://github.com/rocPAI-Forge/vla-hip) |
| [PodeRUA-2B](docs/fields/robot.md#p-45377) | Generate executable pointing and manipulation code `Step` | 1.17 s → [**220 ms**](https://arxiv.org/html/2612.45377v1#S5.T4) | [Paper](https://arxiv.org/abs/2612.45377v1) |
| [LiteVA](docs/fields/robot.md#p-07734) | Produce a 50-action chunk on a Jetson `Step` | 113.9 ms → [**14.2 ms**](https://arxiv.org/html/2612.07734v1#A7.p10.1) | [Paper](https://arxiv.org/abs/2612.07734v1) · [Repo](https://github.com/aitu-tech/LiteVA) |
| [FAR](docs/fields/robot.md#p-07966) | Generate an action chunk from a visual world model `Step` | 46.74 ms → [**7.81 ms**](https://arxiv.org/html/2612.07966v1#S4.T5) | [Paper](https://arxiv.org/abs/2612.07966v1) · [Project](https://haodong2000.github.io/FAR) |
| [CUE-VLA](docs/fields/robot.md#p-01383) | Select the next robot control action `Step` | 35.74 ms → [**11.18 ms**](https://arxiv.org/html/2612.01383v1#S4.T2) | [Paper](https://arxiv.org/abs/2612.01383v1) · [Repo](https://github.com/chelseaalex/CUEVLA) |
| [FocalRoute](docs/fields/robot.md#p-16444) | Infer manipulation commands from two views `Step` | 27.39 ms → [**16.76 ms**](https://arxiv.org/html/2612.16444v1#S4.T1) | [Paper](https://arxiv.org/abs/2612.16444v1) · [Repo](https://github.com/leoboynju/focalroute) |
| [Fast-RUA](docs/fields/robot.md#p-06021) | Return a complete tool call from a robot observation `Step` | [**&lt; 1 s**](https://arxiv.org/html/2612.06021v1#S4.SS2.p2.1) | [Paper](https://arxiv.org/abs/2612.06021v1) · [Repo](https://github.com/roboterax/Fast-RUA) |
| [Glancer](docs/fields/robot.md#p-24607) | Check a robot subtask for completion or failure `Step` | 210.7 ms → [**29 ms**](https://arxiv.org/html/2612.24607v1#S3.T12) | [Paper](https://arxiv.org/abs/2612.24607v1) · [Repo](https://github.com/Jackie-Li-0228/Glancer) |

[↑ Contents](#fields)

<a id="cat-planning"></a>

## Planning & Navigation

| Project | Task | Baseline → Result | Links |
|:---|:---|---:|:---|
| [ST-Planner](docs/fields/planning.md#p-48026) | Replan a ground vehicle’s path among moving obstacles `Step` | 15.74 ms → [**6.78 ms**](https://arxiv.org/html/2612.48026v1#S5.T2) | [Paper](https://arxiv.org/abs/2612.48026v1) |
| [Frozen Eyes](docs/fields/planning.md#p-06637) | Plan a Push-T move between two images | 131.8 s → [**632 ms**](https://arxiv.org/html/2612.06637v1#S7.T9) | [Paper](https://arxiv.org/abs/2612.06637v1) |
| [R-HDLO](docs/fields/planning.md#p-11634) | Replan a flexible hose route `Step` | 302.6 s → [**≈ 1.07 s**](https://arxiv.org/html/2612.11634v1#S5.SS3.p3.1) | [Paper](https://arxiv.org/abs/2612.11634v1) · [Project](https://routing-hose.github.io/) |
| [DexReach](docs/fields/planning.md#p-17331) | Plan a collision-free reach into a box | 14.55 s → [**600 ms**](https://arxiv.org/html/2612.17331v1#S6.T6) | [Paper](https://arxiv.org/abs/2612.17331v1) |
| [RAPID](docs/fields/planning.md#p-12293) | Generate a traffic scene for a specified route | 32.007 s → [**1.407 s**](https://arxiv.org/html/2612.12293v1#Sx5.T2) | [Paper](https://arxiv.org/abs/2612.12293v1) · [Repo](https://github.com/Joe12138/RAPID-Codebase) |
| [TRACE-J](docs/fields/planning.md#p-08977) | Choose a waypoint from a navigation instruction `Step` | 14.002 s → [**433 ms**](https://arxiv.org/html/2612.08977v1#S3.T1) | [Paper](https://arxiv.org/abs/2612.08977v1) |
| [AMoMo](docs/fields/planning.md#p-29449) | Predict a contact point and a 3D manipulation path | 3.91 s → [**352 ms**](https://arxiv.org/html/2612.29449v1#S4.SS2.SSS0.Px3.p1.1) | [Paper](https://arxiv.org/abs/2612.29449v1) · [Project](https://yubel426.github.io/AMoMo) |
| [Vec-DESPOT](docs/fields/planning.md#p-19910) | Plan an action with partial observations `Step` | budget 10 s → [**budget 100 ms**](https://arxiv.org/html/2612.19910v1#S4.SS2.SSS0.Px3.p1.1) | [Paper](https://arxiv.org/abs/2612.19910v1) |
| [FLINT](docs/fields/planning.md#p-00757) | Solve arm trajectories around spherical obstacles | 3.15 s → [**41 ms**](https://arxiv.org/html/2612.00757v1#S7.T2) | [Paper](https://arxiv.org/abs/2612.00757v1) · [Project](https://roahmlab.github.io/FLINT/) |
| [Fast-CogNav](docs/fields/planning.md#p-38771) | Select a navigation action in an unfamiliar room `Step` | 3.03 s → [**810 ms**](https://arxiv.org/html/2612.38771v1#S4.T5) | [Paper](https://arxiv.org/abs/2612.38771v1) |
| [GemNav On-Board](docs/fields/planning.md#p-12066) | Run a visual navigation decision on board `Step` | 1.499 s → [**398 ms**](https://arxiv.org/html/2612.12066v1#S8.p1.1) | [Paper](https://arxiv.org/abs/2612.12066v1) |
| [SpecRender](docs/fields/planning.md#p-13933) | Render a camera observation in a driving simulator `Step` | 364.48 ms → [**138.91 ms**](https://arxiv.org/html/2612.13933v1#A1.SS3.SSS0.Px7.p1.1) | [Paper](https://arxiv.org/abs/2612.13933v1) · [Project](https://qualcomm-ai-research.github.io/speculative-rendering) |
| [RT-Glance](docs/fields/planning.md#p-35707) | Predict a driving trajectory for one camera window `Step` | 830 ms → [**81 ms**](https://arxiv.org/html/2612.35707v1#S6.SS2.p1.1) | [Paper](https://arxiv.org/abs/2612.35707v1) |
| [LeShell](docs/fields/planning.md#p-27309) | Plan the next 25 actions with a frozen world model `Step` | 343.7 ms → [**7 ms**](https://arxiv.org/html/2612.27309v1#S3.T1) | [Paper](https://arxiv.org/abs/2612.27309v1) · [Repo](https://github.com/JohnnyBoy1013/LeShell) |

[↑ Contents](#fields)

<a id="cat-speech"></a>

## Speech & Audio

| Project | Task | Baseline → Result | Links |
|:---|:---|---:|:---|
| [Warp STT](docs/fields/speech.md#p-warp-stt) | Return the first transcript token from a WebAssembly recognizer `First output` | 216 ms → [**13.3 ms**](https://github.com/chuanqisun/warp-stt/blob/c146aa55453c7d89af10c7c3fedb2a894d9d4373/README.md#L130-L159) | [Repo](https://github.com/chuanqisun/warp-stt) |
| [Warp TTS](docs/fields/speech.md#p-warp-tts) | Emit the first audio chunk of a short English phrase `First output` | 43.41 ms → [**0.64 ms**](https://github.com/chuanqisun/warp-tts/blob/bd12d893f28ecc2d83911bc73525027ec2b8c43c/README.md#L121-L133) | [Repo](https://github.com/chuanqisun/warp-tts) |
| [PACT-TTS](docs/fields/speech.md#p-43749) | Synthesize a complete long-form English passage | 6.83 s → [**630 ms**](https://arxiv.org/html/2612.43749v1#S4.T1) | [Paper](https://arxiv.org/abs/2612.43749v1) |
| [Sophon-Realtime v2](docs/fields/speech.md#p-12517) | Start speaking after the user finishes `First output` | 5.58 s → [**1.22 s**](https://arxiv.org/html/2612.12517v1#S8.T6) | [Paper](https://arxiv.org/abs/2612.12517v1) · [Repo](https://github.com/adventists-ai/sophon-realtime) |
| [Spero-1](docs/fields/speech.md#p-08475) | Deliver the first packet of synthesized English `First output` | 2.044 s → [**318 ms**](https://arxiv.org/html/2612.08475v1#S10.T12) | [Paper](https://arxiv.org/abs/2612.08475v1) · [Repo](https://github.com/0daycloud/spero-1) |
| [VoXtream3](docs/fields/speech.md#p-07804) | Start synthesized speech from the first word `First output` | 74 ms → [**20 ms**](https://arxiv.org/html/2612.07804v1#S4.T10) | [Paper](https://arxiv.org/abs/2612.07804v1) · [Repo](https://github.com/herimor/voxtream) |
| [Project Alicization](docs/fields/speech.md#p-28911) | Synthesize the first English audio chunk `Stage` | 2.562 s → [**72.9 ms**](https://arxiv.org/html/2612.28911v1#A5.SS0.SSS0.Px3.p1.1) | [Paper](https://arxiv.org/abs/2612.28911v1) |
| [Hojo-TTS-Light V2](docs/fields/speech.md#p-20795) | Stream a first playable clip from zero-shot TTS `First output` | 628.2 ms → [**11.9 ms**](https://arxiv.org/html/2612.20795v1#S3.T5) | [Paper](https://arxiv.org/abs/2612.20795v1) · [Repo](https://github.com/HojoAI/Hojo-TTS-Light-V2) |
| [cohere-metal](docs/fields/speech.md#p-cohere-metal) | Transcribe an English audio clip on a Mac | 92.3 ms → [**16.1 ms**](https://github.com/BradleyFarquharson/cohere-metal/blob/f48edd5f476d1e65d2cb652f2f1a6458dce51aec/README.md#L9-L29) | [Repo](https://github.com/BradleyFarquharson/cohere-metal) |
| [Listen, Then Resynthesize](docs/fields/speech.md#p-05293) | Return the first playable packet of an isolated voice `First output` | [**208 ms**](https://arxiv.org/html/2612.05293v1#S3.SS6.p2.1) | [Paper](https://arxiv.org/abs/2612.05293v1) · [Repo](https://github.com/AmphionTeam/Listen-Then-Resynthesize) |
| [StreamFlowTSE](docs/fields/speech.md#p-42954) | Deliver the first audio from a streaming speaker extractor `First output` | 240.6 ms → [**79.3 ms**](https://arxiv.org/html/2612.42954v1#as1_S8.T10) | [Paper](https://arxiv.org/abs/2612.42954v1) |
| [L3Voice](docs/fields/speech.md#p-14970) | Fit a speech adapter to a frozen language model `Stage` | 13.96 s → [**2.42 s**](https://arxiv.org/html/2612.14970v1#S5.T3) | [Paper](https://arxiv.org/abs/2612.14970v1) · [Repo](https://github.com/aswincsekar/l3-voice) |

[↑ Contents](#fields)

<a id="cat-language"></a>

## Language Models & Agents

| Project | Task | Baseline → Result | Links |
|:---|:---|---:|:---|
| [Unwrite](docs/fields/language.md#p-04321) | Remove a context record and answer a question | 1.42 s → [**370 ms**](https://arxiv.org/pdf/2612.04321v1#page=54) | [Paper](https://arxiv.org/abs/2612.04321v1) · [Repo](https://github.com/yihao-qiao/Unwrite) |
| [IntentSum](docs/fields/language.md#p-13160) | Summarize intent from a phone interaction trace | 2.534 s → [**1.014 s**](https://arxiv.org/html/2612.13160v1#S3.T1) | [Paper](https://arxiv.org/abs/2612.13160v1) · [Repo](https://github.com/marlcplhra/IntentSum) |
| [BlinkAgent](docs/fields/language.md#p-26032) | Choose the next phone action on device `Step` | [**2.05 s**](https://arxiv.org/html/2612.26032v1#S5.SS2.p1.1) | [Paper](https://arxiv.org/abs/2612.26032v1) |
| [GuardMem](docs/fields/language.md#p-12439) | Start a reply during memory maintenance at p95 `First output` | 1.4013 s → [**637.1 ms**](https://arxiv.org/html/2612.12439v1#S4.T6) | [Paper](https://arxiv.org/abs/2612.12439v1) · [Repo](https://github.com/sungkites/GuardMem) |
| [FABLoc](docs/fields/language.md#p-17924) | Locate errors after each multi-agent action `Step` | 5.9683 s → [**14.7 ms**](https://arxiv.org/html/2612.17924v1#A5.T10) | [Paper](https://arxiv.org/abs/2612.17924v1) · [Repo](https://github.com/taiyu-zhu/FABLoc) |
| [ESPA](docs/fields/language.md#p-29160) | Return a first token on a follow-up turn `First output` | ≈ 3 s → [**50–80 ms**](https://arxiv.org/html/2612.29160v1#S4.SS4.SSS0.Px2.p1.1) | [Paper](https://arxiv.org/abs/2612.29160v1) · [Repo](https://github.com/DAGroup-PKU/ESPA) |
| [ICL vs FT](docs/fields/language.md#p-03778) | Start a response for a fixed classification task `First output` | 1.44 s → [**380 ms**](https://arxiv.org/html/2612.03778v1#S5.T2) | [Paper](https://arxiv.org/abs/2612.03778v1) · [Repo](https://github.com/besanson/icl-vs-ft) |

[↑ Contents](#fields)

<a id="cat-retrieval"></a>

## Search & Retrieval

| Project | Task | Baseline → Result | Links |
|:---|:---|---:|:---|
| [RelScan](docs/fields/retrieval.md#p-22760) | Query spatial relations in an indexed room | 8.8 s → [**0.8 ms**](https://arxiv.org/html/2612.22760v1#S7.SS4.p1.1) | [Paper](https://arxiv.org/abs/2612.22760v1) · [Repo](https://github.com/suhanpahari/RelScan) |
| [SFR](docs/fields/retrieval.md#p-02064) | Retrieve documents for a multi-hop question | 2.7066 s → [**41.9 ms**](https://arxiv.org/html/2612.02064v1#S4.T1) | [Paper](https://arxiv.org/abs/2612.02064v1) |
| [MARS](docs/fields/retrieval.md#p-04573) | Run a multi-vector document search | 222 ms → [**9.7 ms**](https://arxiv.org/html/2612.04573v1#S1.F1) | [Paper](https://arxiv.org/abs/2612.04573v1) |
| [MAGNET](docs/fields/retrieval.md#p-16618) | Select complementary evidence and answer a question `Stage` | 10.78 s → [**2.16 s**](https://arxiv.org/html/2612.16618v1#S4.p5.1) | [Paper](https://arxiv.org/abs/2612.16618v1) |
| [EdgeVDB](docs/fields/retrieval.md#p-07423) | Find ten nearest neighbors on a phone | 1.13 ms → [**0.48 ms**](https://arxiv.org/html/2612.07423v1#S6.T3) | [Paper](https://arxiv.org/abs/2612.07423v1) · [Repo](https://github.com/XformAI/EDGEVDB) |
| [MusicMind](docs/fields/retrieval.md#p-16518) | Serve a natural-language music search | [**≈ 500 ms**](https://arxiv.org/html/2612.16518v1#S4.SS5.p2.1) | [Paper](https://arxiv.org/abs/2612.16518v1) |
| [HighwayRAG](docs/fields/retrieval.md#p-36907) | Retrieve passages for one multi-hop question | 6.569 ms → [**2.242 ms**](https://arxiv.org/html/2612.36907v1#A2.T12) | [Paper](https://arxiv.org/abs/2612.36907v1) |
| [Constella Zero](docs/fields/retrieval.md#p-32363) | Encode a query and search one million passages | 21.335 ms → [**1.113 ms**](https://arxiv.org/html/2612.32363v1#S0.T2) | [Paper](https://arxiv.org/abs/2612.32363v1) · [Repo](https://github.com/Dylancouzon/asymmetric-dual-encoders) |

[↑ Contents](#fields)

<a id="cat-dev"></a>

## Developer Tools

| Project | Task | Baseline → Result | Links |
|:---|:---|---:|:---|
| [gpucc](docs/fields/dev.md#p-gpucc) | Compile SQLite 3.47 from C to an object file | ≈ 3.8 s → [**≈ 60 ms**](https://github.com/kklemon/gpucc/blob/15c7fcf6ddff818b627531815f4acb3fce88c94c/README.md#L26-L37) | [Repo](https://github.com/kklemon/gpucc) |
| [Gouri](docs/fields/dev.md#p-gouri) | Rebuild OpenPencil after a one-line change | 3.32 s → [**540 ms**](https://github.com/choism4/gouri/blob/5d91e970c6f0a42b2e5b0d236069a75df58c14a7/README.md#L57-L70) | [Repo](https://github.com/choism4/gouri) |
| [fastsh](docs/fields/dev.md#p-fastsh) | Run 22 repository and log checks for a coding agent `Stage` | 25.2 s → [**750 ms**](https://github.com/QwinkleTee/fastsh/blob/a7e48b6962de662028d938dd613a7c57643caae6/README.md#L49-L57) | [Repo](https://github.com/QwinkleTee/fastsh) |
| [Remask to Repair](docs/fields/dev.md#p-26721) | Repair a faulty function and run visible tests | 2.8 s → [**2.1 s**](https://arxiv.org/html/2612.26721v1#S4.T7) | [Paper](https://arxiv.org/abs/2612.26721v1) · [Repo](https://github.com/TalOved1/RtR) |
| [Deckard FFmpeg](docs/fields/dev.md#p-deckard) | Seek to 20 seconds in an unindexed 4K video `Stage` | 11.94 ms → [**0.17 ms**](https://github.com/timsoret/deckard-ffmpeg/blob/df646f7cc5a140c2ff6a4c798a4ec7f6f27aead3/README.md#L90-L96) | [Repo](https://github.com/timsoret/deckard-ffmpeg) |
| [Superlog Photon](docs/fields/dev.md#p-04258) | Screen a 100-line system log window | 7.263 ms → [**84 µs**](https://arxiv.org/html/2612.04258v1#S5.SS5.p1.1) | [Paper](https://arxiv.org/abs/2612.04258v1) |

[↑ Contents](#fields)

<a id="cat-systems"></a>

## Systems & Inference

| Project | Task | Baseline → Result | Links |
|:---|:---|---:|:---|
| [AgentSession](docs/fields/systems.md#p-48137) | Get the first token of a follow-up turn with 38k tokens of history `First output` | 390 ms → [**253.2 ms**](https://arxiv.org/html/2612.48137v1#S6.SS1) | [Paper](https://arxiv.org/abs/2612.48137v1) |
| [Moodist](docs/fields/systems.md#p-45769) | Reshard 671B model weights across racks | 16.08 s → [**496 ms**](https://arxiv.org/html/2612.45769v1#S4.T3) | [Paper](https://arxiv.org/abs/2612.45769v1) · [Repo](https://github.com/facebookresearch/moodist) |
| [RSInfer](docs/fields/systems.md#p-05815) | Deploy an inference scheduler code change | 70.89 s → [**1.53 s**](https://arxiv.org/html/2612.05815v1#A5.T6) | [Paper](https://arxiv.org/abs/2612.05815v1) · [Repo](https://github.com/open-agent-infra/RSInfer) |
| [AgentENV](docs/fields/systems.md#p-35218) | Start an executable sandbox for a coding agent | 3.22 s → [**590 ms**](https://arxiv.org/html/2612.35218v1#S8.SS2.SSS0.Px4.p1.1) | [Paper](https://arxiv.org/abs/2612.35218v1) |
| [ESP (O₃)](docs/fields/systems.md#p-27524) | Plan semijoins for a 1,000-table query `Stage` | 3.1 s → [**13.3 ms**](https://arxiv.org/html/2612.27524v1#S8.SS2.p2.1) | [Paper](https://arxiv.org/abs/2612.27524v1) · [Repo](https://github.com/ucla-repl/o3) |
| [Anydev-Auto](docs/fields/systems.md#p-10445) | Run robot model inference on a Jetson `Stage` | 9.3095 s → [**920.9 ms**](https://arxiv.org/html/2612.10445v1#S4.SS1.p1.1) | [Paper](https://arxiv.org/abs/2612.10445v1) |
| [Yucca](docs/fields/systems.md#p-14394) | Fork a running agent sandbox to another host | [**40–90 ms**](https://arxiv.org/html/2612.14394v1#S1.p11.1) | [Paper](https://arxiv.org/abs/2612.14394v1) |
| [Picobox](docs/fields/systems.md#p-16603) | Clone a Python agent environment with 2 GB of live memory | 1.065 s → [**3.4 ms**](https://arxiv.org/html/2612.16603v1#S5.T3) | [Paper](https://arxiv.org/abs/2612.16603v1) · [Repo](https://github.com/picovm/picobox) |
| [MirrorDesk (Eidolon)](docs/fields/systems.md#p-21689) | Fork a running desktop for a speculative GUI action | 2.8794 s → [**51.8 ms**](https://arxiv.org/html/2612.21689v1#S6.T2) | [Paper](https://arxiv.org/abs/2612.21689v1) |

[↑ Contents](#fields)

<a id="cat-eda"></a>

## Electronic Design

| Project | Task | Baseline → Result | Links |
|:---|:---|---:|:---|
| [Multiport PCB Extraction](docs/fields/eda.md#p-32981) | Extract PCB parasitics at eight frequencies | 35.985 s → [**537 ms**](https://arxiv.org/html/2612.32981v1#S5.T2) | [Paper](https://arxiv.org/abs/2612.32981v1) |
| [svlang-sdk](docs/fields/eda.md#p-03431) | Transfer 53,005 chip design entities to Python `Stage` | 33.544 ms → [**0.899 ms**](https://arxiv.org/html/2612.03431v1#S7.T5) | [Paper](https://arxiv.org/abs/2612.03431v1) |
| [SPX](docs/fields/eda.md#p-29878) | Simulate transient voltage drop on the CVA6 chip grid `Stage` | [**339 ms**](https://arxiv.org/html/2612.29878v1#S7.T2) | [Paper](https://arxiv.org/abs/2612.29878v1) |

[↑ Contents](#fields)

<a id="cat-networks"></a>

## Networking

| Project | Task | Baseline → Result | Links |
|:---|:---|---:|:---|
| [ICC-AIRMap-CA](docs/fields/networks.md#p-02118) | Calibrate a radio map from 128 measurements | 1.1975 s → [**56.6 ms**](https://arxiv.org/html/2612.02118v1#S5.T2) | [Paper](https://arxiv.org/abs/2612.02118v1) |
| [B-LEgato](docs/fields/networks.md#p-13668) | Switch Bluetooth broadcast sources while walking | 1 s → [**10 ms**](https://arxiv.org/html/2612.13668v1#A5.T4) | [Paper](https://arxiv.org/abs/2612.13668v1) |
| [Aqua](docs/fields/networks.md#p-16756) | Reroute a path in a 1,600-satellite network | 168.398 ms → [**1.695 ms**](https://arxiv.org/html/2612.16756v1#S5.T5) | [Paper](https://arxiv.org/abs/2612.16756v1) |

[↑ Contents](#fields)

<a id="cat-storage"></a>

## File Systems & Storage

| Project | Task | Baseline → Result | Links |
|:---|:---|---:|:---|
| [blsd](docs/fields/storage.md#p-blsd) | List 100,000 files in long format and pipe the output | 5.35453 s → [**746.56 ms**](https://github.com/stolinski/blsd/blob/74ac3e258143ca48e1bbe8d625f668f3d75c143d/BENCHMARKS.md#L21-L35) | [Repo](https://github.com/stolinski/blsd) |
| [TachyonVM](docs/fields/storage.md#p-tachyonvm) | Write a full snapshot of a paused Linux microVM | 339.353 ms → [**20.844 ms**](https://github.com/ashleyrudland/TachyonVM/blob/1bf9df69ce3115e86217916b4a3a0d01c780cd21/results/linux/http-release.md#L5-L16) | [Repo](https://github.com/ashleyrudland/TachyonVM) |

[↑ Contents](#fields)

<a id="cat-imaging"></a>

## Computational Imaging

| Project | Task | Baseline → Result | Links |
|:---|:---|---:|:---|
| [MarisSim](docs/fields/imaging.md#p-48631) | Simulate a single-band forward-looking sonar ping `Step` | [**6.45 ms**](https://arxiv.org/html/2612.48631v1#S4.T3) | [Paper](https://arxiv.org/abs/2612.48631v1) · [Repo](https://github.com/wusuosi/MarisSim) |
| [COWLS U-Net](docs/fields/imaging.md#p-48100) | Separate lens, source and field light in a four-band JWST image `Stage` | [**8.5 ms**](https://arxiv.org/html/2612.48100v1#S5) | [Paper](https://arxiv.org/abs/2612.48100v1) |
| [SegLite-CT](docs/fields/imaging.md#p-32524) | Segment 117 structures in a whole-body CT | 13.5 s → [**550 ms**](https://arxiv.org/html/2612.32524v1#S3.T2) | [Paper](https://arxiv.org/abs/2612.32524v1) · [Repo](https://github.com/uw-rad-mitrp/seglite-ct) |
| [GenGR](docs/fields/imaging.md#p-22206) | Build a continuous cardiac MRI from sparse slices | 17 s → [**270 ms**](https://arxiv.org/html/2612.22206v1#S4.T1) | [Paper](https://arxiv.org/abs/2612.22206v1) |
| [S-GRS](docs/fields/imaging.md#p-12525) | Rebin 90 fan-beam CT views to 180 parallel views `Stage` | 637 s → [**69 ms**](https://arxiv.org/html/2612.12525v1#S4.T11) | [Paper](https://arxiv.org/abs/2612.12525v1) |
| [DRF](docs/fields/imaging.md#p-43352) | Fuse panchromatic and multispectral satellite images | 25.49 s → [**71 ms**](https://arxiv.org/html/2612.43352v1#as1_A2.T1) | [Paper](https://arxiv.org/abs/2612.43352v1) · [Repo](https://github.com/KonmaKanSinPack/DRF-Pansharpening) |
| [Lensless Live](docs/fields/imaging.md#p-38406) | Return a reconstructed lensless photograph | [**738.52 ms**](https://arxiv.org/html/2612.38406v1#S4.T1) | [Paper](https://arxiv.org/abs/2612.38406v1) |
| [ADAPT](docs/fields/imaging.md#p-08723) | Denoise successive low-dose CT slices `Step` | 9.86 s → [**472 ms**](https://arxiv.org/html/2612.08723v1#A1.T3) | [Paper](https://arxiv.org/abs/2612.08723v1) · [Repo](https://github.com/cv-cho/ADAPT) |
| [KPSplat](docs/fields/imaging.md#p-26326) | Reconstruct a 32 dB MRI frame from 13 radial spokes | 720 ms → [**370 ms**](https://arxiv.org/html/2612.26326v1#S4.SS2.SSS1.p1.1) | [Paper](https://arxiv.org/abs/2612.26326v1) |

[↑ Contents](#fields)

<a id="cat-science"></a>

## Scientific Computing

| Project | Task | Baseline → Result | Links |
|:---|:---|---:|:---|
| [STATE](docs/fields/science.md#p-48897) | Estimate tsunami arrival times at 14 sites in the Banda Arc | 148.36 s → [**580 ms**](https://arxiv.org/html/2612.48897v1#S4.T2) | [Paper](https://arxiv.org/abs/2612.48897v1) |
| [AmoRET](docs/fields/science.md#p-06445) | Infer a hot Jupiter’s atmosphere from a spectrum | ≈ 30 min → [**50 ms**](https://arxiv.org/html/2612.06445v1#S3.SS3.SSS3.p3.1) | [Paper](https://arxiv.org/abs/2612.06445v1) |
| [Physics Dogma](docs/fields/science.md#p-23728) | Simulate a grasp and drop with five impacts | 190.82 s → [**2.915 s**](https://arxiv.org/html/2612.23728v1#Sx1.SS7.SSS0.Px2.p1.1) | [Paper](https://arxiv.org/abs/2612.23728v1) |
| [NG-RC](docs/fields/science.md#p-07658) | Retrain a day-ahead electricity price forecaster | 86.33 s → [**720 ms**](https://arxiv.org/html/2612.07658v1#Sx2.T2) | [Paper](https://arxiv.org/abs/2612.07658v1) |
| [Survey-Anchored World Model](docs/fields/science.md#p-33459) | Predict four years of subsurface CO₂ storage | [**700 ms**](https://arxiv.org/html/2612.33459v1#S3.SS4.p1.1) | [Paper](https://arxiv.org/abs/2612.33459v1) |
| [DABS](docs/fields/science.md#p-22657) | Simulate 88 quarters of the French economy | 39.84 s → [**228 ms**](https://arxiv.org/html/2612.22657v1#S5.T4) | [Paper](https://arxiv.org/abs/2612.22657v1) |
| [Hurricane Flood Emulator](docs/fields/science.md#p-23256) | Predict 109 neighborhood flood maps per hurricane `Amortized` | ≈ 7 h → [**170 ms**](https://arxiv.org/html/2612.23256v1#S4.SS5.SSS1.p4.1) | [Paper](https://arxiv.org/abs/2612.23256v1) |
| [RF Field Surrogate](docs/fields/science.md#p-14447) | Predict the 3D field of an MRI RF coil | 20–30 min → [**3.17 s**](https://arxiv.org/pdf/2612.14447v1#page=12) | [Paper](https://arxiv.org/abs/2612.14447v1) |
| [cuDSS × Chrono](docs/fields/science.md#p-13770) | Solve a Newton system for a flexible shell `Stage` | 2.46 s → [**972.9 ms**](https://arxiv.org/html/2612.13770v1#S3.T1) | [Paper](https://arxiv.org/abs/2612.13770v1) · [Repo](https://github.com/uwsbel/GPU-Linear-Systems) |
| [Fit2Mix](docs/fields/science.md#p-04974) | Forecast an unseen time series | 2.2336 s → [**66.8 ms**](https://arxiv.org/html/2612.04974v1#S6.SS3.p1.1) | [Paper](https://arxiv.org/abs/2612.04974v1) · [Repo](https://github.com/Oryxo/Fit2Mix) |

[↑ Contents](#fields)

<a id="cat-compute"></a>

## Optimization

| Project | Task | Baseline → Result | Links |
|:---|:---|---:|:---|
| [deblais](docs/fields/compute.md#p-10976) | Solve exact transport between two 100k-point sets | 770 s → [**662 ms**](https://arxiv.org/html/2612.10976v1#S12.T3) | [Paper](https://arxiv.org/abs/2612.10976v1) · [Repo](https://github.com/keckj/deblais) |
| [FrugalCube](docs/fields/compute.md#p-07292) | Search for short solutions to a 3×3×3 cube | 15.9 s → [**890 ms**](https://arxiv.org/html/2612.07292v1#A3.T10) | [Paper](https://arxiv.org/abs/2612.07292v1) · [Repo](https://github.com/Kiyogen24/FrugalCube) |
| [ReCALL](docs/fields/compute.md#p-08659) | Screen power-flow scenarios for infeasibility `Stage` | 2.9 s → [**19.7 µs**](https://arxiv.org/html/2612.08659v1#S5.T7) | [Paper](https://arxiv.org/abs/2612.08659v1) · [Repo](https://github.com/srafiei95/OPFCertify.jl) |

[↑ Contents](#fields)

<a id="cat-geo"></a>

## Geospatial Analysis

| Project | Task | Baseline → Result | Links |
|:---|:---|---:|:---|
| [GeoPrometheus](docs/fields/geo.md#p-44949) | Query moving points while 40,000 positions refresh each second | 627 ms → [**9 ms**](https://arxiv.org/html/2612.44949v1#S5.SS2.p4.1) | [Paper](https://arxiv.org/abs/2612.44949v1) · [Repo](https://github.com/LiuPacific/prometheus) |

[↑ Contents](#fields)

## Resources

- [Film chapters and sources](docs/film.md) · [Compare 3D workloads](docs/origins.md)
- [Acceleration techniques](docs/methods.md) · [Topic activity](docs/topics.md) · [Selection criteria](docs/method.md)
- [Reproduction data](docs/lab.md) · [Open problems](docs/ideas.md)
- [JSON](data/projects.json) · [Data dictionary](data/README.md) · [Offline explorer](index.html)

## Contributing

[Suggest a project](https://github.com/Leng-mx/awesome-one-second/issues/new?template=project.yml) or [submit a pull request](CONTRIBUTING.md) with the original timing, workload and hardware.
