[Awesome One Second](../README.md#fields) / [Benchmark comparisons](origins.md)

# Open problems

Proposed experiments only. These targets are unmeasured and excluded from the project count.

| Problem | References | Experiment | Acceptance test |
|:---|:---|:---|:---|
| Camera coverage before 3D preview | [SpanSfM](fields/space.md#p-spansfm) · [FlashSfM](fields/space.md#p-45186) | Rematch only unregistered views near coverage gaps. Compare with fixed and exhaustive matching on identical inputs. | Beat 32 complete scenes out of 55 within 3 s without lowering 1° pose AUC. |
| Grip selection | [Pen spinning](origins.md#pen) | Train a shallow tree on initial pen pose to choose between the two policies. Keep a separate block of unseen seeds. | Beat the better fixed policy on paired trials and check adjacent diameters. |
| Time to a useful spoken answer | [Sophon-Realtime](fields/speech.md#p-12517) · [VoXtream3](fields/speech.md#p-07804) | Compare streaming speech with a policy that waits for an answer-bearing phrase. | Reduce p95 time to the first correct claim at matched accuracy. |
| Adaptive Gaussian counts | [SampleSplat](fields/space.md#p-34595) · [FoldGI](fields/image.md#p-22691) | Use initial residuals to allocate extra Gaussians only to difficult images. | Reduce p95 latency at matched resolution, PSNR and perceptual error. |
| Incremental application reloads | [gpucc](fields/dev.md#p-gpucc) · [RSInfer](fields/systems.md#p-05815) | Rebuild only affected components and reload them into a warm process. | Beat a full restart from save to first passing test, including invalidation failures. |
| Evidence reuse for follow-up questions | [RelScan](fields/retrieval.md#p-22760) · [SFR](fields/retrieval.md#p-02064) | Cache evidence independently of its ranking and rerank per question. | Lower session time including index construction with no evidence recall loss. |
| Action-aware video scheduling | [TeleServe](fields/video.md#p-08979) · [Loxi-Edit](fields/video.md#p-12697) | Prioritize the earliest frame affected by an action under a fixed buffer budget. | Lower p95 action-to-display time without increasing stalls. |
| Surrogate fallback | [AmoRET](fields/science.md#p-06445) · [Physics Dogma](fields/science.md#p-23728) | Route uncertain predictions to the original solver and count fallback cost. | Preserve tail error on shifted inputs while reducing total wall time. |
