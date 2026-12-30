[一秒量级](../../README.md)　/　领域 11　/　Developer Tools

<a id="overview"></a>

# 编译与开发工具

一次保存、一次测试、一次工具调用。热点缓存、工作进程和工具外的等待都影响使用感受。

**6 项**　·　[计时口径](../method.md#clock)　·　[按加速方法选读](../methods.md)　·　[在线筛选本领域 ↗](https://leng-mx.github.io/awesome-one-second/#field=dev)

| 工作 | 交付结果 | 口径 | 之前 → 现在 |
|---|---|---|---:|
| [gpucc](#p-gpucc) | 编译 SQLite 3.47 的 C 源码生成目标文件 | 任务 | ≈ 3.8 s → **≈ 60 ms** |
| [Gouri](#p-gouri) | 修改一行后增量重建 OpenPencil 桌面应用 | 任务 | 3.32 s → **540 ms** |
| [fastsh](#p-fastsh) | 让编程助手完成仓库与日志检查的工具调用 | 阶段 | 25.2 s → **750 ms** |
| [Remask to Repair](#p-26721) | 给一段有错误的函数生成能通过测试的补丁 | 任务 | 2.8 s → **2.1 s** |
| [Deckard FFmpeg](#p-deckard) | 在缺少索引的 4K 视频中定位 20 秒处 | 阶段 | 11.94 ms → **0.17 ms** |
| [Superlog Photon](#p-04258) | 筛查一个含 100 行的系统日志窗口 | 任务 | 7.263 ms → **84 µs** |

只有一个读数时，来源未列可并排的旧耗时。比较前请先核对输入与计时范围。

---

<a id="p-gpucc"></a>

### 01　gpucc

**编译 SQLite 3.47 的 C 源码生成目标文件**　·　≈ 3.8 s → **≈ 60 ms**　·　整项任务

**对照**　GCC -O0。

**条件**　RTX 3090 常驻编译进程，对照 31 vCPU EPYC 7H12，约 29.4 万行。

**做法**　让 GPU 同时完成预处理、解析、寄存器分配和目标文件生成，主机只负责搬运数据。

**边界**　两侧耗时均为约数。作者报告测试 SQL 输出逐位一致，未计首次 CUDA 启动，不代表编译产物运行更快。

**比较时注意**　GPU 与 CPU 对比。

[代码库 · 2026-12-25](https://github.com/kklemon/gpucc)　·　[What It Compiles](https://github.com/kklemon/gpucc/blob/15c7fcf6ddff818b627531815f4acb3fce88c94c/README.md#L26-L37)　·　[编译器与构建 · 319 篇](../topics.md#t-compile)　·　[回到目录](#overview)

---

<a id="p-gouri"></a>

### 02　Gouri

**修改一行后增量重建 OpenPencil 桌面应用**　·　3.32 s → **540 ms**　·　整项任务

**对照**　Rust Tauri v2。

**条件**　Apple M4 Pro，12 核，macOS，已移植 57 条命令。

**做法**　让纯 Go 壳直接调用系统 WebView，利用共享构建缓存缩小一次修改要重编的部分。

**边界**　前端源文件未改，但原生壳做了迁移。全新调试构建仍需 4.20 s，收益取决于缓存和改动范围。

**比较时注意**　重写应用外壳。

[代码库 · 2026-12-06](https://github.com/choism4/gouri)　·　[OpenPencil 增量构建](https://github.com/choism4/gouri/blob/5d91e970c6f0a42b2e5b0d236069a75df58c14a7/README.md#L57-L70)　·　[编译器与构建 · 319 篇](../topics.md#t-compile)　·　[回到目录](#overview)

---

<a id="p-fastsh"></a>

### 03　fastsh

**让编程助手完成仓库与日志检查的工具调用**　·　25.2 s → **750 ms**　·　局部阶段

**对照**　Claude Code CLI 原工具执行。

**条件**　Windows 11，22 项检查，作者记录的一次 Claude Code CLI 运行。

**做法**　用常驻 Rust 进程接收批量命令，复用文件遍历并及时回收子进程管道。

**边界**　22/22 通过，调用 11 → 2 次。计时包含工具执行部分，完整对话从 39.1 s 降至 21.3 s，单次演示受模型调度影响。

**比较时注意**　单次工具运行。

[代码库 · 2026-12-06](https://github.com/QwinkleTee/fastsh)　·　[22 项检查对照](https://github.com/QwinkleTee/fastsh/blob/a7e48b6962de662028d938dd613a7c57643caae6/README.md#L49-L57)　·　[智能编程与修复 · 615 篇](../topics.md#t-coding)　·　[回到目录](#overview)

---

<a id="p-26721"></a>

### 04　Remask to Repair

**给一段有错误的函数生成能通过测试的补丁**　·　2.8 s → **2.1 s**　·　整项任务

**对照**　Dream-Coder-7B 带测试重写。

**条件**　单张 A100，HumanEvalFix，单例，含可见测试执行。

**做法**　先局部遮盖和填补，再用测试决定是否值得整段重写，容易修的样例可以提前退出。

**边界**　Dream-Coder 修复率 75.0% → 82.3%。用 Qwen2.5-Coder-7B 时为 14.9 → 5.7 s，修复率 93.9%。

[预印本 · 2026-12-16](https://arxiv.org/abs/2612.26721v1)　·　[表 7](https://arxiv.org/html/2612.26721v1#S4.T7)　·　[项目入口](https://github.com/TalOved1/RtR)　·　[智能编程与修复 · 615 篇](../topics.md#t-coding)　·　[回到目录](#overview)

---

<a id="p-deckard"></a>

### 05　Deckard FFmpeg

**在缺少索引的 4K 视频中定位 20 秒处**　·　11.94 ms → **0.17 ms**　·　局部阶段

**对照**　上游 FFmpeg。

**条件**　Xeon 6975P-C，4K60 HEVC MKV，单次 av_seek_frame。

**做法**　按 Matroska 的 Cluster 边界二分查找，避开从头解析每个视频包。

**边界**　两者命中相同 PTS 20000。仅为定位调用，不能把它当成解码第一帧或完成视频导出的耗时。

[代码库 · 2026-12-13](https://github.com/timsoret/deckard-ffmpeg)　·　[MKV seek 基准](https://github.com/timsoret/deckard-ffmpeg/blob/df646f7cc5a140c2ff6a4c798a4ec7f6f27aead3/README.md#L90-L96)　·　[视频编码与传输 · 49 篇](../topics.md#t-video)　·　[回到目录](#overview)

---

<a id="p-04258"></a>

### 06　Superlog Photon

**筛查一个含 100 行的系统日志窗口**　·　7.263 ms → **84 µs**　·　整项任务

**对照**　LogMoE 三专家 LSTM 部分。

**条件**　单 CPU 核，四个未见系统，常规掩码与评分平均时间。

**做法**　小型编码器只在新模板出现时参与工作，在线根据调查反馈调整窗口分数。

**边界**　最高 p99 为 0.163 ms。未见模板另需 9.2–12.3 ms 编码及哈希开销，不能与大模型每模板的调用延迟直接相除。

**比较时注意**　基线只含 LSTM。

[预印本 · 2026-12-02](https://arxiv.org/abs/2612.04258v1)　·　[§5.5、图 3](https://arxiv.org/html/2612.04258v1#S5.SS5.p1.1)　·　[日志与异常检测 · 149 篇](../topics.md#t-logs)　·　[回到目录](#overview)

---

[全部领域](../../README.md#fields)　·　下一篇　[推理服务与计算系统 →](systems.md)
