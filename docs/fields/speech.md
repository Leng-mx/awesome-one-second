[一秒量级](../../README.md)　/　领域 08　/　Speech

<a id="overview"></a>

# 语音合成与交互

开口早、说完快、转写准是三个目标。首个音频包、完整音频和回答里的结论需要分开看。

**7 项**　·　[计时口径](../method.md#clock)　·　[按加速方法选读](../methods.md)　·　[在线筛选本领域 ↗](https://leng-mx.github.io/awesome-one-second/#field=speech)

| 工作 | 交付结果 | 口径 | 之前 → 现在 |
|---|---|---|---:|
| [PACT-TTS](#p-43749) | 生成完整的长篇英文朗读音频 | 任务 | 6.83 s → **630 ms** |
| [Sophon-Realtime v2](#p-12517) | 语音问答中从用户说完到助手开口 | 首响 | 5.58 s → **1.22 s** |
| [Spero-1](#p-08475) | 让客户端听到合成英语的首包 | 首响 | 2.044 s → **318 ms** |
| [VoXtream3](#p-07804) | 输入第一个词后发出第一包合成语音 | 首响 | 74 ms → **20 ms** |
| [Project Alicization](#p-28911) | 让双工助手第一轮输出英语合成语音块 | 阶段 | 2.562 s → **72.9 ms** |
| [Hojo-TTS-Light V2](#p-20795) | 让零样本合成器输出第一段可播放音频 | 首响 | 628.2 ms → **11.9 ms** |
| [cohere-metal](#p-cohere-metal) | 在 Mac 上把一段英语音频转成完整文字 | 任务 | 92.3 ms → **16.1 ms** |

只有一个读数时，来源未列可并排的旧耗时。比较前请先核对输入与计时范围。

---

<a id="p-43749"></a>

### 01　PACT-TTS

**生成完整的长篇英文朗读音频**　·　6.83 s → **630 ms**　·　整项任务

**对照**　Piper。

**条件**　单张 A100，LibriTTS 长段与 Gutenberg，两组中位时间的几何平均。

**做法**　用词边界为所有音频帧和码本提供共同时间轴，让模型并行合成，并按读错的词局部训练。

**边界**　四套基准平均词错率 1.76% → 1.47%。较快的 FastSpeech 2 Conformer 长段为 830 ms。此处统计整段完成时间。

[预印本 · 2026-12-27](https://arxiv.org/abs/2612.43749v1)　·　[表 1、附录 B](https://arxiv.org/html/2612.43749v1#S4.T1)　·　[语音合成 · 97 篇](../topics.md#t-tts)　·　[回到目录](#overview)

---

<a id="p-12517"></a>

### 02　Sophon-Realtime v2

**语音问答中从用户说完到助手开口**　·　5.58 s → **1.22 s**　·　首次响应

**对照**　先思考再说话。

**条件**　同权重、同 GPU，Big Bench Audio 一千题，字符流式输出，中位数。

**做法**　让说话、判断用户是否说完和私下推理并行，在结论可信前控制措辞与进度。

**边界**　口述准确率 98.1% → 97.6%。说出答案的时间反而从 5.6 s 增到 12.5 s，开口快和答完快是两件事。

**比较时注意**　仅衡量第一次发声。

[预印本 · 2026-12-08](https://arxiv.org/abs/2612.12517v1)　·　[表 6](https://arxiv.org/html/2612.12517v1#S8.T6)　·　[项目入口](https://github.com/adventists-ai/sophon-realtime)　·　[实时语音交互 · 124 篇](../topics.md#t-voice)　·　[回到目录](#overview)

---

<a id="p-08475"></a>

### 03　Spero-1

**让客户端听到合成英语的首包**　·　2.044 s → **318 ms**　·　首次响应

**对照**　整文件合成后才返回。

**条件**　Mac 到公网 API，spero-f1，客户端中位数。

**做法**　因果合成先交付两帧，随后随播放进度逐渐增大分包，缩短首次等待。

**边界**　公网 P90 为 431 ms。单独的流式测试中女声过了词错率门槛，男声未过。不能据此推算整句完成时间。

[预印本 · 2026-12-05](https://arxiv.org/abs/2612.08475v1)　·　[表 12、图 14](https://arxiv.org/html/2612.08475v1#S10.T12)　·　[项目入口](https://github.com/0daycloud/spero-1)　·　[语音合成 · 97 篇](../topics.md#t-tts)　·　[回到目录](#overview)

---

<a id="p-07804"></a>

### 04　VoXtream3

**输入第一个词后发出第一包合成语音**　·　74 ms → **20 ms**　·　首次响应

**对照**　VoXtream2。

**条件**　RTX 3090，BF16，边读边说的全流式模式。

**做法**　将 32 个音频码本的解码合为四步，剩下 28 个码本由连续表示一次预测。

**边界**　实时率 0.256 → 0.091。换到 M4 单核 INT8，输出流的首包为 204 ms，输入协议也不同。

[预印本 · 2026-12-04](https://arxiv.org/abs/2612.07804v1)　·　[表 10、§4.3](https://arxiv.org/html/2612.07804v1#S4.T10)　·　[项目入口](https://github.com/herimor/voxtream)　·　[语音合成 · 97 篇](../topics.md#t-tts)　·　[回到目录](#overview)

---

<a id="p-28911"></a>

### 05　Project Alicization

**让双工助手第一轮输出英语合成语音块**　·　2.562 s → **72.9 ms**　·　局部阶段

**对照**　未预载参考音频。

**条件**　B300，首轮英语，配置中提前指定参考音频。

**做法**　在启动时加载已知参考素材，使第一个请求不必再等音色条件准备好。

**边界**　省下的等待转移到了启动阶段。临时更换音色不一定受益，整轮对话还要经过识别和回答。

[预印本 · 2026-12-17](https://arxiv.org/abs/2612.28911v1)　·　[附录 E、表 E.1](https://arxiv.org/html/2612.28911v1#A5.SS0.SSS0.Px3.p1.1)　·　[语音合成 · 97 篇](../topics.md#t-tts)　·　[回到目录](#overview)

---

<a id="p-20795"></a>

### 06　Hojo-TTS-Light V2

**让零样本合成器输出第一段可播放音频**　·　628.2 ms → **11.9 ms**　·　首次响应

**对照**　F5-TTS。

**条件**　RTX 4090，Seed-TTS，单次函数求值，首音均值。

**做法**　直接预测连续语音潜变量，用蒸馏把扩散头降到一次求值。

**边界**　P95 为 12.3 ms，实时因子 0.032。CPU 首音均值另为 105.1 ms，首音快不表示整句已生成。

[预印本 · 2026-12-13](https://arxiv.org/abs/2612.20795v1)　·　[表 5、§3](https://arxiv.org/html/2612.20795v1#S3.T5)　·　[项目入口](https://github.com/HojoAI/Hojo-TTS-Light-V2)　·　[语音合成 · 97 篇](../topics.md#t-tts)　·　[回到目录](#overview)

---

<a id="p-cohere-metal"></a>

### 07　cohere-metal

**在 Mac 上把一段英语音频转成完整文字**　·　92.3 ms → **16.1 ms**　·　整项任务

**对照**　Cohere 的 PyTorch MPS BF16。

**条件**　M5 Pro 24 GB，LibriSpeech test-clean 2620 段，逐条计时中位数。

**做法**　用手写 Metal 内核和 4 位解码器转写，音频已在内存，单段长度中位数 5.8 s。

**边界**　词错率 1.78% → 1.77%，P95 为 34 ms。两种实现有 155 段文本不完全相同。

[代码库 · 2026-12-08](https://github.com/BradleyFarquharson/cohere-metal)　·　[Results](https://github.com/BradleyFarquharson/cohere-metal/blob/f48edd5f476d1e65d2cb652f2f1a6458dce51aec/README.md#L9-L29)　·　[语音识别 · 176 篇](../topics.md#t-asr)　·　[回到目录](#overview)

---

[全部领域](../../README.md#fields)　·　下一篇　[语言模型与智能体 →](language.md)
