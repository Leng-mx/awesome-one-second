[一秒量级](../../README.md)　/　领域 04　/　Perception

<a id="overview"></a>

# 视觉识别与视频理解

理解一页古籍、一张图片或一段视频。看看哪些计算能从第一次提问留到下一次。

**8 项**　·　[计时口径](../method.md#clock)　·　[按加速方法选读](../methods.md)　·　[在线筛选本领域 ↗](https://leng-mx.github.io/awesome-one-second/#field=vision)

| 工作 | 交付结果 | 口径 | 之前 → 现在 |
|---|---|---|---:|
| [KU²OCR](#p-39435) | 将一整页日本古籍草书转成可搜索文字 | 任务 | 42.94706 s → **722.08 ms** |
| [FasterOmni](#p-46762) | 对刚看过的视频再问一个问题 | 任务 | 5.72 s → **1.01 s** |
| [EfficientStream](#p-17232) | 对正在播放的视频提问并读完回答 | 任务 | 1.91 s → **850 ms** |
| [screen2tex](#p-32425) | 把截取的印刷公式识别为 LaTeX | 任务 | 4.311 s → **458 ms** |
| [GenesisPi](#p-05871) | 生成空间定位坐标与回答 | 阶段 | 320 ms → **110 ms** |
| [Crescent Moon](#p-09967) | 单张照片里同时检出 80 类物体 | 任务 | 204 ms → **90 ms** |
| [Crop-window Assigner](#p-06804) | 训练 YOLO 实例分割时批量分配掩码标签 | 阶段 | 88.7 ms → **7 ms** |
| [FALD-Stereo](#p-10300) | 从一对双目图像求视差图 | 任务 | 22 ms → **19 ms** |

只有一个读数时，来源未列可并排的旧耗时。比较前请先核对输入与计时范围。

---

<a id="p-39435"></a>

### 01　KU²OCR

**将一整页日本古籍草书转成可搜索文字**　·　42.94706 s → **722.08 ms**　·　整项任务

**对照**　Honkoku-OCR。

**条件**　i5-11600K，NDL 测试集，五次测量平均，微调版。

**做法**　用行标注和字符标注联合训练识别器，再按文字块的几何排列推断古籍阅读顺序。

**边界**　字符错误率 52.37% → 46.69%，仍然很高。轻量 NDLkotenOCR 也只需 971.52 ms，且 LCS-F1 更高。

[预印本 · 2026-12-22](https://arxiv.org/abs/2612.39435v1)　·　[PDF 第 19 页表 8](https://arxiv.org/pdf/2612.39435v1#page=19)　·　[项目入口](https://ruiyangju.github.io/KU2OCR)　·　[文字与公式识别 · 91 篇](../topics.md#t-ocr)　·　[回到目录](#overview)

---

<a id="p-46762"></a>

### 02　FasterOmni

**对刚看过的视频再问一个问题**　·　5.72 s → **1.01 s**　·　整项任务

**对照**　Qwen2.5-Omni-7B 32 帧。

**条件**　556 个各有两个问题的视频，RTX 5090，后续轮平均延迟。

**做法**　优先读取关键帧，提前准备输入，并在多轮间缓存编码器输出，避免重复解码整段视频。

**边界**　首次提问没有同等缓存收益。关闭复用、预取和缓存后，完整测试中的加速只剩 1.52 倍。

[预印本 · 2026-12-29](https://arxiv.org/abs/2612.46762v1)　·　[图 6](https://arxiv.org/html/2612.46762v1#S5.F6)　·　[项目入口](https://github.com/holEeast979/FasterOmni)　·　[视频理解与问答 · 166 篇](../topics.md#t-videoqa)　·　[回到目录](#overview)

---

<a id="p-17232"></a>

### 03　EfficientStream

**对正在播放的视频提问并读完回答**　·　1.91 s → **850 ms**　·　整项任务

**对照**　Qwen3.5-0.8B。

**条件**　AMD MI210，0.8B 版本，从收到问题到生成结束。

**做法**　分块写入视觉记忆，复用上下文，按需找回被逐出的键值，避免重建整段视频。

**边界**　感知与记忆组均分 53.8 → 61.1。4B 版本需 1.64 s。手机上的 120 ms 是首 token，计时终点不同。

[预印本 · 2026-12-10](https://arxiv.org/abs/2612.17232v1)　·　[表 2、摘要](https://arxiv.org/html/2612.17232v1#S3.T2)　·　[视频理解与问答 · 166 篇](../topics.md#t-videoqa)　·　[回到目录](#overview)

---

<a id="p-32425"></a>

### 04　screen2tex

**把截取的印刷公式识别为 LaTeX**　·　4.311 s → **458 ms**　·　整项任务

**对照**　TexTeller 3.0 ONNX，p95。

**条件**　Threadripper PRO 7975WX 固定四核，240 道印刷题，学生模型测三次，p95。

**做法**　紧裁前景，蒸馏出可在 CPU 运行的 INT8 模型，困难样本才考虑转给大模型。

**边界**　学生端计入 KaTeX 检查，基线未计。超过 150 token 的公式 p99 达 2.766 s，升级到教师模型另算。

**比较时注意**　验证流程和重复次数不同。

[预印本 · 2026-12-14](https://arxiv.org/abs/2612.32425v1)　·　[表 10](https://arxiv.org/html/2612.32425v1#S7.T10)　·　[项目入口](https://huggingface.co/wei2hu0/screen2tex-student-104m)　·　[文字与公式识别 · 91 篇](../topics.md#t-ocr)　·　[回到目录](#overview)

---

<a id="p-05871"></a>

### 05　GenesisPi

**生成空间定位坐标与回答**　·　320 ms → **110 ms**　·　局部阶段

**对照**　自回归坐标解码。

**条件**　L20X，4B 模型，BF16，单样本，从首个 token 到回答结束。

**做法**　让同一几何元素的坐标彼此可见，一批预测全部分量，省去串行生成。

**边界**　ScanRefer 在 IoU 0.25 下的准确率 38.4 → 42.8。未计视觉编码和前缀预填充。

[预印本 · 2026-12-03](https://arxiv.org/abs/2612.05871v1)　·　[表 4a、附录 E.2](https://arxiv.org/html/2612.05871v1#S4.T4)　·　[视觉与空间定位 · 116 篇](../topics.md#t-ground)　·　[回到目录](#overview)

---

<a id="p-09967"></a>

### 06　Crescent Moon

**单张照片里同时检出 80 类物体**　·　204 ms → **90 ms**　·　整项任务

**对照**　Moondream 3.1。

**条件**　单张 L40S，COCO，非切片模式。

**做法**　在冻结的视觉 token 后追加 48 组空槽，一次前向同时填入各目标的框和类别。

**边界**　IoU 0.5 下 F1 从 0.684 升至 0.696。对照拿到了真值类别提示，专用 YOLO11x 仍只需 18 ms。

[预印本 · 2026-12-06](https://arxiv.org/abs/2612.09967v1)　·　[表 1、图 2](https://arxiv.org/html/2612.09967v1#S2.T1)　·　[项目入口](https://github.com/koogle/crescent-moon)　·　[目标检测 · 160 篇](../topics.md#t-det)　·　[回到目录](#overview)

---

<a id="p-06804"></a>

### 07　Crop-window Assigner

**训练 YOLO 实例分割时批量分配掩码标签**　·　88.7 ms → **7 ms**　·　局部阶段

**对照**　原始掩码分配器。

**条件**　RTX 5080，640 px，批量 8，AMP，合成 tiny 负载。

**做法**　把候选掩码的计算限制在裁剪窗口，避免反复处理整张图。

**边界**　计时前逐位校验结果，峰值增量 2437 → 521 MiB。大目标负载收益小，未计完整训练步。

[预印本 · 2026-12-04](https://arxiv.org/abs/2612.06804v1)　·　[表 4](https://arxiv.org/html/2612.06804v1#S4.T4)　·　[项目入口](https://github.com/darkstar1227/bit-exact-mask-assigner)　·　[图像分割 · 197 篇](../topics.md#t-seg)　·　[回到目录](#overview)

---

<a id="p-10300"></a>

### 08　FALD-Stereo

**从一对双目图像求视差图**　·　22 ms → **19 ms**　·　整项任务

**对照**　BANet-2D。

**条件**　RTX 3090，KITTI 分辨率，单对推理。

**做法**　高通掩码把细节和上下文分开处理，蒸馏时只在教师达成一致处传递监督。

**边界**　KITTI 2015 D1-all 错误率 1.83% → 1.72%。加强版为 1.64%，耗时增至 23 ms。

[预印本 · 2026-12-07](https://arxiv.org/abs/2612.10300v1)　·　[表 1、补表 S1](https://arxiv.org/html/2612.10300v1#Sx3.T1)　·　[深度与立体匹配 · 70 篇](../topics.md#t-depth)　·　[回到目录](#overview)

---

[全部领域](../../README.md#fields)　·　下一篇　[人体与动作生成 →](motion.md)
