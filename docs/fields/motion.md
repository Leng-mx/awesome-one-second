[一秒量级](../../README.md)　/　领域 05　/　Human Motion

<a id="overview"></a>

# 人体与动作生成

恢复单帧姿态和生成一段连贯动作有不同的输入要求，尤其要看前置条件来自哪里。

**3 项**　·　[计时口径](../method.md#clock)　·　[按加速方法选读](../methods.md)　·　[在线筛选本领域 ↗](https://leng-mx.github.io/awesome-one-second/#field=motion)

| 工作 | 交付结果 | 口径 | 之前 → 现在 |
|---|---|---|---:|
| [RoomActor](#p-08348) | 从室内 RGB-D 图和一句话生成人体动作 | 任务 | 2.2 s → **120 ms** |
| [PocketTAKE](#p-20783) | 从已有条件生成五秒全身关节运动 | 任务 | 1.333 s → **336.5 ms** |
| [FastScoreHMR](#p-12390) | 精修已预测的单帧三维人体网格 | 阶段 | 50 ms → **2.5 ms** |

只有一个读数时，来源未列可并排的旧耗时。比较前请先核对输入与计时范围。

---

<a id="p-08348"></a>

### 01　RoomActor

**从室内 RGB-D 图和一句话生成人体动作**　·　2.2 s → **120 ms**　·　整项任务

**对照**　LINGO 单视图。

**条件**　RTX PRO 5000，HUMANISE 测试场景，每条动作。

**做法**　把场景压成高度图，让网络先定位目标区域，再生成以米为单位的运动。训练素材来自经过核验的合成视频。

**边界**　同表单视图成功率 50.9% → 74.4%。主设置使用扫描深度，单靠 RGB 估深时论文另报约 68%。

[预印本 · 2026-12-04](https://arxiv.org/abs/2612.08348v1)　·　[表 2、摘要](https://arxiv.org/html/2612.08348v1#S3.T2)　·　[项目入口](https://jingong-chen.github.io/RoomActor/)　·　[人体运动生成 · 163 篇](../topics.md#t-motion)　·　[回到目录](#overview)

---

<a id="p-20783"></a>

### 02　PocketTAKE

**从已有条件生成五秒全身关节运动**　·　1.333 s → **336.5 ms**　·　整项任务

**对照**　同一生成器 DDIM64。

**条件**　RTX 3060，固定权重，20 次热运行中位数，DDIM16。

**做法**　复用四帧一组的身体表示，把采样网格从 64 步缩到 16 步。

**边界**　三维滑脚率 6.82% → 7.01%，8 步升到 19.72%。另测从新文本到关节输出，含编码时 P50 为 471 ms。

[预印本 · 2026-12-13](https://arxiv.org/abs/2612.20783v1)　·　[表 7、表 3](https://arxiv.org/html/2612.20783v1#S6.T7)　·　[项目入口](https://github.com/ColddFlame/pockettakes)　·　[人体运动生成 · 163 篇](../topics.md#t-motion)　·　[回到目录](#overview)

---

<a id="p-12390"></a>

### 03　FastScoreHMR

**精修已预测的单帧三维人体网格**　·　50 ms → **2.5 ms**　·　局部阶段

**对照**　ScoreHMR。

**条件**　3DPW，HMR 2.0 初值，只计附加优化，计时设备未列。

**做法**　用短步扩散近似多轮分数引导修正，保留已有姿态估计器。

**边界**　PA-MPJPE 从 51.1 增到 51.4 mm。HMR 2.0 本身约 25 ms，同表传统 SMPLify 额外约一分钟。

[预印本 · 2026-12-08](https://arxiv.org/abs/2612.12390v1)　·　[表 3](https://arxiv.org/html/2612.12390v1#S4.T3)　·　[人体姿态与网格恢复 · 33 篇](../topics.md#t-body)　·　[回到目录](#overview)

---

[全部领域](../../README.md#fields)　·　下一篇　[机器人操作与具身智能 →](robot.md)
