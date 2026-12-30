[一秒量级](../README.md)　/　技术路线

# 时间是从哪里省出来的？

同一个方法可以跨领域借用。下面按最值得迁移的一个做法给每个项目归类。若有几种优化叠加，实际测量仍以整套配置为准。

[复用与预计算](#m1)　·　[减少搜索与重复计算](#m2)　·　[压缩表示](#m3)　·　[少步生成与蒸馏](#m4)　·　[模型替代与直接预测](#m5)　·　[并行与内核优化](#m6)　·　[调度与流水线](#m7)

<a id="m1"></a>

## 01　复用与预计算　·　13 项

**哪些工作只需要做一次？** 把一次昂贵的建索引、状态更新或读取提前完成。再检查缓存何时失效，以及只用一次是否划算。　[在线筛选 ↗](https://leng-mx.github.io/awesome-one-second/#route=复用与预计算)

| 工作 | 具体做法 | 口径 | 读数 |
|---|---|---|---:|
| [SpanSfM](fields/space.md#p-spansfm) | 一次 GPU 平面扫描既给位姿精修提供线索，也保留稠密深度用于后续融合。 | 任务 | 1.847 s |
| [SplatWorlds](fields/space.md#p-40948) | 把背景与物体交互拆开，复用动作和几何，用高斯场景重新渲染。 | 摊销 | 均摊 3.2 s |
| [FasterOmni](fields/vision.md#p-46762) | 优先读取关键帧，提前准备输入，并在多轮间缓存编码器输出，避免重复解码整段视频。 | 任务 | 1.01 s |
| [翁家翌 · Heuristic Learning](fields/robot.md#p-weng) | 把已解决的转笔动作固化为 365 字节的循环程序，换直径时只改握姿，省掉在新笔上反复试投。 | 任务 | 1.3 s |
| [LongContextVLA](fields/robot.md#p-03534) | 保留视觉历史和模型状态，新观测只做增量更新，推理与动作分组并行解码。 | 单步 | 824 ms |
| [Project Alicization](fields/speech.md#p-28911) | 在启动时加载已知参考素材，使第一个请求不必再等音色条件准备好。 | 阶段 | 72.9 ms |
| [Unwrite](fields/language.md#p-04321) | 读入时维护一个假设该记录不存在的状态差。删除时应用压缩差值，省下重读后文的时间。 | 任务 | 370 ms |
| [ESPA](fields/language.md#p-29160) | 像追加日志一样组织上下文，把裁剪和折叠集中在少数回合，让大部分前缀可以原样复用。 | 首响 | 50–80 ms |
| [RelScan](fields/retrieval.md#p-22760) | 把关系和视觉信息提前写成可查询数据，反复询问哪些椅子靠近白板时直接查表。 | 任务 | 0.8 ms |
| [Gouri](fields/dev.md#p-gouri) | 让纯 Go 壳直接调用系统 WebView，利用共享构建缓存缩小一次修改要重编的部分。 | 任务 | 540 ms |
| [Moodist](fields/systems.md#p-45769) | 把源和目标的切分方式编译成通信操作，直接把所需分片送到目标设备。 | 任务 | 496 ms |
| [ADAPT](fields/imaging.md#p-08723) | 迁移上一张的去噪与配准权重，依据对齐后的残差决定是否借用邻片信息。 | 单步 | 472 ms |
| [ReCALL](fields/compute.md#p-08659) | 先解少量样本，把不可行性条件存成半空间集合，新方案只需检查是否落入集合。 | 阶段 | 19.7 µs |

<a id="m2"></a>

## 02　减少搜索与重复计算　·　25 项

**能不能先知道哪里值得算？** 先缩小候选、局部搜索或提早退出。检查困难输入是否被筛掉，保留回退成本。　[在线筛选 ↗](https://leng-mx.github.io/awesome-one-second/#route=减少搜索与重复计算)

| 工作 | 具体做法 | 口径 | 读数 |
|---|---|---|---:|
| [FlashSfM](fields/space.md#p-45186) | 粗特征投票筛掉无用图对，把几何求解与高斯训练放进同一进程，省下磁盘往返。 | 任务 | 950 ms |
| [SurfInst-GS](fields/space.md#p-45777) | 按支撑表面分解空洞，在墙角等多平面相交处裁剪拼缝，再将补全结果写回高斯。 | 任务 | 2–3 s |
| [ZIPP](fields/space.md#p-33552) | 把初始三维点投影回相邻视图，只在小邻域内搜索特征对应，避开全图匹配。 | 阶段 | 11.3 ms |
| [FM-RAG Fusion](fields/space.md#p-11304) | 替换重型分割器，单次空间哈希查询拿到几何信息，把多视角语义核验移到后台。 | 单步 | 272.44 ms |
| [SABER](fields/video.md#p-44427) | 先由视觉语言模型写出大块移动的程序，再按离散调色板细修像素和透明边缘。 | 任务 | 1.17 s |
| [EfficientStream](fields/vision.md#p-17232) | 分块写入视觉记忆，复用上下文，按需找回被逐出的键值，避免重建整段视频。 | 任务 | 850 ms |
| [Crop-window Assigner](fields/vision.md#p-06804) | 把候选掩码的计算限制在裁剪窗口，避免反复处理整张图。 | 阶段 | 7 ms |
| [PocketTAKE](fields/motion.md#p-20783) | 复用四帧一组的身体表示，把采样网格从 64 步缩到 16 步。 | 任务 | 336.5 ms |
| [FastScoreHMR](fields/motion.md#p-12390) | 用短步扩散近似多轮分数引导修正，保留已有姿态估计器。 | 阶段 | 2.5 ms |
| [FlashRobo](fields/robot.md#p-36461) | 先把推理缩短，再训练能多接受几个 token 的草稿模型，最后融合解码内核。 | 阶段 | 推算 1.3 s |
| [WM4VLA](fields/robot.md#p-17132) | 用 DMD2 蒸馏到一步去噪，改用轻量 VAE，只解码决策需要的未来帧。 | 阶段 | 31.3 ms |
| [PodeRUA-2B](fields/robot.md#p-45377) | 缩小词表并量化权重，用重复出现的程序模板做推测解码。 | 单步 | 220 ms |
| [CUE-VLA](fields/robot.md#p-01383) | 门控器在新动作与缓存动作可能分歧时才查询整网，其余步骤沿用并纠偏。 | 单步 | 11.18 ms |
| [FocalRoute](fields/robot.md#p-16444) | 保留最关键的 96 个 token，同时把其余上下文汇成 32 个摘要，避免背景信息消失。 | 单步 | 16.76 ms |
| [DexReach](fields/planning.md#p-17331) | 把手指接触、整臂逆运动学和避障放在一起检查，并行筛选能执行的抓取轨迹。 | 任务 | 600 ms |
| [Fast-CogNav](fields/planning.md#p-38771) | 用三维框融合感知结果，按置信度选择需要进一步推理的物体，场景图每两步更新一次。 | 单步 | 810 ms |
| [GemNav On-Board](fields/planning.md#p-12066) | 把逐 token 轨迹生成换成一次前向的离散读出，分模块选择推理精度。 | 单步 | 398 ms |
| [FABLoc](fields/language.md#p-17924) | 冻结编码器，前向比较实际状态和预测状态的偏差，触发告警后回溯最可能的错误起点。 | 单步 | 14.7 ms |
| [SFR](fields/retrieval.md#p-02064) | 先选第一轮文档中能补充信息的句子，再轻调查询向量做一次补检索，省去生成中间推理链。 | 任务 | 41.9 ms |
| [MAGNET](fields/retrieval.md#p-16618) | 用已选证据引导下一跳注意力，复用候选文档的 KV 状态，在 vLLM 上直接获取注意力统计量。 | 阶段 | 2.16 s |
| [Remask to Repair](fields/dev.md#p-26721) | 先局部遮盖和填补，再用测试决定是否值得整段重写，容易修的样例可以提前退出。 | 任务 | 2.1 s |
| [Deckard FFmpeg](fields/dev.md#p-deckard) | 按 Matroska 的 Cluster 边界二分查找，避开从头解析每个视频包。 | 阶段 | 0.17 ms |
| [Superlog Photon](fields/dev.md#p-04258) | 小型编码器只在新模板出现时参与工作，在线根据调查反馈调整窗口分数。 | 任务 | 84 µs |
| [ESP · O₃](fields/systems.md#p-27524) | 借助连接树安排半连接顺序，避免建计划时反复扫描越来越大的关系集合。 | 阶段 | 13.3 ms |
| [FrugalCube](fields/compute.md#p-07292) | 同时搜索魔方及其逆状态，接近目标八步时转入精确查表。 | 任务 | 890 ms |

<a id="m3"></a>

## 03　压缩表示　·　13 项

**保留哪些信息就够做决定？** 降低状态、历史或空间表示的规模。优先找丢失的细节，特别是罕见动作和局部几何。　[在线筛选 ↗](https://leng-mx.github.io/awesome-one-second/#route=压缩表示)

| 工作 | 具体做法 | 口径 | 读数 |
|---|---|---|---:|
| [4K4World](fields/space.md#p-01299) | 先把多视角特征放进近密远疏的视锥体素网格，再在固定网格上逐级补入高分辨率细节。 | 任务 | 2.16 s |
| [SampleSplat](fields/space.md#p-34595) | 根据图像特征和几何决定哪些三维锚点值得分配高斯，把点数预算和像素数分开。 | 任务 | 90.97 ms |
| [StreamRender-H3](fields/video.md#p-39090) | 按序列切分注意力计算，复用 KV 缓冲区与元数据，针对固定输入形状优化内核。 | 阶段 | 217.96 ms |
| [ClipFactor](fields/video.md#p-08177) | 把一组帧共享的外观存在中间帧，仅为变化部分编码紧凑的三维时空特征。 | 摊销 | 均摊 98 ms |
| [FALD-Stereo](fields/vision.md#p-10300) | 高通掩码把细节和上下文分开处理，蒸馏时只在教师达成一致处传递监督。 | 任务 | 19 ms |
| [RoomActor](fields/motion.md#p-08348) | 把场景压成高度图，让网络先定位目标区域，再生成以米为单位的运动。训练素材来自经过核验的合成视频。 | 任务 | 120 ms |
| [Frozen Eyes](fields/planning.md#p-06637) | 冻结 DINOv2，把特征池化成 2×2 网格，世界模型只在紧凑状态上推演。 | 任务 | 632 ms |
| [TRACE-J](fields/planning.md#p-08977) | 校正候选顺序后直接读首 token 的选择分布，只复查可疑的历史状态。 | 单步 | 433 ms |
| [VoXtream3](fields/speech.md#p-07804) | 将 32 个音频码本的解码合为四步，剩下 28 个码本由连续表示一次预测。 | 首响 | 20 ms |
| [BlinkAgent](fields/language.md#p-26032) | 把历史页面压成少量学习到的 token，直接从预填充预测操作，需要说话时才逐词生成。 | 单步 | 2.05 s |
| [EdgeVDB](fields/retrieval.md#p-07423) | 维护 HNSW 邻接表时保留方向不同的远连边，控制小内存设备的查询开销。 | 任务 | 0.48 ms |
| [Physics Dogma](fields/science.md#p-23728) | 从撞击过程的快照提取形变基，把 27783 个坐标压到 46 个，减少每帧要解的未知量。 | 任务 | 2.915 s |
| [NG-RC](fields/science.md#p-07658) | 把过去的观测组织成延迟特征，只对线性读出层做岭回归，避开迭代训练。 | 任务 | 720 ms |

<a id="m4"></a>

## 04　少步生成与蒸馏　·　22 项

**许多步能学成一步吗？** 把反复迭代的教师压成少数前向。对齐采样分辨率和质量，再比较延迟与训练代价。　[在线筛选 ↗](https://leng-mx.github.io/awesome-one-second/#route=少步生成与蒸馏)

| 工作 | 具体做法 | 口径 | 读数 |
|---|---|---|---:|
| [FLiTo](fields/space.md#p-29504) | 把条件图重建和三维教师的分布匹配结合起来，让单次采样也能保留输入细节。 | 阶段 | 67.5 ms |
| [LiTE](fields/space.md#p-32394) | 在一次骨干网络前向内模拟多次潜变量更新，保留教师中间轨迹，再按可见性补入局部观测。 | 任务 | 970 ms |
| [FoldGI](fields/image.md#p-22691) | 前馈网络给出初值，学到的更新器只精修八轮，替代逐图长时间优化。 | 任务 | 220 ms |
| [DreamLite2](fields/image.md#p-12225) | 用 3.9 亿参数的混合注意力主干兼顾生成和编辑，压缩去噪步数与解码成本。 | 任务 | 1.926 s |
| [RnV](fields/image.md#p-12476) | 训练时分别约束妆容细节和人物身份，让 Qwen-Image 从 40 次网络求值压到一次。 | 任务 | 630 ms |
| [One-Step Inversion](fields/image.md#p-17929) | 用学习到的一步反演器对齐内容与风格，再交给冻结的 SANA-Sprint 合成。 | 任务 | 980 ms |
| [PixelPrism](fields/image.md#p-27478) | 主干始终在 512 网格上生成，小分支随每步补充高频细节，预览可直接复用。 | 任务 | 1.89 s |
| [ColorMF](fields/image.md#p-46793) | 把亮度和随机噪声映射到色度，一次前向就能获得一种配色，换噪声还能探索其他答案。 | 摊销 | 均摊 2.5 ms |
| [ML-2DGS](fields/image.md#p-05695) | 内容感知初始化后，用共享网络读取每轮渲染的梯度，直接预测高斯参数更新。 | 任务 | 73.7 ms |
| [GaussLM](fields/image.md#p-03592) | 为每个高斯计算曲率，学习阻尼和步长，优先修正误差大的区域。 | 任务 | 17 ms |
| [AXEL](fields/video.md#p-41284) | 把全视频注意力拆到宽、高、时间三个轴，另一分支补上全局关联，兼顾成本和远距离运动。 | 任务 | 720 ms |
| [Relay Forcing](fields/video.md#p-43772) | 先训练接近流式部署方式的教师，再蒸馏采样步数，把长视频转成连续小块。 | 单步 | 440 ms |
| [LynnReal Omni-Flash](fields/video.md#p-11071) | 把去噪蒸馏到三次前向，搭配轻量 VAE 缩短最后的解码。 | 任务 | 479 ms |
| [LinearEWM](fields/video.md#p-10559) | 用线性时间的状态更新处理长历史，保留跨视图的信息交换，最后把生成压到四步。 | 任务 | ≈ 1 s |
| [EdgeWAM](fields/robot.md#p-08581) | 保留视频骨干的浅层表示，分组读出特征，再用考虑运动学的一步解码器替代迭代去噪。 | 单步 | 122 ms |
| [CoRe-WAM](fields/robot.md#p-36925) | 在训练中让视频与动作分支的条件对齐，让动作只求值一次也能使用预测的视觉信息。 | 单步 | 281.38 ms |
| [RAPID](fields/planning.md#p-12293) | 把期望路线直接作为扩散条件，使生成车辆在采样时就考虑路网和可行运动。 | 任务 | 1.407 s |
| [Hojo-TTS-Light V2](fields/speech.md#p-20795) | 直接预测连续语音潜变量，用蒸馏把扩散头降到一次求值。 | 首响 | 11.9 ms |
| [GenGR](fields/imaging.md#p-22206) | 训练时学习高斯参数的条件分布，遇到新扫描直接采样，免去针对单个对象的优化。 | 任务 | 270 ms |
| [S-GRS](fields/imaging.md#p-12525) | 离线学习几何间的投影变换，新对象一次前向就能得到目标正弦图。 | 阶段 | 69 ms |
| [DRF](fields/imaging.md#p-43352) | 用确定性残差流直接预测缺失细节，把迭代扩散替换为一次网络调用。 | 任务 | 71 ms |
| [Lensless Live](fields/imaging.md#p-38406) | 标定编码掩膜后先用维纳滤波反卷积，再用已蒸馏成一次前向的扩散模型修复图像。 | 任务 | 738.52 ms |

<a id="m5"></a>

## 05　模型替代与直接预测　·　25 项

**能否直接得到下游要用的量？** 用预测器替代求解过程，或跳过不必要的中间输出。验证实际输入是否仍落在适用范围内。　[在线筛选 ↗](https://leng-mx.github.io/awesome-one-second/#route=模型替代与直接预测)

| 工作 | 具体做法 | 口径 | 读数 |
|---|---|---|---:|
| [TokenBrush](fields/space.md#p-13194) | 把风格条件作用于人体高斯的特征 token，直接生成风格化表示，免去每次换风格都优化一遍。 | 任务 | 710 ms |
| [CADRoom3D](fields/space.md#p-06233) | 整张图只提取一次几何特征，再分头回归平面、物体姿态和形状检索向量。 | 阶段 | 63 ms |
| [PhysMap](fields/space.md#p-01495) | 让原本用于识别物体的特征也预测材料属性，已建地图可以直接增加物理信息。 | 阶段 | 1.5 s |
| [CamTrace](fields/space.md#p-22282) | 从三维生成器交叉注意力中读出体素与像素对应，用几何方法恢复相机，省去渲染再比对。 | 阶段 | 600 ms |
| [SDFer](fields/space.md#p-07916) | 把图像编码进三平面，直接读出任意位置的带符号距离，绕开先提取网格再测距。 | 任务 | 116 ms |
| [Rigid 3D Alignment](fields/space.md#p-08181) | 从机器人 VLA 分出平移与旋转预测头，单次前向给出初始装配位姿。 | 任务 | &lt; 1 s |
| [KU²OCR](fields/vision.md#p-39435) | 用行标注和字符标注联合训练识别器，再按文字块的几何排列推断古籍阅读顺序。 | 任务 | 722.08 ms |
| [screen2tex](fields/vision.md#p-32425) | 紧裁前景，蒸馏出可在 CPU 运行的 INT8 模型，困难样本才考虑转给大模型。 | 任务 | 458 ms |
| [GenesisPi](fields/vision.md#p-05871) | 让同一几何元素的坐标彼此可见，一批预测全部分量，省去串行生成。 | 阶段 | 110 ms |
| [Crescent Moon](fields/vision.md#p-09967) | 在冻结的视觉 token 后追加 48 组空槽，一次前向同时填入各目标的框和类别。 | 任务 | 90 ms |
| [Lento 1.0](fields/robot.md#p-18627) | 把场景压成紧凑的语义表示，让模型用短 Python 片段调用机器人已有的操作。 | 单步 | 890 ms |
| [ReFlex](fields/robot.md#p-42731) | 从既有失败示例学习风险监视器，使用少量演示校准，触发后再按当前物体位置调整恢复动作。 | 单步 | 180 ms |
| [Fast-RUA](fields/robot.md#p-06021) | 用常驻 Python 工具处理空间几何与运动学，让模型输出短计划，再对工具使用做后训练。 | 单步 | &lt; 1 s |
| [R-HDLO](fields/planning.md#p-11634) | 把多种物理仿真得到的先验适配到手上的软管，用学到的动力学批量筛选候选动作。 | 单步 | ≈ 1.07 s |
| [AMoMo](fields/planning.md#p-29449) | 把接触点视为轨迹第一个路点，由视频模型一次前向直接读出运动，跳过生成和追踪未来视频。 | 任务 | 352 ms |
| [IntentSum](fields/language.md#p-13160) | 先把界面和操作转换成精简文本，再微调 2.47 亿参数的 FLAN-T5 做意图归纳。 | 任务 | 1.014 s |
| [ICL vs FT](fields/language.md#p-03778) | 用固定规则的示例离线微调 Llama-3.1-8B 的 LoRA 适配器，线上省掉长前缀。 | 首响 | 380 ms |
| [OneModel · MusicMind](fields/retrieval.md#p-16518) | 把关键词搜索与自然语言请求联合训练，替换多次提示调用和二次搜索校验。 | 任务 | ≈ 500 ms |
| [ICC-AIRMap-CA](fields/systems.md#p-02118) | 把每次部署重新拟合高斯过程改成微调 12 个参数，再做一次交叉注意力前向。 | 任务 | 56.6 ms |
| [SegLite-CT](fields/imaging.md#p-32524) | 用小型空洞卷积网络一次处理完整体积，减少重叠窗口反复计算。 | 任务 | 550 ms |
| [AmoRET](fields/science.md#p-06445) | 摊掉反复模拟的成本，先用合成光谱训练后验估计器，再为每颗新行星直接推断。 | 任务 | 50 ms |
| [Survey-anchored World Model](fields/science.md#p-33459) | 保持纵向地层，压缩横向状态。每次都从勘测锚点补回小尺度细节。 | 任务 | 700 ms |
| [Hurricane Flood Emulator](fields/science.md#p-23256) | 把水位场编码后递归预测，再解码回社区尺度，供批量筛选风暴情景。 | 摊销 | 均摊 170 ms |
| [RF Field Surrogate](fields/science.md#p-14447) | 把线圈参数和空间坐标送入三维条件 U-Net，用仿真样本训练出可重复调用的代理模型。 | 任务 | 3.17 s |
| [Fit2Mix](fields/science.md#p-04974) | 先拟合局部周期和残差，再让只有 2430 个共享参数的读出器根据可靠性混合预测。 | 任务 | 66.8 ms |

<a id="m6"></a>

## 06　并行与内核优化　·　18 项

**同样的运算能少搬几次数据吗？** 同时处理更多独立工作，合并内核或改变数据布局。对照时记下设备数、内存和预热。　[在线筛选 ↗](https://leng-mx.github.io/awesome-one-second/#route=并行与内核优化)

| 工作 | 具体做法 | 口径 | 读数 |
|---|---|---|---:|
| [InstantGS](fields/space.md#p-29510) | 用训练统计量决定增删哪些高斯，多视角合批光栅化，缩短优化循环。 | 任务 | 600 ms |
| [DMap](fields/space.md#p-35478) | 从三维模型给出的初值出发，联合使用稠密局部匹配和几何优化，修正像素级偏差。 | 任务 | 3.9 s |
| [SPAR-9B](fields/robot.md#p-22941) | 缓存公共前缀，推测解码动作后缀，保护递归状态精度并将算子融合到常驻内核。 | 单步 | 148.7 ms |
| [vla-hip](fields/robot.md#p-13120) | 把策略算子融合进专用 HIP 内核，逐模型对照独立 CPU 实现检查数值。 | 单步 | 129.4 ms |
| [LiteVA](fields/robot.md#p-07734) | 用生产调度器已有的任务编号代替开放文本，紧凑视觉网络直接生成动作块。 | 单步 | 14.2 ms |
| [FAR](fields/robot.md#p-07966) | 用 CUDA Graphs 和选择性编译消除调度开销，固定任务条件提前计算。 | 单步 | 7.81 ms |
| [Vec-DESPOT](fields/planning.md#p-19910) | 把多个可能世界的状态按字段连续存放，利用 CPU 向量指令同时模拟行动后果。 | 单步 | 预算 100 ms |
| [FLINT](fields/planning.md#p-00757) | 沿热流连续改进整条路径，把终点、碰撞和力矩约束一起纳入求解。 | 任务 | 41 ms |
| [PACT-TTS](fields/speech.md#p-43749) | 用词边界为所有音频帧和码本提供共同时间轴，让模型并行合成，并按读错的词局部训练。 | 任务 | 630 ms |
| [cohere-metal](fields/speech.md#p-cohere-metal) | 用手写 Metal 内核和 4 位解码器转写，音频已在内存，单段长度中位数 5.8 s。 | 任务 | 16.1 ms |
| [MARS](fields/retrieval.md#p-04573) | 在合并部分分数时分区归约，高成本的精排只留给少数文档，利用矩阵单元算 MaxSim。 | 任务 | 9.7 ms |
| [gpucc](fields/dev.md#p-gpucc) | 让 GPU 同时完成预处理、解析、寄存器分配和目标文件生成，主机只负责搬运数据。 | 任务 | ≈ 60 ms |
| [fastsh](fields/dev.md#p-fastsh) | 用常驻 Rust 进程接收批量命令，复用文件遍历并及时回收子进程管道。 | 阶段 | 750 ms |
| [Anydev-Auto](fields/systems.md#p-10445) | 让编程智能体改写推理路径，验收程序同时检查速度和正确性，再用历次结果更新验收提示。 | 阶段 | 920.9 ms |
| [KPSplat](fields/imaging.md#p-26326) | 在投影域累加少量径向采样，避免每轮在整张过采样网格上做卷积。 | 任务 | 370 ms |
| [DABS](fields/science.md#p-22657) | 把多类主体与会计约束写进可微的 JAX 仿真器，批量更新状态，还能对可校准部分求导。 | 任务 | 228 ms |
| [cuDSS × Chrono](fields/science.md#p-13770) | 把 485817 维稀疏系统的分析、分解与回代放到 GPU，重复步骤还能复用结构分析。 | 阶段 | 972.9 ms |
| [deblais](fields/compute.md#p-10976) | 网络单纯形按需寻找改进运输方案的边，避免显式保存全部点对代价。 | 任务 | 662 ms |

<a id="m7"></a>

## 07　调度与流水线　·　12 项

**用户真正等的是哪一段？** 重排跨模块的先后关系，让最重要的结果优先出现。检查完整过程和下一次请求是否更慢。　[在线筛选 ↗](https://leng-mx.github.io/awesome-one-second/#route=调度与流水线)

| 工作 | 具体做法 | 口径 | 读数 |
|---|---|---|---:|
| [TeleServe](fields/video.md#p-08979) | 限制超前生成的缓冲量，分开去噪和缓存写入，在采样步边界优先调度刚发生的操作。 | 单步 | 1.051 s |
| [Loxi-Edit](fields/video.md#p-12697) | 只关注对齐的驱动帧及短历史，四步去噪分两级并行，单独安排编解码。 | 单步 | 397 ms |
| [Spec-WAM](fields/robot.md#p-29141) | 提前生成候选未来视频与动作，观测到达后验证，失败时才重算。 | 单步 | 146.68 ms |
| [PyRUA-Coder 1.0](fields/robot.md#p-17172) | 将自然语言推理改写成短程序，用机器人代码训练多 token 预测头，再成块验收草稿。 | 单步 | 910 ms |
| [SpecRender](fields/planning.md#p-13933) | 提前渲染候选位姿，核对自车和周围车辆状态后决定是否沿用，同时把图像处理移到 GPU。 | 单步 | 138.91 ms |
| [Sophon-Realtime v2](fields/speech.md#p-12517) | 让说话、判断用户是否说完和私下推理并行，在结论可信前控制措辞与进度。 | 首响 | 1.22 s |
| [Spero-1](fields/speech.md#p-08475) | 因果合成先交付两帧，随后随播放进度逐渐增大分包，缩短首次等待。 | 首响 | 318 ms |
| [GuardMem](fields/language.md#p-12439) | 把后台维护按 token 切成可暂停的小块，让前台请求在切换点插入。 | 首响 | 637.1 ms |
| [RSInfer](fields/systems.md#p-05815) | 把常驻权重和运行逻辑分开，按依赖关系只重建变更影响到的组件。 | 任务 | 1.53 s |
| [AgentENV](fields/systems.md#p-35218) | 将文件和内存状态分层保存，启动时按需读取，避免每次先完整下载镜像。 | 任务 | 590 ms |
| [B-LEgato](fields/systems.md#p-13668) | 广播站同步时钟并预告相邻频道，接收端提前评估候选站，按时隙切换。 | 任务 | 10 ms |
| [Yucca](fields/systems.md#p-14394) | 把分支所需的内存页放在共享池，远端按需映射并在写入时复制，减少重传快照。 | 任务 | 40–90 ms |

[把方法变成八个实验](ideas.md)　·　[回首页](../README.md)
