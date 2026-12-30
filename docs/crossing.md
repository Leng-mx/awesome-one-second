[一秒量级](../README.md)　/　对照表

# 哪些任务跨过了一秒？

这里把范围收窄到 **38 项**。每项有数字基线，原先超过一秒，现在至多一秒。只比较约定输入下的完整任务，单步决策、首次响应、局部阶段与均摊读数另见[全目录](../README.md#fields)。

点项目名查看计时条件和质量变化，点右栏查看原始证据。不同设备、缓存和测量条件仍会影响结果。

[在线筛选这组结果 ↗](https://leng-mx.github.io/awesome-one-second/#scope=任务&time=cross)

## 三维重建与空间理解

| 工作 | 等到的结果 | 之前 → 现在 | 条件 | 证据 |
|---|---|---:|---|---|
| [FlashSfM](fields/space.md#p-45186) | 从照片训练可渲染的 3D 场景 | 349 s → **950 ms** | RTX 4090，13 场景，热启动，Fastest 档 | [表 IV、§IV-A](https://arxiv.org/html/2612.45186v1#S4.T4) |
| [InstantGS](fields/space.md#p-29510) | 已知相机位姿后拟合完整高斯场景 | 820 s → **600 ms** | RTX 5090，Mip-NeRF 360 九场景均值，快速档 | [表 1、§4.1](https://arxiv.org/html/2612.29510v1#S4.T1) |
| [TokenBrush](fields/space.md#p-13194) | 给已用高斯表示的三维人物换风格 | 1793 s → **710 ms** | RTX 6000 Ada，单人单风格，输入已是体素对齐高斯 | [表 1、输入转换](https://arxiv.org/html/2612.13194v1#S4.T1) |
| [SampleSplat](fields/space.md#p-34595) | 用单张图片重建可以换视角的高斯场景 | 3.20308 s → **90.97 ms** | DL3DV，540 × 960 原分辨率，表中未单列推理硬件 | [表 5](https://arxiv.org/html/2612.34595v1#S4.T5) |
| [SDFer](fields/space.md#p-07916) | 单图直接恢复可查询的三维有符号距离场 | 3.42 s → **116 ms** | RTX PRO 6000 Blackwell，FP32，每物体 32768 次距离查询，时间中位数 | [§4.1 计时、表 1](https://arxiv.org/html/2612.07916v1#S4.SS1.p6.1) |
| [LiTE](fields/space.md#p-32394) | 从稀疏激光雷达观测补全三维场景 | 2.83 s → **970 ms** | 单张 H800，四步学生模型 | [附录 H、§3.2](https://arxiv.org/html/2612.32394v1#A8.p2.1) |

## 图像生成与编辑

| 工作 | 等到的结果 | 之前 → 现在 | 条件 | 证据 |
|---|---|---:|---|---|
| [FoldGI](fields/image.md#p-22691) | 将一张图片拟合成二维高斯集合 | 2.6 s → **220 ms** | RTX 4090，Kodak 24 张 768 × 512 图片，K = 8 | [表 2、§4.3](https://arxiv.org/html/2612.22691v1#S4.T2) |
| [RnV](fields/image.md#p-12476) | 把参考人像的妆容迁移到另一张照片 | 5.92 s → **630 ms** | A800 80 GB，512×512，单对输入，预热后 10 对均值 | [表 3、附表 B](https://arxiv.org/html/2612.12476v1#S4.T3) |
| [One-Step Inversion](fields/image.md#p-17929) | 把异风格前景融进指定背景 | 8.28 s → **980 ms** | RTX 3090，1024×1024，扩展跨域测试集单图均值 | [表 1、§4.1](https://arxiv.org/html/2612.17929v1#S3.T1) |
| [ML-2DGS](fields/image.md#p-05695) | 给新图像拟合五万个二维高斯 | 1.0014 s → **73.7 ms** | RTX 4090，Image-GS 全部 44 张 512×512 图，8 轮 | [表 III](https://arxiv.org/html/2612.05695v1#S5.T3) |

## 视频、动画与世界模型

| 工作 | 等到的结果 | 之前 → 现在 | 条件 | 证据 |
|---|---|---:|---|---|
| [AXEL](fields/video.md#p-41284) | 生成一段 81 帧的 448p 视频 | 2.01 s → **720 ms** | 单张 H800，Wan 2.1 1.3B，448 × 832，三步 | [表 1、§4.2](https://arxiv.org/html/2612.41284v1#S3.T1) |

## 视觉识别与视频理解

| 工作 | 等到的结果 | 之前 → 现在 | 条件 | 证据 |
|---|---|---:|---|---|
| [KU²OCR](fields/vision.md#p-39435) | 将一整页日本古籍草书转成可搜索文字 | 42.94706 s → **722.08 ms** | i5-11600K，NDL 测试集，五次测量平均，微调版 | [PDF 第 19 页表 8](https://arxiv.org/pdf/2612.39435v1#page=19) |
| [EfficientStream](fields/vision.md#p-17232) | 对正在播放的视频提问并读完回答 | 1.91 s → **850 ms** | AMD MI210，0.8B 版本，从收到问题到生成结束 | [表 2、摘要](https://arxiv.org/html/2612.17232v1#S3.T2) |
| [screen2tex](fields/vision.md#p-32425) | 把截取的印刷公式识别为 LaTeX | 4.311 s → **458 ms** | Threadripper PRO 7975WX 固定四核，240 道印刷题，学生模型测三次，p95 | [表 10](https://arxiv.org/html/2612.32425v1#S7.T10) |

## 人体与动作生成

| 工作 | 等到的结果 | 之前 → 现在 | 条件 | 证据 |
|---|---|---:|---|---|
| [RoomActor](fields/motion.md#p-08348) | 从室内 RGB-D 图和一句话生成人体动作 | 2.2 s → **120 ms** | RTX PRO 5000，HUMANISE 测试场景，每条动作 | [表 2、摘要](https://arxiv.org/html/2612.08348v1#S3.T2) |
| [PocketTAKE](fields/motion.md#p-20783) | 从已有条件生成五秒全身关节运动 | 1.333 s → **336.5 ms** | RTX 3060，固定权重，20 次热运行中位数，DDIM16 | [表 7、表 3](https://arxiv.org/html/2612.20783v1#S6.T7) |

## 规划、导航与自动驾驶

| 工作 | 等到的结果 | 之前 → 现在 | 条件 | 证据 |
|---|---|---:|---|---|
| [Frozen Eyes](fields/planning.md#p-06637) | 根据起点和目标图规划一次 Push-T 动作 | 131.8 s → **632 ms** | RTX A6000，FP32，CEM 300 候选 × 30 轮，预热后均值 | [表 9、表 2](https://arxiv.org/html/2612.06637v1#S7.T9) |
| [DexReach](fields/planning.md#p-17331) | 为机械臂规划伸入箱中抓球的预抓姿态与路径 | 14.55 s → **600 ms** | RTX 5090，UR10e 与 Shadow 手，Ball-in-Box 的 100 个查询，均值 | [表 VI、表 XX](https://arxiv.org/html/2612.17331v1#S6.T6) |
| [AMoMo](fields/planning.md#p-29449) | 由图像和指令预测接触点与三维操作轨迹 | 3.91 s → **352 ms** | 单张 RTX 4090，预热后单请求平均，不提供真实接触点，排除深度估计 | [表 1、§4.2](https://arxiv.org/html/2612.29449v1#S4.SS2.SSS0.Px3.p1.1) |
| [FLINT](fields/planning.md#p-00757) | 求解机械臂绕开球形障碍的动态轨迹 | 3.15 s → **41 ms** | Ryzen 9 5950X，Kinova Gen3，10 个场景，求解中位数 | [表 II、附录 D](https://arxiv.org/html/2612.00757v1#S7.T2) |

## 语音合成与交互

| 工作 | 等到的结果 | 之前 → 现在 | 条件 | 证据 |
|---|---|---:|---|---|
| [PACT-TTS](fields/speech.md#p-43749) | 生成完整的长篇英文朗读音频 | 6.83 s → **630 ms** | 单张 A100，LibriTTS 长段与 Gutenberg，两组中位时间的几何平均 | [表 1、附录 B](https://arxiv.org/html/2612.43749v1#S4.T1) |

## 语言模型与智能体

| 工作 | 等到的结果 | 之前 → 现在 | 条件 | 证据 |
|---|---|---:|---|---|
| [Unwrite](fields/language.md#p-04321) | 删除上下文中的一条记录，回答一个问题 | 1.42 s → **370 ms** | 单张 H200，Gated DeltaNet 1.3B，记录后有 16K token，贪心回答 12 个 token | [PDF 第 54 页表 28、图 6](https://arxiv.org/pdf/2612.04321v1#page=54) |

## 检索与问答

| 工作 | 等到的结果 | 之前 → 现在 | 条件 | 证据 |
|---|---|---:|---|---|
| [RelScan](fields/retrieval.md#p-22760) | 在已索引的房间里查询物体间的空间关系 | 8.8 s → **0.8 ms** | S3DIS 房间，查询已存关系，单房间关系表 1.98 MB | [图 10、§7.4](https://arxiv.org/html/2612.22760v1#S7.SS4.p1.1) |
| [SFR](fields/retrieval.md#p-02064) | 为一个多跳问题找齐所需的证据文档 | 2.7066 s → **41.9 ms** | 单张 L40S，批量 1，HotpotQA，从提问到候选集合 | [表 1、§4.1](https://arxiv.org/html/2612.02064v1#S4.T1) |

## 编译与开发工具

| 工作 | 等到的结果 | 之前 → 现在 | 条件 | 证据 |
|---|---|---:|---|---|
| [gpucc](fields/dev.md#p-gpucc) | 编译 SQLite 3.47 的 C 源码生成目标文件 | ≈ 3.8 s → **≈ 60 ms** | RTX 3090 常驻编译进程，对照 31 vCPU EPYC 7H12，约 29.4 万行 | [What It Compiles](https://github.com/kklemon/gpucc/blob/15c7fcf6ddff818b627531815f4acb3fce88c94c/README.md#L26-L37) |
| [Gouri](fields/dev.md#p-gouri) | 修改一行后增量重建 OpenPencil 桌面应用 | 3.32 s → **540 ms** | Apple M4 Pro，12 核，macOS，已移植 57 条命令 | [OpenPencil 增量构建](https://github.com/choism4/gouri/blob/5d91e970c6f0a42b2e5b0d236069a75df58c14a7/README.md#L57-L70) |

## 推理服务与计算系统

| 工作 | 等到的结果 | 之前 → 现在 | 条件 | 证据 |
|---|---|---:|---|---|
| [Moodist](fields/systems.md#p-45769) | 在两个机架间搬运并重排 671B 模型权重 | 16.08 s → **496 ms** | GB300 NVL72，训练端 32 卡到接收端 32 卡，BF16，1250 GiB，最慢进程中位数 | [表 3、§4.3](https://arxiv.org/html/2612.45769v1#S4.T3) |
| [AgentENV](fields/systems.md#p-35218) | 为编程智能体启动一个可执行沙箱 | 3.22 s → **590 ms** | DeepSWE 与 Terminal-Bench 轨迹回放，16 并发，中位数 | [§8.2](https://arxiv.org/html/2612.35218v1#S8.SS2.SSS0.Px4.p1.1) |
| [ICC-AIRMap-CA](fields/systems.md#p-02118) | 用 128 个测点校准整张无线电地图 | 1.1975 s → **56.6 ms** | 200×200 网格，含地图生成、适配和不确定性估计，硬件未列 | [表 II、表 III](https://arxiv.org/html/2612.02118v1#S5.T2) |

## 医学与计算成像

| 工作 | 等到的结果 | 之前 → 现在 | 条件 | 证据 |
|---|---|---:|---|---|
| [SegLite-CT](fields/imaging.md#p-32524) | 分割一次全身 CT 中的 117 个结构 | 13.5 s → **550 ms** | 单张 TITAN V 12 GB，89 例，3 mm 模型，每例端到端中位数 | [表 2、附录 E10](https://arxiv.org/html/2612.32524v1#S3.T2) |
| [GenGR](fields/imaging.md#p-22206) | 由稀疏心脏磁共振切片构建连续表示 | 17 s → **270 ms** | 100 名测试对象，每隔一张短轴切片作为输入，推理卡未单列 | [表 1](https://arxiv.org/html/2612.22206v1#S4.T1) |
| [DRF](fields/imaging.md#p-43352) | 把卫星全色和多光谱观测融合为高清多波段图像 | 25.49 s → **71 ms** | WV3，256 × 256，单 GPU，批量 1 | [附录效率表 1](https://arxiv.org/html/2612.43352v1#as1_A2.T1) |

## 科学模拟与时间序列

| 工作 | 等到的结果 | 之前 → 现在 | 条件 | 证据 |
|---|---|---:|---|---|
| [AmoRET](fields/science.md#p-06445) | 从热木星透射光谱反推大气参数分布 | ≈ 30 min → **50 ms** | 单张 V100，同硬件逐条分析，先期生成样本和训练共 45 分钟 | [§3.3.3、§4.1](https://arxiv.org/html/2612.06445v1#S3.SS3.SSS3.p3.1) |
| [NG-RC](fields/science.md#p-07658) | 每天重训次日电价预测器 | 86.33 s → **720 ms** | 单节点通用 CPU，德卢电力市场小时数据，10 次独立创建与训练均值 | [表 2、训练耗时段](https://arxiv.org/html/2612.07658v1#Sx2.T2) |
| [DABS](fields/science.md#p-22657) | 推演法国经济模型中企业、家庭和银行的 88 个季度 | 39.84 s → **228 ms** | 38219 个智能体，同一服务器，H200 对 Xeon Platinum 8558 单核 | [表 4、§5.1](https://arxiv.org/html/2612.22657v1#S5.T4) |
| [Fit2Mix](fields/science.md#p-04974) | 对一条新时间序列做零样本预测 | 2.2336 s → **66.8 ms** | CPU 单线程，单序列请求，含即时拟合与三个起点的回测 | [§6.3、附录表 9](https://arxiv.org/html/2612.04974v1#S6.SS3.p1.1) |

## 数值优化与组合搜索

| 工作 | 等到的结果 | 之前 → 现在 | 条件 | 证据 |
|---|---|---:|---|---|
| [deblais](fields/compute.md#p-10976) | 求两组十万点之间的精确最优传输 | 770 s → **662 ms** | EPYC 9655，16 线程，两组独立二维随机点，三实例中位数 | [表 3、§12](https://arxiv.org/html/2612.10976v1#S12.T3) |
| [FrugalCube](fields/compute.md#p-07292) | 为打乱的三阶魔方搜索尽可能短的解 | 15.9 s → **890 ms** | RTX A6000，DeepCubeA 一千题，带残局表，平均用时 | [表 10、表 1、§4.2](https://arxiv.org/html/2612.07292v1#A3.T10) |

[计时说明](method.md#clock)　·　[按做法查找](methods.md)　·　[所有领域](../README.md#fields)
