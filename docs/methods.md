[Awesome One Second](../README.md#fields)

# Acceleration techniques

[Caching and precomputation](#m1) · [Search and pruning](#m2) · [Compact representations](#m3) · [Distillation and fewer steps](#m4) · [Direct prediction](#m5) · [Kernels and parallelism](#m6) · [Scheduling and pipelining](#m7)

<a id="m1"></a>

## Caching and precomputation

[20 projects in explorer](https://leng-mx.github.io/awesome-one-second/#route=Caching%20and%20precomputation)

| Project | Technique | Scope | Result |
|:---|:---|:---|---:|
| [SpanSfM](fields/space.md#p-spansfm) | One GPU plane sweep supplies cues for pose refinement and dense depth for fusion. | Task | 1.847 s |
| [SplatWorlds](fields/space.md#p-40948) | Separating the background from object interactions lets a Gaussian scene renderer reuse motions and geometry. | Amortized | 3.2 s |
| [FasterOmni](fields/vision.md#p-46762) | Keyframe selection, prefetching and cross-turn encoder caching avoid decoding an entire video twice. | Task | 1.01 s |
| [Pen Spinning (Jiayi Weng)](fields/robot.md#p-weng) | A 365-byte loop encodes the spinning motion. Changing the grip adapts it to a new diameter without trial drops on the new pen. | Task | 1.3 s |
| [LongContextVLA](fields/robot.md#p-03534) | Incremental visual and state updates preserve history while grouped decoding runs reasoning and action generation in parallel. | Step | 824 ms |
| [Project Alicization](fields/speech.md#p-28911) | Loading known voice references at startup removes conditioning work from the first request. | Stage | 72.9 ms |
| [Unwrite](fields/language.md#p-04321) | The model tracks a compressed difference from the state it would have without a record. Applying the difference avoids rereading later tokens. | Task | 370 ms |
| [ESPA](fields/language.md#p-29160) | An append-only context layout concentrates trimming and folding into occasional turns, preserving reusable prefixes. | First output | 50–80 ms |
| [RelScan](fields/retrieval.md#p-22760) | Precomputed visual and spatial relations turn recurring queries such as which chairs are near the whiteboard into table lookups. | Task | 0.8 ms |
| [Gouri](fields/dev.md#p-gouri) | A Go shell calls the system WebView directly and reuses a shared build cache to narrow recompilation. | Task | 540 ms |
| [Moodist](fields/systems.md#p-45769) | Compiling the source and target sharding layouts into communication operations sends each shard directly to its destination. | Task | 496 ms |
| [ADAPT](fields/imaging.md#p-08723) | Denoising and registration weights carry over from the previous slice. Aligned residuals determine whether to borrow neighboring information. | Step | 472 ms |
| [ReCALL](fields/compute.md#p-08659) | A small set of offline solves produces half-space certificates. Screening checks whether a new load vector falls inside these regions. | Stage | 19.7 µs |
| [Aqua](fields/networks.md#p-16756) | Satellite phase information gives a precomputed routing cost table. Stored predecessors reconstruct the recovery path. | Task | 1.695 ms |
| [HighwayRAG](fields/retrieval.md#p-36907) | A precompiled passage graph incorporates entity-mediated walks offline. The passage-only configuration uses one propagation step at query time. | Task | 2.242 ms |
| [Picobox](fields/systems.md#p-16603) | Keep mutable state in guest memory and let branches share unchanged pages. | Task | 3.4 ms |
| [MirrorDesk (Eidolon)](fields/systems.md#p-21689) | Fork the desktop inside the sandbox kernel, share memory pages and bound garbage collection. | Task | 51.8 ms |
| [SPX](fields/eda.md#p-29878) | Precompute a shared set of poles for a power grid and reuse the operator across current traces. | Stage | 339 ms |
| [Glancer](fields/robot.md#p-24607) | Cache overlapping video context and answer completion and failure questions with one model pass. | Step | 29 ms |
| [AgentSession](fields/systems.md#p-48137) | Send just the new message and splice it into the token history already held by the serving engine. | First output | 253.2 ms |

<a id="m2"></a>

## Search and pruning

[31 projects in explorer](https://leng-mx.github.io/awesome-one-second/#route=Search%20and%20pruning)

| Project | Technique | Scope | Result |
|:---|:---|:---|---:|
| [FlashSfM](fields/space.md#p-45186) | Coarse feature votes prune image pairs. Pose estimation and Gaussian training share one process to avoid disk transfers. | Task | 950 ms |
| [SurfInst-GS](fields/space.md#p-45777) | The method splits holes along supporting surfaces, trims seams where multiple planes meet and writes the fill back to Gaussians. | Task | 2–3 s |
| [ZIPP](fields/space.md#p-33552) | Reprojecting initial 3D points into neighboring views restricts feature search to small regions. | Stage | 11.3 ms |
| [FM-RAG Fusion](fields/space.md#p-11304) | A lighter segmenter and one spatial hash lookup handle the foreground update while multiview semantic checks run in the background. | Step | 272.44 ms |
| [SABER](fields/video.md#p-44427) | A vision-language model programs large motions before a refinement pass adjusts colors and transparent edges within a discrete palette. | Task | 1.17 s |
| [EfficientStream](fields/vision.md#p-17232) | Chunked visual memory and on-demand KV retrieval let the model reuse context without rebuilding the stream. | Task | 850 ms |
| [Crop-window Assigner](fields/vision.md#p-06804) | The assigner evaluates candidate masks inside crop windows, avoiding repeated full-image operations. | Stage | 7 ms |
| [PocketTAKE](fields/motion.md#p-20783) | The sampler reuses a four-frame body representation and cuts the sampling schedule from 64 to 16 steps. | Task | 336.5 ms |
| [FastScoreHMR](fields/motion.md#p-12390) | Short diffusion trajectories approximate repeated score-guided corrections on top of an existing pose estimator. | Stage | 2.5 ms |
| [FlashRobo](fields/robot.md#p-36461) | Shorter reasoning, a draft model with higher token acceptance and fused decoding kernels reduce the cost per turn. | Stage | est. 1.3 s |
| [WM4VLA](fields/robot.md#p-17132) | DMD2 distills denoising to one step. A lightweight VAE decodes only the future frame needed for the decision. | Stage | 31.3 ms |
| [PodeRUA-2B](fields/robot.md#p-45377) | A smaller vocabulary and quantized weights reduce cost. Repeated program templates guide speculative decoding. | Step | 220 ms |
| [CUE-VLA](fields/robot.md#p-01383) | A gate requests full inference only when a new action may diverge from a corrected cached action. | Step | 11.18 ms |
| [FocalRoute](fields/robot.md#p-16444) | Routing keeps the 96 most relevant tokens and summarizes remaining context in 32 more. | Step | 16.76 ms |
| [DexReach](fields/planning.md#p-17331) | Parallel checks combine finger contact, arm inverse kinematics and collision avoidance to find feasible pre-grasp trajectories. | Task | 600 ms |
| [Fast-CogNav](fields/planning.md#p-38771) | 3D boxes merge observations. Confidence gates further reasoning, and the scene graph updates every other step. | Step | 810 ms |
| [GemNav On-Board](fields/planning.md#p-12066) | A one-pass discrete trajectory readout replaces token-by-token generation. Precision varies by module. | Step | 398 ms |
| [FABLoc](fields/language.md#p-17924) | A frozen encoder compares observed and predicted states. An alarm triggers a backward search for the likely first mistake. | Step | 14.7 ms |
| [SFR](fields/retrieval.md#p-02064) | Selected sentences from the first pass adjust the query vector for a second retrieval without generating intermediate reasoning. | Task | 41.9 ms |
| [MAGNET](fields/retrieval.md#p-16618) | Prior evidence guides attention at each hop. Reusable document KV states and direct access to vLLM attention statistics reduce work. | Stage | 2.16 s |
| [Remask to Repair](fields/dev.md#p-26721) | Localized masking and repair run first. Test results determine whether a full rewrite is needed. | Task | 2.1 s |
| [Deckard FFmpeg](fields/dev.md#p-deckard) | Binary search over Matroska cluster boundaries avoids parsing packets from the beginning. | Stage | 0.17 ms |
| [Superlog Photon](fields/dev.md#p-04258) | A small encoder runs only on new templates. Investigation feedback updates online window scores. | Task | 84 µs |
| [ESP (O₃)](fields/systems.md#p-27524) | A join tree orders semijoins without repeatedly scanning a growing set of relations during planning. | Stage | 13.3 ms |
| [FrugalCube](fields/compute.md#p-07292) | Parallel searches explore the cube and its inverse, switching to exact lookup within eight moves of the goal. | Task | 890 ms |
| [RT-Glance](fields/planning.md#p-35707) | Use the previous driving plan to select views, refresh tokens and decide when to run reasoning. | Step | 81 ms |
| [GeoPrometheus](fields/geo.md#p-44949) | Index the latest visible positions so a selective query reads about 40 records out of 40,000. | Task | 9 ms |
| [LeShell](fields/planning.md#p-27309) | Learn progress from frozen state embeddings and use it to rank a small beam of action proposals. | Step | 7 ms |
| [STATE](fields/science.md#p-48897) | Find a least-time path over a grid of ocean depths and integrate travel time along a smoothed curve. | Task | 580 ms |
| [ST-Planner](fields/planning.md#p-48026) | Look up space-time distances to obstacles and adapt the search step to the available clearance. | Step | 6.78 ms |
| [blsd](fields/storage.md#p-blsd) | Read only the metadata needed for the selected columns, sort compact indices and stream formatted entries. | Task | 746.56 ms |

<a id="m3"></a>

## Compact representations

[18 projects in explorer](https://leng-mx.github.io/awesome-one-second/#route=Compact%20representations)

| Project | Technique | Scope | Result |
|:---|:---|:---|---:|
| [4K4World](fields/space.md#p-01299) | A frustum voxel grid stores more detail near the camera. Successive layers add high-resolution features to the same grid. | Task | 2.16 s |
| [SampleSplat](fields/space.md#p-34595) | Image features and geometry determine which 3D anchors receive Gaussians, decoupling the point budget from the pixel count. | Task | 90.97 ms |
| [StreamRender-H3](fields/video.md#p-39090) | Sequence-parallel attention, reusable KV buffers and metadata, and shape-specific kernels reduce overhead. | Stage | 217.96 ms |
| [ClipFactor](fields/video.md#p-08177) | The center frame stores shared appearance. Compact 3D spatiotemporal features represent changes. | Amortized | 98 ms |
| [FALD-Stereo](fields/vision.md#p-10300) | High-pass masks separate detail from context. Distillation transfers supervision where teachers agree. | Task | 19 ms |
| [RoomActor](fields/motion.md#p-08348) | A height map guides target localization before the model generates motion in meters. Training uses verified synthetic video. | Task | 120 ms |
| [Frozen Eyes](fields/planning.md#p-06637) | Frozen DINOv2 features pool to a 2 × 2 grid. The world model rolls out plans on this compact state. | Task | 632 ms |
| [TRACE-J](fields/planning.md#p-08977) | After correcting candidate order, the model reads the first-token distribution directly and revisits uncertain history only. | Step | 433 ms |
| [VoXtream3](fields/speech.md#p-07804) | Four decoding steps handle 32 audio codebooks by predicting the other 28 together from a continuous representation. | First output | 20 ms |
| [BlinkAgent](fields/language.md#p-26032) | A small set of learned tokens compresses screen history. Prefill predicts actions directly, reserving autoregressive generation for speech. | Step | 2.05 s |
| [EdgeVDB](fields/retrieval.md#p-07423) | HNSW adjacency lists keep long-range edges pointing in different directions to limit search cost on memory-constrained devices. | Task | 0.48 ms |
| [Physics Dogma](fields/science.md#p-23728) | A deformation basis learned from impact snapshots reduces the system from 27,783 coordinates to 46. | Task | 2.915 s |
| [NG-RC](fields/science.md#p-07658) | Lagged observations form features for a linear readout trained with ridge regression, avoiding iterative fitting. | Task | 720 ms |
| [Multiport PCB Extraction](fields/eda.md#p-32981) | One excitation per port and a reduced basis shared across the frequency sweep avoid resolving the full system for each input. | Task | 537 ms |
| [svlang-sdk](fields/eda.md#p-03431) | The Arrow C Data Interface exposes typed entity columns to PyArrow without serializing and parsing a 6.16 MiB JSON payload. | Stage | 0.899 ms |
| [Constella Zero](fields/retrieval.md#p-32363) | Replace the query encoder with a lookup table while keeping the passage index frozen. | Task | 1.113 ms |
| [Crumple](fields/image.md#p-47361) | Deform a textured sheet from the product silhouette and rasterize it under varied lights and rotations. | Task | 3.6 s |
| [TachyonVM](fields/storage.md#p-tachyonvm) | Identify zero pages and regular memory patterns and store them in a compact checkpoint format. | Task | 20.844 ms |

<a id="m4"></a>

## Distillation and fewer steps

[23 projects in explorer](https://leng-mx.github.io/awesome-one-second/#route=Distillation%20and%20fewer%20steps)

| Project | Technique | Scope | Result |
|:---|:---|:---|---:|
| [FLiTo](fields/space.md#p-29504) | Image reconstruction and distribution matching against a 3D teacher preserve input detail in a single sampling step. | Stage | 67.5 ms |
| [LiTE](fields/space.md#p-32394) | The student models several latent updates inside one backbone pass and restores observations using visibility cues. | Task | 970 ms |
| [FoldGI](fields/image.md#p-22691) | A feed-forward model initializes the Gaussians and a learned update rule refines them in eight rounds. | Task | 220 ms |
| [DreamLite2](fields/image.md#p-12225) | A 390M-parameter hybrid attention backbone supports generation and editing with fewer denoising steps and a cheaper decoder. | Task | 1.926 s |
| [RnV](fields/image.md#p-12476) | Separate constraints on makeup detail and identity allow a single Qwen-Image evaluation to replace 40. | Task | 630 ms |
| [One-Step Inversion](fields/image.md#p-17929) | A learned one-step inverter aligns content and style before a frozen SANA-Sprint model composes the image. | Task | 980 ms |
| [PixelPrism](fields/image.md#p-27478) | The backbone stays on a 512 grid. A small branch adds high-frequency detail at each step and reuses the preview. | Task | 1.89 s |
| [ColorMF](fields/image.md#p-46793) | A single pass maps luminance and random noise to chrominance. Changing the noise produces alternative colorizations. | Amortized | 2.5 ms |
| [ML-2DGS](fields/image.md#p-05695) | After content-aware initialization, a shared network uses rendering gradients to predict Gaussian parameter updates. | Task | 73.7 ms |
| [GaussLM](fields/image.md#p-03592) | Per-Gaussian curvature, learned damping and step sizes prioritize regions with large residuals. | Task | 17 ms |
| [AXEL](fields/video.md#p-41284) | Spatial and temporal axes use separate attention operations. A parallel branch captures long-range dependencies. | Task | 720 ms |
| [Relay Forcing](fields/video.md#p-43772) | A teacher trained for streaming produces short consecutive chunks. Distillation reduces sampling steps. | Step | 440 ms |
| [LynnReal Omni-Flash](fields/video.md#p-11071) | Distillation reduces denoising to three passes. A lightweight VAE shortens decoding. | Task | 479 ms |
| [LinearEWM](fields/video.md#p-10559) | Linear-time state updates process long histories while retaining cross-view information. Distillation reduces generation to four steps. | Task | ≈ 1 s |
| [EdgeWAM](fields/robot.md#p-08581) | Grouped readouts from shallow video layers feed a one-step decoder that incorporates kinematics. | Step | 122 ms |
| [CoRe-WAM](fields/robot.md#p-36925) | Training aligns conditioning between video and action branches so a single action evaluation can use predicted visual information. | Step | 281.38 ms |
| [RAPID](fields/planning.md#p-12293) | Conditioning diffusion on the target route accounts for road structure and motion constraints during sampling. | Task | 1.407 s |
| [Hojo-TTS-Light V2](fields/speech.md#p-20795) | The model predicts continuous speech latents and distills the diffusion head to a single evaluation. | First output | 11.9 ms |
| [GenGR](fields/imaging.md#p-22206) | Learning a conditional distribution over Gaussian parameters lets the model sample a representation for a new scan directly. | Task | 270 ms |
| [S-GRS](fields/imaging.md#p-12525) | A model trained offline transforms new projection geometries into target sinograms in one pass. | Stage | 69 ms |
| [DRF](fields/imaging.md#p-43352) | A deterministic residual flow predicts missing detail in one network call, replacing iterative diffusion. | Task | 71 ms |
| [Lensless Live](fields/imaging.md#p-38406) | After mask calibration, Wiener deconvolution feeds a diffusion restoration model distilled to one forward pass. | Task | 738.52 ms |
| [StreamFlowTSE](fields/speech.md#p-42954) | Refine the buffered mixture directly and track which speaker appeared in earlier outputs. | First output | 79.3 ms |

<a id="m5"></a>

## Direct prediction

[28 projects in explorer](https://leng-mx.github.io/awesome-one-second/#route=Direct%20prediction)

| Project | Technique | Scope | Result |
|:---|:---|:---|---:|
| [TokenBrush](fields/space.md#p-13194) | Style conditioning on feature tokens produces a stylized avatar without optimizing each new style. | Task | 710 ms |
| [CADRoom3D](fields/space.md#p-06233) | Shared image features feed separate heads for planes, object poses and shape retrieval. | Stage | 63 ms |
| [PhysMap](fields/space.md#p-01495) | Features already used to recognize objects also predict physical properties such as density and elasticity. | Stage | 1.5 s |
| [CamTrace](fields/space.md#p-22282) | Voxel-to-pixel matches from cross-attention yield a geometric camera estimate without repeated rendering and comparison. | Stage | 600 ms |
| [SDFer](fields/space.md#p-07916) | An image encoder builds triplanes that return signed distances directly without extracting a mesh. | Task | 116 ms |
| [Rigid 3D Alignment](fields/space.md#p-08181) | A robot vision-language-action model uses separate translation and rotation heads to predict an initial assembly pose in one pass. | Task | &lt; 1 s |
| [KU²OCR](fields/vision.md#p-39435) | Joint line and character supervision trains the recognizer. Text-block geometry determines reading order. | Task | 722.08 ms |
| [screen2tex](fields/vision.md#p-32425) | Tight cropping and INT8 distillation move recognition to the CPU. Difficult samples can escalate to a larger teacher. | Task | 458 ms |
| [GenesisPi](fields/vision.md#p-05871) | Coordinates within one geometric element attend to each other and decode in parallel. | Stage | 110 ms |
| [Crescent Moon](fields/vision.md#p-09967) | The model appends 48 groups of empty slots to frozen visual tokens and predicts boxes and classes in parallel. | Task | 90 ms |
| [Lento 1.0](fields/robot.md#p-18627) | A compact semantic scene description lets the model invoke existing robot skills with short Python snippets. | Step | 890 ms |
| [ReFlex](fields/robot.md#p-42731) | A risk monitor learns from failures and calibrates on a few demonstrations. Recovery adapts to current object positions. | Step | 180 ms |
| [Fast-RUA](fields/robot.md#p-06021) | Resident Python tools handle geometry and kinematics. Post-training teaches the model to produce concise plans and tool calls. | Step | &lt; 1 s |
| [R-HDLO](fields/planning.md#p-11634) | Adapting simulation priors to a specific hose lets learned dynamics evaluate candidate actions in batches. | Step | ≈ 1.07 s |
| [AMoMo](fields/planning.md#p-29449) | A video model treats first contact as the first waypoint and predicts motion in one pass without generating and tracking future frames. | Task | 352 ms |
| [IntentSum](fields/language.md#p-13160) | Compact text representations of screens and actions feed a fine-tuned 247M-parameter FLAN-T5 model. | Task | 1.014 s |
| [ICL vs FT](fields/language.md#p-03778) | A LoRA adapter fine-tuned on examples of fixed rules removes the long prompt at inference. | First output | 380 ms |
| [MusicMind](fields/retrieval.md#p-16518) | Joint training on keywords and natural-language requests replaces repeated prompts and a second retrieval check. | Task | ≈ 500 ms |
| [ICC-AIRMap-CA](fields/networks.md#p-02118) | Tuning twelve parameters followed by one cross-attention pass replaces per-deployment Gaussian process fitting. | Task | 56.6 ms |
| [SegLite-CT](fields/imaging.md#p-32524) | A small dilated convolutional network processes the volume in one pass and avoids overlapping windows. | Task | 550 ms |
| [AmoRET](fields/science.md#p-06445) | A posterior estimator trained on synthetic spectra amortizes repeated simulations across new planets. | Task | 50 ms |
| [Survey-Anchored World Model](fields/science.md#p-33459) | The model compresses horizontal state while preserving vertical strata. Each update restores fine detail from the survey state. | Task | 700 ms |
| [Hurricane Flood Emulator](fields/science.md#p-23256) | The model encodes water levels, predicts recurrently and decodes neighborhood maps over an 18-hour horizon. | Amortized | 170 ms |
| [RF Field Surrogate](fields/science.md#p-14447) | A conditional 3D U-Net learns from simulated coil parameters and spatial coordinates to predict fields for new configurations. | Task | 3.17 s |
| [Fit2Mix](fields/science.md#p-04974) | After fitting local seasonality and residuals, a readout with 2,430 shared parameters combines predictions by reliability. | Task | 66.8 ms |
| [L3Voice](fields/speech.md#p-14970) | Fit a ridge regression directly to a middle layer of the language model. | Stage | 2.42 s |
| [NeRF plane reader](fields/space.md#p-49149) | Read the three feature planes with separate ResNet-50 encoders and regress a 3D box directly. | Task | 11.5 ms |
| [COWLS U-Net](fields/imaging.md#p-48100) | Predict three light components and lens parameters in a shared U-Net trained on simulated observations. | Stage | 8.5 ms |

<a id="m6"></a>

## Kernels and parallelism

[22 projects in explorer](https://leng-mx.github.io/awesome-one-second/#route=Kernels%20and%20parallelism)

| Project | Technique | Scope | Result |
|:---|:---|:---|---:|
| [InstantGS](fields/space.md#p-29510) | Training statistics guide Gaussian insertion and removal. Rasterization batches several views per optimization step. | Task | 600 ms |
| [DMap](fields/space.md#p-35478) | Dense local matching and geometric optimization correct pixel errors in the initial poses from a 3D model. | Task | 3.9 s |
| [SPAR-9B](fields/robot.md#p-22941) | Prefix caching, speculative decoding of the action suffix and persistent fused kernels reduce work while retaining precision in recurrent state. | Step | 148.7 ms |
| [vla-hip](fields/robot.md#p-13120) | Specialized HIP kernels fuse policy operations. An independent CPU implementation checks numerical agreement per model. | Step | 129.4 ms |
| [LiteVA](fields/robot.md#p-07734) | A compact vision network uses task IDs from a production scheduler to predict whole action chunks. | Step | 14.2 ms |
| [FAR](fields/robot.md#p-07966) | CUDA Graphs and selective compilation reduce dispatch overhead. Fixed task conditioning moves offline. | Step | 7.81 ms |
| [Vec-DESPOT](fields/planning.md#p-19910) | Storing the same fields of possible worlds contiguously lets CPU vector instructions evaluate multiple futures at once. | Step | budget 100 ms |
| [FLINT](fields/planning.md#p-00757) | Heat flow improves the full path while accounting for endpoints, collision and torque constraints. | Task | 41 ms |
| [PACT-TTS](fields/speech.md#p-43749) | Word boundaries give audio frames and codebooks a shared timeline for parallel synthesis. Training can focus locally on mispronounced words. | Task | 630 ms |
| [cohere-metal](fields/speech.md#p-cohere-metal) | Handwritten Metal kernels and a 4-bit decoder transcribe in-memory audio with a median duration of 5.8 s. | Task | 16.1 ms |
| [MARS](fields/retrieval.md#p-04573) | Partitioned reductions combine partial scores, leaving few documents for expensive reranking. Matrix units accelerate MaxSim. | Task | 9.7 ms |
| [gpucc](fields/dev.md#p-gpucc) | GPU kernels handle preprocessing, parsing, register allocation and object generation. The host moves data. | Task | ≈ 60 ms |
| [fastsh](fields/dev.md#p-fastsh) | A resident Rust process batches commands, shares file traversal and closes child-process pipes promptly. | Stage | 750 ms |
| [Anydev-Auto](fields/systems.md#p-10445) | A coding agent rewrites inference routines. Speed and correctness checks feed the results of previous attempts back into the next evaluation. | Stage | 920.9 ms |
| [KPSplat](fields/imaging.md#p-26326) | Projection-domain accumulation of sparse radial samples avoids convolution on a full oversampled grid at every iteration. | Task | 370 ms |
| [DABS](fields/science.md#p-22657) | A differentiable JAX simulator batches state updates for firms, households and banks while enforcing accounting constraints. | Task | 228 ms |
| [cuDSS × Chrono](fields/science.md#p-13770) | GPU analysis, factorization and back substitution solve a sparse system of dimension 485,817. Later steps can reuse the structural analysis. | Stage | 972.9 ms |
| [deblais](fields/compute.md#p-10976) | A network simplex solver generates improving edges on demand and avoids storing every pairwise cost. | Task | 662 ms |
| [YiMu v1](fields/video.md#p-45409) | Use FP8 projections and communication, BF16 attention and parallel frame decoding. | First output | 900 ms |
| [Warp STT](fields/speech.md#p-warp-stt) | Run speech recognition across four WebAssembly threads with relaxed SIMD. | First output | 13.3 ms |
| [MarisSim](fields/imaging.md#p-48631) | Trace acoustic paths with OptiX and combine their phases on the GPU to form the sonar image. | Step | 6.45 ms |
| [Warp TTS](fields/speech.md#p-warp-tts) | Unroll the synthesis kernels with relaxed SIMD and emit audio in small chunks. | First output | 0.64 ms |

<a id="m7"></a>

## Scheduling and pipelining

[14 projects in explorer](https://leng-mx.github.io/awesome-one-second/#route=Scheduling%20and%20pipelining)

| Project | Technique | Scope | Result |
|:---|:---|:---|---:|
| [TeleServe](fields/video.md#p-08979) | Bounded lookahead, separate denoising and cache updates, and scheduling at sampling boundaries prioritize new actions. | Step | 1.051 s |
| [Loxi-Edit](fields/video.md#p-12697) | Attention uses aligned driving frames and a short history. Four denoising steps run in two stages alongside dedicated codec work. | Step | 397 ms |
| [Spec-WAM](fields/robot.md#p-29141) | The model proposes future frames and actions in advance. Incoming observations trigger verification and recomputation only when needed. | Step | 146.68 ms |
| [PyRUA-Coder 1.0](fields/robot.md#p-17172) | Short programs replace verbose reasoning. A multi-token head trained on robot code proposes blocks for verification. | Step | 910 ms |
| [SpecRender](fields/planning.md#p-13933) | Speculative rendering prepares candidate poses and verifies ego and traffic state before reuse. Image processing runs on GPU. | Step | 138.91 ms |
| [Sophon-Realtime v2](fields/speech.md#p-12517) | Speech, turn detection and private reasoning run concurrently. The assistant limits its claims until it has a reliable answer. | First output | 1.22 s |
| [Spero-1](fields/speech.md#p-08475) | Causal synthesis sends two frames first and grows packet size as playback progresses. | First output | 318 ms |
| [GuardMem](fields/language.md#p-12439) | Token-level preemption lets foreground requests interrupt background maintenance. | First output | 637.1 ms |
| [RSInfer](fields/systems.md#p-05815) | Separating resident weights from execution logic allows dependency-aware rebuilding of only affected components. | Task | 1.53 s |
| [AgentENV](fields/systems.md#p-35218) | Layered filesystem and memory snapshots load on demand so startup avoids downloading the entire image. | Task | 590 ms |
| [B-LEgato](fields/networks.md#p-13668) | Synchronized stations announce neighboring channels. The receiver evaluates candidates early and changes channels at a slot boundary. | Task | 10 ms |
| [Yucca](fields/systems.md#p-14394) | A shared memory pool exposes pages to remote children on demand with copy-on-write semantics, reducing snapshot transfers. | Task | 40–90 ms |
| [Listen, Then Resynthesize](fields/speech.md#p-05293) | Recognize the enrolled speaker in short chunks and condition a streaming speech codec on that transcript and its features. | First output | 208 ms |
| [Afterfield](fields/space.md#p-afterfield) | Seed Gaussians from LiDAR keyframes and schedule training on the GPU between display updates. | First output | 170 ms |
