[Awesome One Second](../../README.md) / [All categories](../../README.md#fields) / Vision and OCR

<a id="overview"></a>

# Vision and OCR

Recognition, document processing, video QA and stereo.

**8 projects** · [Filter in explorer](https://leng-mx.github.io/awesome-one-second/#field=vision) · [Timing definitions](../method.md#clock)

[KU²OCR](#p-39435) · [FasterOmni](#p-46762) · [EfficientStream](#p-17232) · [screen2tex](#p-32425) · [GenesisPi](#p-05871) · [Crescent Moon](#p-09967) · [Crop-window Assigner](#p-06804) · [FALD-Stereo](#p-10300)

<a id="p-39435"></a>

## KU²OCR

[KU²OCR: Efficient OCR for Japanese Historical Books](https://arxiv.org/abs/2612.39435v1) · 2026-12-22

| Metric | Benchmark |
|:---|:---|
| Full task | Transcribe a page of historical Japanese cursive |
| Time | 42.94706 s → [**722.08 ms**](https://arxiv.org/pdf/2612.39435v1#page=19) |
| Baseline | Honkoku-OCR |
| Setup | Core i5-11600K, NDL test set, fine-tuned model, mean of five runs |
| Method | Joint line and character supervision trains the recognizer. Text-block geometry determines reading order. |
| Trade-offs | Character error rate fell from 52.37% to a still-high 46.69%. NDLkotenOCR-Lite took 971.52 ms and had better LCS-F1. |

[Paper](https://arxiv.org/abs/2612.39435v1) · [Project](https://ruiyangju.github.io/KU2OCR) · [Table 8, PDF p. 19](https://arxiv.org/pdf/2612.39435v1#page=19) · [Text and equation recognition](../topics.md#t-ocr) · [↑ Index](#overview)

<a id="p-46762"></a>

## FasterOmni

[FasterOmni: Training-Free Codec-Aware and Pipeline-Accelerated Inference for Omnimodal Video Reasoning](https://arxiv.org/abs/2612.46762v1) · 2026-12-29

| Metric | Benchmark |
|:---|:---|
| Full task | Answer a follow-up question about a video |
| Time | 5.72 s → [**1.01 s**](https://arxiv.org/html/2612.46762v1#S5.F6) |
| Baseline | Qwen2.5-Omni-7B, 32 frames |
| Setup | RTX 5090, 556 videos with two questions each, mean follow-up latency |
| Method | Keyframe selection, prefetching and cross-turn encoder caching avoid decoding an entire video twice. |
| Trade-offs | The first turn receives less benefit. Disabling reuse, prefetch and caching reduces the speedup on the full test to 1.52×. |

[Paper](https://arxiv.org/abs/2612.46762v1) · [Repo](https://github.com/holEeast979/FasterOmni) · [Figure 6](https://arxiv.org/html/2612.46762v1#S5.F6) · [Video understanding and QA](../topics.md#t-videoqa) · [↑ Index](#overview)

<a id="p-17232"></a>

## EfficientStream

[EfficientStream: Towards Real-Time Streaming Video Understanding on Mobile Devices](https://arxiv.org/abs/2612.17232v1) · 2026-12-10

| Metric | Benchmark |
|:---|:---|
| Full task | Answer a question about a live stream |
| Time | 1.91 s → [**850 ms**](https://arxiv.org/html/2612.17232v1#S3.T2) |
| Baseline | Qwen3.5-0.8B |
| Setup | AMD MI210, 0.8B variant, question arrival to final token |
| Method | Chunked visual memory and on-demand KV retrieval let the model reuse context without rebuilding the stream. |
| Trade-offs | Mean perception and memory score rose from 53.8 to 61.1. The 4B model took 1.64 s. The separate 120 ms phone result ends at the first token. |

[Paper](https://arxiv.org/abs/2612.17232v1) · [Table 2, abstract](https://arxiv.org/html/2612.17232v1#S3.T2) · [Video understanding and QA](../topics.md#t-videoqa) · [↑ Index](#overview)

<a id="p-32425"></a>

## screen2tex

[Small First, Large on Demand: Real-Time Formula Recognition with a Multimodal LLM Cascade](https://arxiv.org/abs/2612.32425v1) · 2026-12-14

| Metric | Benchmark |
|:---|:---|
| Full task | Convert printed equations to LaTeX at p95 |
| Time | 4.311 s → [**458 ms**](https://arxiv.org/html/2612.32425v1#S7.T10) |
| Baseline | TexTeller 3.0 ONNX, p95 |
| Setup | Four pinned Threadripper PRO 7975WX cores, 240 printed problems, three student runs, p95 |
| Method | Tight cropping and INT8 distillation move recognition to the CPU. Difficult samples can escalate to a larger teacher. |
| Trade-offs | Only the student includes KaTeX validation. Equations over 150 tokens reached 2.766 s at p99. Teacher fallback costs extra. |
| Comparison | Validation and repetition counts differ. |

[Paper](https://arxiv.org/abs/2612.32425v1) · [Model](https://huggingface.co/wei2hu0/screen2tex-student-104m) · [Table 10](https://arxiv.org/html/2612.32425v1#S7.T10) · [Text and equation recognition](../topics.md#t-ocr) · [↑ Index](#overview)

<a id="p-05871"></a>

## GenesisPi

[GenesisPi: Bidirectional Attention and Multi-Teacher Distillation for Embodied Spatial Reasoning](https://arxiv.org/abs/2612.05871v1) · 2026-12-03

| Metric | Benchmark |
|:---|:---|
| Stage | Decode spatial coordinates and an answer |
| Time | 320 ms → [**110 ms**](https://arxiv.org/html/2612.05871v1#S4.T4) |
| Baseline | Autoregressive coordinate decoding |
| Setup | L20X, 4B model, BF16, single sample, first token to end of answer |
| Method | Coordinates within one geometric element attend to each other and decode in parallel. |
| Trade-offs | ScanRefer accuracy at IoU 0.25 rose from 38.4 to 42.8. The clock excludes visual encoding and prefix prefill. |

[Paper](https://arxiv.org/abs/2612.05871v1) · [Table 4a, Appendix E.2](https://arxiv.org/html/2612.05871v1#S4.T4) · [Visual and spatial grounding](../topics.md#t-ground) · [↑ Index](#overview)

<a id="p-09967"></a>

## Crescent Moon

[Crescent Moon: One-Pass Object Detection from a Small Vision-Language Model](https://arxiv.org/abs/2612.09967v1) · 2026-12-06

| Metric | Benchmark |
|:---|:---|
| Full task | Detect objects across 80 classes in one photo |
| Time | 204 ms → [**90 ms**](https://arxiv.org/html/2612.09967v1#S2.T1) |
| Baseline | Moondream 3.1 |
| Setup | One L40S, COCO, no tiling |
| Method | The model appends 48 groups of empty slots to frozen visual tokens and predicts boxes and classes in parallel. |
| Trade-offs | F1 at IoU 0.5 rose from 0.684 to 0.696. The baseline received ground-truth class prompts. A dedicated YOLO11x detector took 18 ms. |

[Paper](https://arxiv.org/abs/2612.09967v1) · [Repo](https://github.com/koogle/crescent-moon) · [Table 1, Figure 2](https://arxiv.org/html/2612.09967v1#S2.T1) · [Object detection](../topics.md#t-det) · [↑ Index](#overview)

<a id="p-06804"></a>

## Crop-window Assigner

[Faster Mask-Aware Label Assignment for YOLO Instance Segmentation without Changing a Single Bit](https://arxiv.org/abs/2612.06804v1) · 2026-12-04

| Metric | Benchmark |
|:---|:---|
| Stage | Assign mask labels during YOLO training |
| Time | 88.7 ms → [**7 ms**](https://arxiv.org/html/2612.06804v1#S4.T4) |
| Baseline | Original mask assigner |
| Setup | RTX 5080, 640 px, batch 8, AMP, synthetic tiny workload |
| Method | The assigner evaluates candidate masks inside crop windows, avoiding repeated full-image operations. |
| Trade-offs | Outputs matched bit for bit before timing. Incremental peak memory fell from 2,437 to 521 MiB. Larger objects bring smaller gains. The full training step costs more. |

[Paper](https://arxiv.org/abs/2612.06804v1) · [Repo](https://github.com/darkstar1227/bit-exact-mask-assigner) · [Table 4](https://arxiv.org/html/2612.06804v1#S4.T4) · [Image segmentation](../topics.md#t-seg) · [↑ Index](#overview)

<a id="p-10300"></a>

## FALD-Stereo

[FALD-Stereo: Frequency-Aware Low-Rank Distillation for Efficient Stereo Matching](https://arxiv.org/abs/2612.10300v1) · 2026-12-07

| Metric | Benchmark |
|:---|:---|
| Full task | Estimate disparity from a stereo pair |
| Time | 22 ms → [**19 ms**](https://arxiv.org/html/2612.10300v1#Sx3.T1) |
| Baseline | BANet-2D |
| Setup | RTX 3090, KITTI resolution, single-pair inference |
| Method | High-pass masks separate detail from context. Distillation transfers supervision where teachers agree. |
| Trade-offs | KITTI 2015 D1-all error fell from 1.83% to 1.72%. A larger variant reached 1.64% in 23 ms. |

[Paper](https://arxiv.org/abs/2612.10300v1) · [Table 1, supplementary Table S1](https://arxiv.org/html/2612.10300v1#Sx3.T1) · [Depth and stereo matching](../topics.md#t-depth) · [↑ Index](#overview)
