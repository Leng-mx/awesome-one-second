[Awesome One Second](../../README.md) / [All categories](../../README.md#fields) / Planning & Navigation

<a id="overview"></a>

# Planning & Navigation

Motion planning, navigation and driving simulation.

**14 projects** · [Filter in explorer](https://leng-mx.github.io/awesome-one-second/#field=planning) · [Timing definitions](../method.md#clock)

[ST-Planner](#p-48026) · [Frozen Eyes](#p-06637) · [R-HDLO](#p-11634) · [DexReach](#p-17331) · [RAPID](#p-12293) · [TRACE-J](#p-08977) · [AMoMo](#p-29449) · [Vec-DESPOT](#p-19910) · [FLINT](#p-00757) · [Fast-CogNav](#p-38771) · [GemNav On-Board](#p-12066) · [SpecRender](#p-13933) · [RT-Glance](#p-35707) · [LeShell](#p-27309)

<a id="p-48026"></a>

## ST-Planner

[ST-Planner: A Reliable and Efficient Spatiotemporal Local Planner for Unmanned Ground Vehicles in Dynamic Environments](https://arxiv.org/abs/2612.48026v1) · 2026-12-30

| Metric | Benchmark |
|:---|:---|
| One step | Replan a ground vehicle’s path among moving obstacles |
| Time | 15.74 ms → [**6.78 ms**](https://arxiv.org/html/2612.48026v1#S5.T2) |
| Baseline | Dftpav∗ |
| Setup | Mean planning time in the hard unstructured mixed-motion simulation on an Intel Core i7-12700. The vehicle replans at 20 Hz. |
| Method | Look up space-time distances to obstacles and adapt the search step to the available clearance. |
| Trade-offs | The distance field updates asynchronously. Planning time at the 95th percentile is 21.43 ms. The planner succeeds in 75% of these trials. |

[Paper](https://arxiv.org/abs/2612.48026v1) · [Table II, unstructured mixed motion, hard](https://arxiv.org/html/2612.48026v1#S5.T2) · [Trajectory and motion planning](../topics.md#t-traj) · [↑ Index](#overview)

<a id="p-06637"></a>

## Frozen Eyes

[Efficient Latent Planning with Pretrained Encoders](https://arxiv.org/abs/2612.06637v1) · 2026-12-03

| Metric | Benchmark |
|:---|:---|
| Full task | Plan a Push-T move between two images |
| Time | 131.8 s → [**632 ms**](https://arxiv.org/html/2612.06637v1#S7.T9) |
| Baseline | DINO-WM |
| Setup | RTX A6000, FP32, CEM with 300 candidates × 30 rounds, warm mean |
| Method | Frozen DINOv2 features pool to a 2 × 2 grid. The world model rolls out plans on this compact state. |
| Trade-offs | The time includes encoding two frames. ViT-S with grid features achieved 90.0% success versus 83.6% with CLS features. LeWM took 599 ms. |

[Paper](https://arxiv.org/abs/2612.06637v1) · [Tables 9 and 2](https://arxiv.org/html/2612.06637v1#S7.T9) · [World models](../topics.md#t-world) · [↑ Index](#overview)

<a id="p-11634"></a>

## R-HDLO

[R-HDLO: Routing Hoses and Tubing Using Learned Predictive Dynamics for Hollow Deformable Linear Objects](https://arxiv.org/abs/2612.11634v1) · 2026-12-07

| Metric | Benchmark |
|:---|:---|
| One step | Replan a flexible hose route |
| Time | 302.6 s → [**≈ 1.07 s**](https://arxiv.org/html/2612.11634v1#S5.SS3.p3.1) |
| Baseline | Direct AVBD physics rollouts |
| Setup | MPPI controller, per replan, two physical routing targets |
| Method | Adapting simulation priors to a specific hose lets learned dynamics evaluate candidate actions in batches. |
| Trade-offs | Mean physical success of 62.5% hides a split of 25% and 100% across the two targets. |

[Paper](https://arxiv.org/abs/2612.11634v1) · [Project](https://routing-hose.github.io/) · [§5.3](https://arxiv.org/html/2612.11634v1#S5.SS3.p3.1) · [Trajectory and motion planning](../topics.md#t-traj) · [↑ Index](#overview)

<a id="p-17331"></a>

## DexReach

[DexReach: GPU-Accelerated, Task-Driven Whole-Body Grasp and Contact-Aware Motion Generation with Online Safety Filtering](https://arxiv.org/abs/2612.17331v1) · 2026-12-10

| Metric | Benchmark |
|:---|:---|
| Full task | Plan a collision-free reach into a box |
| Time | 14.55 s → [**600 ms**](https://arxiv.org/html/2612.17331v1#S6.T6) |
| Baseline | CAMP |
| Setup | RTX 5090, UR10e and Shadow Hand, mean over 100 Ball-in-Box queries |
| Method | Parallel checks combine finger contact, arm inverse kinematics and collision avoidance to find feasible pre-grasp trajectories. |
| Trade-offs | Success rose from 98 to 100 out of 100. Only three of six tasks averaged under a second. Multiple-ball obstacle avoidance took 22.31 s. |

[Paper](https://arxiv.org/abs/2612.17331v1) · [Tables VI and XX](https://arxiv.org/html/2612.17331v1#S6.T6) · [Robotic grasping](../topics.md#t-grasp) · [↑ Index](#overview)

<a id="p-12293"></a>

## RAPID

[RAPID: Route-Conditioned Diffusion for Controllable Motion Generation](https://arxiv.org/abs/2612.12293v1) · 2026-12-08

| Metric | Benchmark |
|:---|:---|
| Full task | Generate a traffic scene for a specified route |
| Time | 32.007 s → [**1.407 s**](https://arxiv.org/html/2612.12293v1#Sx5.T2) |
| Baseline | VBD route control |
| Setup | Argoverse 2 validation set, generation conditioned on a route |
| Method | Conditioning diffusion on the target route accounts for road structure and motion constraints during sampling. |
| Trade-offs | Control success rose from 0.891 to 0.998 and off-road rate fell from 6.641% to 0.523%. OptTrajDiff took 2.582 s. |

[Paper](https://arxiv.org/abs/2612.12293v1) · [Repo](https://github.com/Joe12138/RAPID-Codebase) · [Table 2](https://arxiv.org/html/2612.12293v1#Sx5.T2) · [Autonomous driving and simulation](../topics.md#t-drive) · [↑ Index](#overview)

<a id="p-08977"></a>

## TRACE-J

[TRACE-J: Task-State Revision with Action-Conditioned Experience for Vision-and-Language Navigation](https://arxiv.org/abs/2612.08977v1) · 2026-12-05

| Metric | Benchmark |
|:---|:---|
| One step | Choose a waypoint from a navigation instruction |
| Time | 14.002 s → [**433 ms**](https://arxiv.org/html/2612.08977v1#S3.T1) |
| Baseline | O2C-Nav |
| Setup | A100, R2R-CE, mean per waypoint decision |
| Method | After correcting candidate order, the model reads the first-token distribution directly and revisits uncertain history only. |
| Trade-offs | Zero-shot navigation success rose from 49.3% to 54.2%. Models and services differ. The timing covers one decision within a route. |

[Paper](https://arxiv.org/abs/2612.08977v1) · [Table 1, Appendix A](https://arxiv.org/html/2612.08977v1#S3.T1) · [Visual navigation](../topics.md#t-nav) · [↑ Index](#overview)

<a id="p-29449"></a>

## AMoMo

[AMoMo: The Future as a Query for World Motion Models](https://arxiv.org/abs/2612.29449v1) · 2026-12-17

| Metric | Benchmark |
|:---|:---|
| Full task | Predict a contact point and a 3D manipulation path |
| Time | 3.91 s → [**352 ms**](https://arxiv.org/html/2612.29449v1#S4.SS2.SSS0.Px3.p1.1) |
| Baseline | 3D-HAMSTER |
| Setup | One RTX 4090, warm single-request mean, no ground-truth contact |
| Method | A video model treats first contact as the first waypoint and predicts motion in one pass without generating and tracking future frames. |
| Trade-offs | Dream2Flow took 661 s in the same table. Supplying the correct contact pixel changes the input and reduces AMoMo to 338 ms. |
| Comparison | Excludes depth estimation. |

[Paper](https://arxiv.org/abs/2612.29449v1) · [Project](https://yubel426.github.io/AMoMo) · [Table 1, §4.2](https://arxiv.org/html/2612.29449v1#S4.SS2.SSS0.Px3.p1.1) · [Trajectory and motion planning](../topics.md#t-traj) · [↑ Index](#overview)

<a id="p-19910"></a>

## Vec-DESPOT

[Vec-DESPOT: Vectorized Belief-Tree Search on CPUs for Online POMDP Planning](https://arxiv.org/abs/2612.19910v1) · 2026-12-12

| Metric | Benchmark |
|:---|:---|
| One step | Plan an action with partial observations |
| Time | budget 10 s → [**budget 100 ms**](https://arxiv.org/html/2612.19910v1#S4.SS2.SSS0.Px3.p1.1) |
| Baseline | Sequential DESPOT decision budget |
| Setup | Xeon CPU Max 9462, 30 tasks, 500 scenarios, fixed search budgets |
| Method | Storing the same fields of possible worlds contiguously lets CPU vector instructions evaluate multiple futures at once. |
| Trade-offs | The 100 ms budget produced higher discounted return than sequential DESPOT at 10 s. The experiment compares solution quality under fixed budgets. |
| Comparison | No measured time to an identical solution. |

[Paper](https://arxiv.org/abs/2612.19910v1) · [Figure 2, §4.2](https://arxiv.org/html/2612.19910v1#S4.SS2.SSS0.Px3.p1.1) · [Search and planning](../topics.md#t-search) · [↑ Index](#overview)

<a id="p-00757"></a>

## FLINT

[FLINT: Finite-Time Heat-Flow Integration for Nonconvex Trajectory Optimization](https://arxiv.org/abs/2612.00757v1) · 2026-12-01

| Metric | Benchmark |
|:---|:---|
| Full task | Solve arm trajectories around spherical obstacles |
| Time | 3.15 s → [**41 ms**](https://arxiv.org/html/2612.00757v1#S7.T2) |
| Baseline | acados |
| Setup | Ryzen 9 5950X, Kinova Gen3, median solve time over ten scenes |
| Method | Heat flow improves the full path while accounting for endpoints, collision and torque constraints. |
| Trade-offs | K2 and the baseline both solved 10/10 cases. Mean control cost increased from 382 to 630. |

[Paper](https://arxiv.org/abs/2612.00757v1) · [Project](https://roahmlab.github.io/FLINT/) · [Table II, Appendix D](https://arxiv.org/html/2612.00757v1#S7.T2) · [Trajectory and motion planning](../topics.md#t-traj) · [↑ Index](#overview)

<a id="p-38771"></a>

## Fast-CogNav

[Fast-CogNav: Efficient Cognitive Process Modeling for Object Goal Navigation with LLMs](https://arxiv.org/abs/2612.38771v1) · 2026-12-23

| Metric | Benchmark |
|:---|:---|
| One step | Select a navigation action in an unfamiliar room |
| Time | 3.03 s → [**810 ms**](https://arxiv.org/html/2612.38771v1#S4.T5) |
| Baseline | CogNav |
| Setup | RTX 4090 D, HM3D, 640 × 480 RGB-D, mean per step |
| Method | 3D boxes merge observations. Confidence gates further reasoning, and the scene graph updates every other step. |
| Trade-offs | Object navigation success rose from 72.5% to 77.3%. Updating every ten steps cut time to 410 ms while success dropped to 43.3%. |

[Paper](https://arxiv.org/abs/2612.38771v1) · [Table V, §4.5](https://arxiv.org/html/2612.38771v1#S4.T5) · [Visual navigation](../topics.md#t-nav) · [↑ Index](#overview)

<a id="p-12066"></a>

## GemNav On-Board

[Fully On-Board: Real-Time Multimodal VLA Navigation on Embedded Hardware](https://arxiv.org/abs/2612.12066v1) · 2026-12-07

| Metric | Benchmark |
|:---|:---|
| One step | Run a visual navigation decision on board |
| Time | 1.499 s → [**398 ms**](https://arxiv.org/html/2612.12066v1#S8.p1.1) |
| Baseline | Same policy with autoregressive TensorRT |
| Setup | Jetson Orin, deployed Gemma-4 navigation policy |
| Method | A one-pass discrete trajectory readout replaces token-by-token generation. Precision varies by module. |
| Trade-offs | Trajectory error was on the order of centimeters against PyTorch. Autoregressive torch.compile took 1,373 ms on Orin. The new method on Thor took 261 ms. |

[Paper](https://arxiv.org/abs/2612.12066v1) · [§VIII, Figure 9, §VI-F](https://arxiv.org/html/2612.12066v1#S8.p1.1) · [Visual navigation](../topics.md#t-nav) · [↑ Index](#overview)

<a id="p-13933"></a>

## SpecRender

[Scalable Rollout Generation for Generative Driving Simulators](https://arxiv.org/abs/2612.13933v1) · 2026-12-08

| Metric | Benchmark |
|:---|:---|
| One step | Render a camera observation in a driving simulator |
| Time | 364.48 ms → [**138.91 ms**](https://arxiv.org/html/2612.13933v1#A1.SS3.SSS0.Px7.p1.1) |
| Baseline | Original SimEngine path |
| Setup | World Engine, median GPU worker time including rendering and frame output |
| Method | Speculative rendering prepares candidate poses and verifies ego and traffic state before reuse. Image processing runs on GPU. |
| Trade-offs | All speculative frames passed verification in this measurement. Overall sampling cost fell from 840 to 488 H100 GPU-hours and PDMS moved from 72.13 to 71.33. |

[Paper](https://arxiv.org/abs/2612.13933v1) · [Project](https://qualcomm-ai-research.github.io/speculative-rendering) · [Appendix A.3, Table 1](https://arxiv.org/html/2612.13933v1#A1.SS3.SSS0.Px7.p1.1) · [Autonomous driving and simulation](../topics.md#t-drive) · [↑ Index](#overview)

<a id="p-35707"></a>

## RT-Glance

[RT-Glance: Context-Aware Adaptive Reasoning for Driving VLAs](https://arxiv.org/abs/2612.35707v1) · 2026-12-21

| Metric | Benchmark |
|:---|:---|
| One step | Predict a driving trajectory for one camera window |
| Time | 830 ms → [**81 ms**](https://arxiv.org/html/2612.35707v1#S6.SS2.p1.1) |
| Baseline | Unmodified Alpamayo-R1-10B |
| Setup | One H100 NVL 96 GB, first 100 PhysicalAI-AV evaluation clips. CUDA timings exclude windows that compile a new graph. |
| Method | Use the previous driving plan to select views, refresh tokens and decide when to run reasoning. |
| Trade-offs | 99% of windows met 100 ms. Average displacement error rose from 1.73 m to 1.80 m on Alpamayo-R1. |

[Paper](https://arxiv.org/abs/2612.35707v1) · [§6.2, Figures 10 and 11](https://arxiv.org/html/2612.35707v1#S6.SS2.p1.1) · [Autonomous driving and simulation](../topics.md#t-drive) · [↑ Index](#overview)

<a id="p-27309"></a>

## LeShell

[LeShell: Planning on the Gaussian Shell of LeWorldModel](https://arxiv.org/abs/2612.27309v1) · 2026-12-16

| Metric | Benchmark |
|:---|:---|
| One step | Plan the next 25 actions with a frozen world model |
| Time | 343.7 ms → [**7 ms**](https://arxiv.org/html/2612.27309v1#S3.T1) |
| Baseline | LeWM with cross-entropy planning |
| Setup | One RTX 4090. Mean decision time at the 25-step offset across TwoRoom, Push-T, Reacher and OGBench-Cube. |
| Method | Learn progress from frozen state embeddings and use it to rank a small beam of action proposals. |
| Trade-offs | Average success rose from 83.8% to 98.4% at this offset. The timing covers one planning window within a longer rollout. |

[Paper](https://arxiv.org/abs/2612.27309v1) · [Repo](https://github.com/JohnnyBoy1013/LeShell) · [Table 1 and Appendix C](https://arxiv.org/html/2612.27309v1#S3.T1) · [World models](../topics.md#t-world) · [↑ Index](#overview)
