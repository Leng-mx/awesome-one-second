[Awesome One Second](../../README.md) / [All categories](../../README.md#fields) / 3D Reconstruction

<a id="overview"></a>

# 3D Reconstruction

Camera pose, Gaussian splatting, mapping and 3D geometry.

**20 projects** · [Filter in explorer](https://leng-mx.github.io/awesome-one-second/#field=space) · [Timing definitions](../method.md#clock)

[NeRF plane reader](#p-49149) · [Afterfield](#p-afterfield) · [FlashSfM](#p-45186) · [InstantGS](#p-29510) · [SpanSfM](#p-spansfm) · [4K4World](#p-01299) · [DMap](#p-35478) · [FLiTo](#p-29504) · [SurfInst-GS](#p-45777) · [TokenBrush](#p-13194) · [SampleSplat](#p-34595) · [CADRoom3D](#p-06233) · [SplatWorlds](#p-40948) · [PhysMap](#p-01495) · [CamTrace](#p-22282) · [ZIPP](#p-33552) · [SDFer](#p-07916) · [LiTE](#p-32394) · [FM-RAG Fusion](#p-11304) · [Rigid 3D Alignment](#p-08181)

<a id="p-49149"></a>

## NeRF plane reader

[Weight-Space 3D Object Localization on Real-World NeRFs](https://arxiv.org/abs/2612.49149v1) · 2026-12-30

| Metric | Benchmark |
|:---|:---|
| Full task | Locate an object in a trained Tri-MipRF scene |
| Time | 449.7 ms → [**11.5 ms**](https://arxiv.org/html/2612.49149v1#A1.T3) |
| Baseline | Render four views and run MediaPipe |
| Setup | Median of 128 timing scenes at batch one with warm file caches. RTX 4500 Ada for rendering and the reader, CPU for MediaPipe. |
| Method | Read the three feature planes with separate ResNet-50 encoders and regress a 3D box directly. |
| Trade-offs | Scene fitting happens first. Across 1,288 scenes, mean 3D IoU drops from 0.351 to 0.301. Success at 0.25 IoU rises from 53.2% to 58.5%. |

[Paper](https://arxiv.org/abs/2612.49149v1) · [Table 3, four views and separate ResNet-50](https://arxiv.org/html/2612.49149v1#A1.T3) · [3D reconstruction and scene understanding](../topics.md#t-3d) · [↑ Index](#overview)

<a id="p-afterfield"></a>

## Afterfield

[Sixxxb/Afterfield](https://github.com/Sixxxb/Afterfield) · 2026-12-08 · updated 2026-12-09

| Metric | Benchmark |
|:---|:---|
| First output | Display the first Gaussian map after starting an iPhone scan |
| Time | [**170 ms**](https://github.com/Sixxxb/Afterfield/blob/256cd9938e43d39c3a8e4ed17c18b9ab03bae096/README.md#L85-L95) |
| Baseline | Offline reconstruction after capture |
| Setup | Time from tapping Start scan to the first map on an iPhone 17 Pro. The example desk scan spans 58 seconds. |
| Method | Seed Gaussians from LiDAR keyframes and schedule training on the GPU between display updates. |
| Trade-offs | The map keeps changing as the phone moves. The source gives no matched latency for an offline reconstruction. |

[Repo](https://github.com/Sixxxb/Afterfield) · [Speed table, first map on screen](https://github.com/Sixxxb/Afterfield/blob/256cd9938e43d39c3a8e4ed17c18b9ab03bae096/README.md#L85-L95) · [Gaussian splatting and rendering](../topics.md#t-gs) · [↑ Index](#overview)

<a id="p-45186"></a>

## FlashSfM

[Subsecond Structure from Motion: From Photos to Trained Gaussians in About One Second](https://arxiv.org/abs/2612.45186v1) · 2026-12-28

| Metric | Benchmark |
|:---|:---|
| Full task | Train a 3D Gaussian scene from photos (warm start) |
| Time | 349 s → [**950 ms**](https://arxiv.org/html/2612.45186v1#S4.T4) |
| Baseline | GLOMAP + InstantGS |
| Setup | RTX 4090, 13 scenes, Fastest preset, warm process |
| Method | Coarse feature votes prune image pairs. Pose estimation and Gaussian training share one process to avoid disk transfers. |
| Trade-offs | PSNR moved from 26.86 to 26.87 dB and LPIPS from 0.224 to 0.233. First reads of new scenes take longer. |
| Comparison | The baseline matches image pairs exhaustively. |

[Paper](https://arxiv.org/abs/2612.45186v1) · [Repo](https://github.com/harryzhangzhx/FlashSfM) · [Table IV, §IV-A](https://arxiv.org/html/2612.45186v1#S4.T4) · [Multiview geometry and pose](../topics.md#t-sfm) · [↑ Index](#overview)

<a id="p-29510"></a>

## InstantGS

[InstantGS: Redesigning 3D Gaussian Splatting for Subsecond Training](https://arxiv.org/abs/2612.29510v1) · 2026-12-17

| Metric | Benchmark |
|:---|:---|
| Full task | Fit 3D Gaussians to posed images |
| Time | 820 s → [**600 ms**](https://arxiv.org/html/2612.29510v1#S4.T1) |
| Baseline | Original 3DGS |
| Setup | RTX 5090, fast preset, mean over nine Mip-NeRF 360 scenes |
| Method | Training statistics guide Gaussian insertion and removal. Rasterization batches several views per optimization step. |
| Trade-offs | PSNR fell from 27.55 to 27.32 dB. LiteGS took 29.5 s. The 2.41 s quality preset reached 28.17 dB. Both times exclude SfM and 4 ms of structure tensor precomputation. |

[Paper](https://arxiv.org/abs/2612.29510v1) · [Repo](https://github.com/jonggul2/InstantGS) · [Table 1, §4.1](https://arxiv.org/html/2612.29510v1#S4.T1) · [Gaussian splatting and rendering](../topics.md#t-gs) · [↑ Index](#overview)

<a id="p-spansfm"></a>

## SpanSfM

[Leng-mx/SpanSfM](https://github.com/Leng-mx/SpanSfM) · 2026-12-28

| Metric | Benchmark |
|:---|:---|
| Full task | Recover poses and a point cloud from calibrated photos |
| Time | [**1.847 s**](https://github.com/Leng-mx/SpanSfM/blob/8ededd9a184532a3354485581c2ccac3c1fc51c8/benchmarks/results/README.md#latency) |
| Baseline | No common baseline for all 55 scenes |
| Setup | Shared A100, known intrinsics, mean of three-run medians across 55 scenes. Includes decoding and synchronization. Excludes startup and saving. |
| Method | One GPU plane sweep supplies cues for pose refinement and dense depth for fusion. |
| Trade-offs | All images registered in 36 of 55 scenes. Median time was 1.571 s overall and 962 ms on ETH3D. On a separate Mip-NeRF 360 training split, GLOMAP took 624.81 s and SpanSfM took 1.95 s with 11 fewer registrations. |
| Comparison | The headline time averages scene medians. |

[Repo](https://github.com/Leng-mx/SpanSfM) · [Per-scene results](https://github.com/Leng-mx/SpanSfM/blob/8ededd9a184532a3354485581c2ccac3c1fc51c8/benchmarks/results/README.md#latency) · [Multiview geometry and pose](../topics.md#t-sfm) · [Reproduction](../lab.md#span) · [↑ Index](#overview)

<a id="p-01299"></a>

## 4K4World

[4K4World: Photorealistic Feed-Forward 3D Gaussian Splatting at 4K Resolution](https://arxiv.org/abs/2612.01299v1) · 2026-12-01

| Metric | Benchmark |
|:---|:---|
| Full task | Build a 4K novel-view scene from sparse photos |
| Time | 226.57 s → [**2.16 s**](https://arxiv.org/html/2612.01299v1#S4.T2) |
| Baseline | BoundedGS per-scene optimization |
| Setup | DL3DV, 4K, about 20 GB VRAM, including preprocessing, prediction and refinement |
| Method | A frustum voxel grid stores more detail near the camera. Successive layers add high-resolution features to the same grid. |
| Trade-offs | Novel-view PSNR rose from 22.277 to 23.286 dB. This setting targets forward-facing scenes. Lower-resolution feed-forward systems can run faster. |

[Paper](https://arxiv.org/abs/2612.01299v1) · [Project](https://weiyixue999.github.io/4K4World.github.io/) · [Tables 2 and 1](https://arxiv.org/html/2612.01299v1#S4.T2) · [Gaussian splatting and rendering](../topics.md#t-gs) · [↑ Index](#overview)

<a id="p-35478"></a>

## DMap

[DMap: Efficient Dense Matching and Bundle Adjustment for Accurate 3D Reconstruction](https://arxiv.org/abs/2612.35478v1) · 2026-12-21

| Metric | Benchmark |
|:---|:---|
| Full task | Estimate poses for unordered photo collections |
| Time | 189 s → [**3.9 s**](https://arxiv.org/html/2612.35478v1#S3.T1) |
| Baseline | COLMAP + LoMa-G |
| Setup | One RTX 5090, standard mode, mean over 25 ETH3D scenes |
| Method | Dense local matching and geometric optimization correct pixel errors in the initial poses from a 3D model. |
| Trade-offs | Relative pose AUC at 1° rose from 78.36 to 86.97. VGGT-Ω alone took 1.5 s at 22.97 AUC. The high-resolution preset took 8.8 s. |

[Paper](https://arxiv.org/abs/2612.35478v1) · [Repo](https://github.com/cvg/dmap) · [Table 1, §4.1](https://arxiv.org/html/2612.35478v1#S3.T1) · [Multiview geometry and pose](../topics.md#t-sfm) · [↑ Index](#overview)

<a id="p-29504"></a>

## FLiTo

[FLiTo: Fast High-Fidelity 3D Generation via Image Supervision](https://arxiv.org/abs/2612.29504v1) · 2026-12-17

| Metric | Benchmark |
|:---|:---|
| Stage | Predict a 3D object latent from one image |
| Time | 4.9998 s → [**67.5 ms**](https://arxiv.org/html/2612.29504v1#A5.T4) |
| Baseline | LiTo, 25 Heun steps |
| Setup | B200, 50 Objaverse objects, one-step model, latent output only |
| Method | Image reconstruction and distribution matching against a 3D teacher preserve input detail in a single sampling step. |
| Trade-offs | Decoding to 3DGS adds 80.3 ms. The latent step alone takes about 2.35 s on an M5 Max. |

[Paper](https://arxiv.org/abs/2612.29504v1) · [Repo](https://github.com/apple-aiml-research/ml-flito) · [Table 4, Appendix D](https://arxiv.org/html/2612.29504v1#A5.T4) · [3D content generation](../topics.md#t-3dgen) · [↑ Index](#overview)

<a id="p-45777"></a>

## SurfInst-GS

[SurfInst-GS: Surface-Aligned Contrastive Instance Gaussian Splatting SLAM with Lightweight Semantic Purification and Multi-Plane Editing](https://arxiv.org/abs/2612.45777v1) · 2026-12-29

| Metric | Benchmark |
|:---|:---|
| Full task | Remove an object and fill holes in a Gaussian map |
| Time | [**2–3 s**](https://arxiv.org/html/2612.45777v1#S3.SS4.p1.1) |
| Baseline | Prior methods with additional postprocessing, no matched timing |
| Setup | Map and instances available, timed after selection |
| Method | The method splits holes along supporting surfaces, trims seams where multiple planes meet and writes the fill back to Gaussians. |
| Trade-offs | The reported 96.57% opacity coverage measures hole filling. It does not establish fidelity to the hidden texture. Mapping and instance grouping are separate. |

[Paper](https://arxiv.org/abs/2612.45777v1) · [Repo](https://github.com/zhenzhongcao/SurfInst-GS) · [Figure 5, Algorithm 3](https://arxiv.org/html/2612.45777v1#S3.SS4.p1.1) · [Gaussian splatting and rendering](../topics.md#t-gs) · [↑ Index](#overview)

<a id="p-13194"></a>

## TokenBrush

[TokenBrush: Feed-Forward Gaussian Avatar Stylization via Token Modulation](https://arxiv.org/abs/2612.13194v1) · 2026-12-08

| Metric | Benchmark |
|:---|:---|
| Full task | Restyle a 3D Gaussian human avatar |
| Time | 1793 s → [**710 ms**](https://arxiv.org/html/2612.13194v1#S4.T1) |
| Baseline | SGSST |
| Setup | RTX 6000 Ada, one subject and one style, voxel-aligned Gaussian input |
| Method | Style conditioning on feature tokens produces a stylized avatar without optimizing each new style. |
| Trade-offs | Anime ArtFID improved from 19.43 to 11.67 while multiview inconsistency rose from 0.074 to 0.081. Converting other 3DGS formats can add about 21 s. |

[Paper](https://arxiv.org/abs/2612.13194v1) · [Project](https://visionary-laboratory.github.io/TokenBrush) · [Table 1, input conversion](https://arxiv.org/html/2612.13194v1#S4.T1) · [Digital humans and avatars](../topics.md#t-avatar) · [↑ Index](#overview)

<a id="p-34595"></a>

## SampleSplat

[SampleSplat: Efficient Feed-Forward 3D Gaussian Splatting via Scene-Aware Spatial Sampling](https://arxiv.org/abs/2612.34595v1) · 2026-12-21

| Metric | Benchmark |
|:---|:---|
| Full task | Reconstruct a Gaussian scene from a single image |
| Time | 3.20308 s → [**90.97 ms**](https://arxiv.org/html/2612.34595v1#S4.T5) |
| Baseline | SHARP |
| Setup | DL3DV, native 540 × 960 resolution. The table does not specify inference hardware. |
| Method | Image features and geometry determine which 3D anchors receive Gaussians, decoupling the point budget from the pixel count. |
| Trade-offs | PSNR rose from 17.43 to 22.01 dB with 64,800 Gaussians. UniSHARP took 238.89 ms and still achieved better DISTS. |

[Paper](https://arxiv.org/abs/2612.34595v1) · [Table 5](https://arxiv.org/html/2612.34595v1#S4.T5) · [Gaussian splatting and rendering](../topics.md#t-gs) · [↑ Index](#overview)

<a id="p-06233"></a>

## CADRoom3D

[CADRoom3D: One Image, Shared Geometry, Structured Rooms](https://arxiv.org/abs/2612.06233v1) · 2026-12-03

| Metric | Benchmark |
|:---|:---|
| Stage | Recover an eight-object CAD layout from a room photo |
| Time | 2.5 s → [**63 ms**](https://arxiv.org/html/2612.06233v1#S4.T4) |
| Baseline | SUFLECA |
| Setup | RTX 3090 Ti, one hypothesis per object, after segmentation and preprocessing |
| Method | Shared image features feed separate heads for planes, object poses and shape retrieval. |
| Trade-offs | Including YOLOE segmentation brings the total to 86 ms. SPARC takes 267 ms for eight objects and wins in single-object scenes. |

[Paper](https://arxiv.org/abs/2612.06233v1) · [Table 4, §4.3](https://arxiv.org/html/2612.06233v1#S4.T4) · [3D reconstruction and scene understanding](../topics.md#t-3d) · [↑ Index](#overview)

<a id="p-40948"></a>

## SplatWorlds

[SplatWorlds: Scaling Visual Environment Diversity with 3D Gaussian Splatting World Model for Generalizable Robot Manipulation](https://arxiv.org/abs/2612.40948v1) · 2026-12-24

| Metric | Benchmark |
|:---|:---|
| Amortized | Re-render a robot interaction in a new 3D environment |
| Time | 6645.6 s → [**3.2 s**](https://arxiv.org/html/2612.40948v1#S4.T1) |
| Baseline | Cosmos 3 video generation |
| Setup | One H20, eight offline workers, Difix disabled, elapsed time divided by sample count |
| Method | Separating the background from object interactions lets a Gaussian scene renderer reuse motions and geometry. |
| Trade-offs | Repair raises cost to 204.6 s per sample. Including scene creation and real-world collection gives 1,054.8 s per sample in the paper’s example. Single-request latency is unknown. |
| Comparison | Excludes scene and motion asset creation. |

[Paper](https://arxiv.org/abs/2612.40948v1) · [Project](https://vpx-ecnu.github.io/SplatWorlds-web) · [Table 1, §4.2](https://arxiv.org/html/2612.40948v1#S4.T1) · [Gaussian splatting and rendering](../topics.md#t-gs) · [↑ Index](#overview)

<a id="p-01495"></a>

## PhysMap

[PhysMap: Online Gaussian Splatting Mapping of Physical Parameters for Interactive Scenes](https://arxiv.org/abs/2612.01495v1) · 2026-12-01

| Metric | Benchmark |
|:---|:---|
| Stage | Estimate material properties on a live object map |
| Time | 26 s → [**1.5 s**](https://arxiv.org/html/2612.01495v1#S3.T13) |
| Baseline | PIXIE |
| Setup | ScanNet, RTX 4090, per-scene overhead beyond SLAM |
| Method | Features already used to recognize objects also predict physical properties such as density and elasticity. |
| Trade-offs | Material classification accuracy was 66.9% on ScanNet. Overhead on Replica was 0.8 s. Building the map is separate. |

[Paper](https://arxiv.org/abs/2612.01495v1) · [Repo](https://github.com/Lab-of-AI-and-Robotics/PhysMap) · [Supplementary Table S13, Table 1](https://arxiv.org/html/2612.01495v1#S3.T13) · [Mapping and localization](../topics.md#t-slam) · [↑ Index](#overview)

<a id="p-22282"></a>

## CamTrace

[CamTrace: Emergent Correspondence in Image-to-3D Generators Reveals the Camera Pose](https://arxiv.org/abs/2612.22282v1) · 2026-12-14

| Metric | Benchmark |
|:---|:---|
| Stage | Align an image-generated 3D object to its camera |
| Time | 6.4 s → [**600 ms**](https://arxiv.org/html/2612.22282v1#S3.T1) |
| Baseline | FoundationPose |
| Setup | SA-3DAO, median per object, one EPYC 9455 CPU thread versus an H200 NVL |
| Method | Voxel-to-pixel matches from cross-attention yield a geometric camera estimate without repeated rendering and comparison. |
| Trade-offs | With SAM 3D, ADD-S@0.1 rose from 0.51 to 0.78. This times localization alone. Hardware differs across the two methods. |

[Paper](https://arxiv.org/abs/2612.22282v1) · [Project](https://oscarbreiner.github.io/camtrace/) · [Table 1, evaluation protocol](https://arxiv.org/html/2612.22282v1#S3.T1) · [Camera and object pose estimation](../topics.md#t-pose) · [↑ Index](#overview)

<a id="p-33552"></a>

## ZIPP

[ZIPP: Fast and Pixel-Precise Refinement of 3D Reconstructions](https://arxiv.org/abs/2612.33552v1) · 2026-12-20

| Metric | Benchmark |
|:---|:---|
| Stage | Refine multiview matches per image |
| Time | 3.46 s → [**11.3 ms**](https://arxiv.org/html/2612.33552v1#S4.SS2.p2.1) |
| Baseline | RoMa v2 per image |
| Setup | RTX PRO 6000, ETH3D, including feature extraction and local alignment |
| Method | Reprojecting initial 3D points into neighboring views restricts feature search to small regions. |
| Trade-offs | Pose AUC at 1° moved from 87.09 to 87.10. Decoding, initial reconstruction and subsequent bundle adjustment are outside this timing. |

[Paper](https://arxiv.org/abs/2612.33552v1) · [Project](https://xth430.github.io/zipp/) · [Table 1, §4.2](https://arxiv.org/html/2612.33552v1#S4.SS2.p2.1) · [Multiview geometry and pose](../topics.md#t-sfm) · [↑ Index](#overview)

<a id="p-07916"></a>

## SDFer

[SDFer: A Feed Forward Signed Distance Function Model](https://arxiv.org/abs/2612.07916v1) · 2026-12-04

| Metric | Benchmark |
|:---|:---|
| Full task | Recover and query a 3D signed distance field |
| Time | 3.42 s → [**116 ms**](https://arxiv.org/html/2612.07916v1#S4.SS1.p6.1) |
| Baseline | TripoSR + TSDF total |
| Setup | RTX PRO 6000 Blackwell, FP32, median for 32,768 distance queries per object |
| Method | An image encoder builds triplanes that return signed distances directly without extracting a mesh. |
| Trade-offs | The representation costs 115 ms and batched queries about 1 ms. Disk reads are excluded. GSO F@0.01 rose from 0.257 to 0.550. |

[Paper](https://arxiv.org/abs/2612.07916v1) · [§4.1 timing, Table 1](https://arxiv.org/html/2612.07916v1#S4.SS1.p6.1) · [3D reconstruction and scene understanding](../topics.md#t-3d) · [↑ Index](#overview)

<a id="p-32394"></a>

## LiTE

[Many Steps, One Pass: Latent Trajectory Simulation for Efficient LiDAR Scene Completion](https://arxiv.org/abs/2612.32394v1) · 2026-12-19

| Metric | Benchmark |
|:---|:---|
| Full task | Complete a 3D scene from sparse LiDAR |
| Time | 2.83 s → [**970 ms**](https://arxiv.org/html/2612.32394v1#A8.p2.1) |
| Baseline | LiFlow teacher |
| Setup | One H800, four-step student |
| Method | The student models several latent updates inside one backbone pass and restores observations using visibility cues. |
| Trade-offs | The authors report gains over the teacher after refinement. Acquisition and downstream decisions are outside the scene-completion time. |

[Paper](https://arxiv.org/abs/2612.32394v1) · [Repo](https://github.com/Chandery/LiTE-LiDAR-Trajectory-Evolution) · [Appendix H, §3.2](https://arxiv.org/html/2612.32394v1#A8.p2.1) · [LiDAR and scene completion](../topics.md#t-lidar) · [↑ Index](#overview)

<a id="p-11304"></a>

## FM-RAG Fusion

[FM-RAG Fusion: Globally Consistent Open-Vocabulary Hierarchical Spatial Memory for Online Robots](https://arxiv.org/abs/2612.11304v1) · 2026-12-07

| Metric | Benchmark |
|:---|:---|
| One step | Update an open-vocabulary 3D map per frame |
| Time | 1.17881 s → [**272.44 ms**](https://arxiv.org/html/2612.11304v1#S7.T8) |
| Baseline | FM-Fusion |
| Setup | RTX 5080, 1,124 consecutive HM3D RGB-D frames, asynchronous cycle time |
| Method | A lighter segmenter and one spatial hash lookup handle the foreground update while multiview semantic checks run in the background. |
| Trade-offs | Updates overlap. Fully grounded answers rose from 30% to 40% over 100 localization questions. Answer generation takes additional time. |

[Paper](https://arxiv.org/abs/2612.11304v1) · [Table VIII, §VII-A](https://arxiv.org/html/2612.11304v1#S7.T8) · [Mapping and localization](../topics.md#t-slam) · [↑ Index](#overview)

<a id="p-08181"></a>

## Rigid 3D Alignment

[Rigid 3D Object Alignment: Optimization vs. Feed-Forward Prediction](https://arxiv.org/abs/2612.08181v1) · 2026-12-04

| Metric | Benchmark |
|:---|:---|
| Full task | Predict the rigid transform for part assembly |
| Time | [**&lt; 1 s**](https://arxiv.org/html/2612.08181v1#S5.p2.1) |
| Baseline | Iterative differentiable rendering, several minutes |
| Setup | 2,360 held-out asset pairs with reference views, unspecified inference hardware |
| Method | A robot vision-language-action model uses separate translation and rotation heads to predict an initial assembly pose in one pass. |
| Trade-offs | Accuracy fell from 79.36% to 37.55%, with large rotation errors. The result may initialize refinement. The source gives an upper bound only. |

[Paper](https://arxiv.org/abs/2612.08181v1) · [Repo](https://github.com/MacPaw/rigid-3d-alignment) · [§5, Table 1, abstract](https://arxiv.org/html/2612.08181v1#S5.p2.1) · [3D reconstruction and scene understanding](../topics.md#t-3d) · [↑ Index](#overview)
