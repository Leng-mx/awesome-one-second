![One Second · A field guide to near-instant computing](assets/cover.svg)

# 一秒量级

**[在线检索 ↗](https://leng-mx.github.io/awesome-one-second/)**　·　[按领域浏览](#fields)　·　[按方法查找](docs/methods.md)　·　[复现实验](docs/lab.md)　·　[八个选题](docs/ideas.md)　·　[数据表](data/projects.csv)

拍完一圈照片，来得及在离开现场前发现漏拍吗？换一支粗一点的笔，灵巧手要从头学会转笔吗？

**这里的「一秒」是一个量级。** 0.6 秒训练出一个高斯场景，1.3 秒改写机械手的握法，2.9 秒模拟一次抓取。我们关心的是，原先需要等的结果，现在能不能边做边看？

**2026.12.01 — 12.30**　·　128 项独立工作　·　15 个领域　·　115 项有数字基线　·　[选题与计时标准](docs/method.md)

只想看跨过一秒的完整任务？[这 38 项](docs/crossing.md)给出了从超过 1 秒降至 1 秒以内的对照数字。预处理和硬件差异见各条说明。

## 从三条线索开始

1. [**InstantGS 与 FlashSfM**](docs/origins.md#photo)　已知相机位姿时，训练只需 0.60 秒。从照片文件开始，FlashSfM 在热启动时用 0.95 秒完成相机位姿求解与训练。
2. [**SpanSfM**](docs/origins.md#registration)　我们重算了 55 个场景。14 个能在一秒内跑完，其中 8 个注册了全部照片。把预算放到三秒，这两个数变为 50 和 32。
3. [**翁家翌的 365 字节程序**](docs/origins.md#pen)　追加 1024 组仿真落笔后，新握法让 71 次失败变成成功，也让 39 次成功变成失败。净增 32 次。

## 先读这八项

| 工作 | 等到的结果 | 之前 → 现在 | 容易忽略的条件 |
|---|---|---:|---|
| [FlashSfM](docs/fields/space.md#p-45186) | 照片变成可渲染场景 | 349 s → **950 ms** | RTX 4090，热启动，13 个场景 |
| [PACT-TTS](docs/fields/speech.md#p-43749) | 整段长篇英文朗读 | 6.83 s → **630 ms** | A100，两组中位数的几何平均 |
| [Moodist](docs/fields/systems.md#p-45769) | 跨机架同步 671B 权重 | 16.08 s → **496 ms** | 64 张卡，首次编译另需 74.2 s |
| [SegLite-CT](docs/fields/imaging.md#p-32524) | 全身 CT 分出 117 个结构 | 13.5 s → **550 ms** | 89 例中位数，边界精度下降 |
| [gpucc](docs/fields/dev.md#p-gpucc) | 编译 SQLite 目标文件 | ≈ 3.8 s → **≈ 60 ms** | GPU 编译进程常驻，对照为 CPU |
| [AmoRET](docs/fields/science.md#p-06445) | 从光谱推断行星大气参数 | ≈ 30 min → **50 ms** | V100，预先花约 45 分钟训练 |
| [TeleServe](docs/fields/video.md#p-08979) | 画面响应操作 | 5.74 s → **1.051 s** | 24 会话，计到播放时刻的 p50 |
| [Physics Dogma](docs/fields/science.md#p-23728) | 模拟 4.96 秒抓取与掉落 | 190.82 s → **2.915 s** | 碰撞样本学到的形变基对挤压偏硬 |

原始数字来自作者。每个链接都能查看输入、基线、设备、质量代价和原文位置。不同实验的倍数不宜直接横比。

<a id="fields"></a>

## 领域目录

| # | 领域 | 项数 | 从这里读起 |
|---:|---|---:|---|
| 01 | [**三维重建与空间理解**](docs/fields/space.md) | 18 | [FlashSfM](docs/fields/space.md#p-45186) · [InstantGS](docs/fields/space.md#p-29510) |
| 02 | [**图像生成与编辑**](docs/fields/image.md) | 8 | [FoldGI](docs/fields/image.md#p-22691) · [DreamLite2](docs/fields/image.md#p-12225) |
| 03 | [**视频、动画与世界模型**](docs/fields/video.md) | 9 | [AXEL](docs/fields/video.md#p-41284) · [TeleServe](docs/fields/video.md#p-08979) |
| 04 | [**视觉识别与视频理解**](docs/fields/vision.md) | 8 | [KU²OCR](docs/fields/vision.md#p-39435) · [FasterOmni](docs/fields/vision.md#p-46762) |
| 05 | [**人体与动作生成**](docs/fields/motion.md) | 3 | [RoomActor](docs/fields/motion.md#p-08348) · [PocketTAKE](docs/fields/motion.md#p-20783) |
| 06 | [**机器人操作与具身智能**](docs/fields/robot.md) | 18 | [翁家翌 · Heuristic Learning](docs/fields/robot.md#p-weng) · [Lento 1.0](docs/fields/robot.md#p-18627) |
| 07 | [**规划、导航与自动驾驶**](docs/fields/planning.md) | 11 | [Frozen Eyes](docs/fields/planning.md#p-06637) · [R-HDLO](docs/fields/planning.md#p-11634) |
| 08 | [**语音合成与交互**](docs/fields/speech.md) | 7 | [PACT-TTS](docs/fields/speech.md#p-43749) · [Sophon-Realtime v2](docs/fields/speech.md#p-12517) |
| 09 | [**语言模型与智能体**](docs/fields/language.md) | 7 | [Unwrite](docs/fields/language.md#p-04321) · [IntentSum](docs/fields/language.md#p-13160) |
| 10 | [**检索与问答**](docs/fields/retrieval.md) | 6 | [RelScan](docs/fields/retrieval.md#p-22760) · [SFR](docs/fields/retrieval.md#p-02064) |
| 11 | [**编译与开发工具**](docs/fields/dev.md) | 6 | [gpucc](docs/fields/dev.md#p-gpucc) · [Gouri](docs/fields/dev.md#p-gouri) |
| 12 | [**推理服务与计算系统**](docs/fields/systems.md) | 8 | [Moodist](docs/fields/systems.md#p-45769) · [RSInfer](docs/fields/systems.md#p-05815) |
| 13 | [**医学与计算成像**](docs/fields/imaging.md) | 7 | [SegLite-CT](docs/fields/imaging.md#p-32524) · [GenGR](docs/fields/imaging.md#p-22206) |
| 14 | [**科学模拟与时间序列**](docs/fields/science.md) | 9 | [AmoRET](docs/fields/science.md#p-06445) · [Physics Dogma](docs/fields/science.md#p-23728) |
| 15 | [**数值优化与组合搜索**](docs/fields/compute.md) | 3 | [deblais](docs/fields/compute.md#p-10976) · [FrugalCube](docs/fields/compute.md#p-07292) |

## 读秒之前

- **看终点。** 「任务」给出约定输入下的完整结果。「单步」只计一次决策或更新。「首响」表示开始输出。「阶段」只覆盖部分流程。「摊销」是批内平均成本。
- **找代价。** 预热、缓存、传感器、计算设备和质量都会改变结论。比如[让助手早开口](docs/fields/speech.md#p-12517)，也可能让用户更晚听到答案。
- **查热度。** [这 59 个任务方向](docs/topics.md)附当月论文命中数、匹配规则与编号。这里衡量研究活跃度，不能替代产品用户量。

## 拿去使用

[其中 75 项](https://leng-mx.github.io/awesome-one-second/#resource=1)可以直接打开代码库、权重或官方项目页。其余条目也都有计时出处。检索页支持组合筛选，点 **↓ CSV** 可以导出当前全部结果，包括尚未展开的项目。收藏仅保存在当前浏览器。

需要离线用？在[网页底部](https://leng-mx.github.io/awesome-one-second/)选择「下载离线版」，或从[仓库](https://github.com/Leng-mx/awesome-one-second/blob/main/index.html)下载 `index.html`。浏览器打开即可，检索与导出均可离线使用。

[项目 JSON](data/projects.json)　·　[CSV](data/projects.csv)　·　[字段说明](data/README.md)　·　[复算数据](data/lab)　·　[选题提示词](docs/brief.md)　·　[参与整理](CONTRIBUTING.md)

用 Python 3.10+ 在本地核对目录和实验，标准库即可。

~~~sh
python3 tools/build.py --check
python3 tools/lab.py
~~~

原项目、论文与博客归各自作者所有。欢迎附上更公平的基线、更准确的读数和可复现的失败样本。
