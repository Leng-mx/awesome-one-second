[Awesome One Second](../../README.md) / [All categories](../../README.md#fields) / Speech & Audio

<a id="overview"></a>

# Speech & Audio

Speech recognition, synthesis and voice assistants.

**12 projects** · [Filter in explorer](https://leng-mx.github.io/awesome-one-second/#field=speech) · [Timing definitions](../method.md#clock)

[Warp STT](#p-warp-stt) · [Warp TTS](#p-warp-tts) · [PACT-TTS](#p-43749) · [Sophon-Realtime v2](#p-12517) · [Spero-1](#p-08475) · [VoXtream3](#p-07804) · [Project Alicization](#p-28911) · [Hojo-TTS-Light V2](#p-20795) · [cohere-metal](#p-cohere-metal) · [Listen, Then Resynthesize](#p-05293) · [StreamFlowTSE](#p-42954) · [L3Voice](#p-14970)

<a id="p-warp-stt"></a>

## Warp STT

[chuanqisun/warp-stt](https://github.com/chuanqisun/warp-stt) · 2026-12-31

| Metric | Benchmark |
|:---|:---|
| First output | Return the first transcript token from a WebAssembly recognizer |
| Time | 216 ms → [**13.3 ms**](https://github.com/chuanqisun/warp-stt/blob/c146aa55453c7d89af10c7c3fedb2a894d9d4373/README.md#L130-L159) |
| Baseline | cactus.wasm, one thread |
| Setup | Node 26.7.0 on a Ryzen AI 9 HX PRO 370. Median time to first token with the same Whistle weights and five-beam search. |
| Method | Run speech recognition across four WebAssembly threads with relaxed SIMD. |
| Trade-offs | The single-thread build takes 36.3 ms. On the seven-domain test, word error rises from 18.83% to 18.96%. |

[Repo](https://github.com/chuanqisun/warp-stt) · [Benchmark table, median TTFT](https://github.com/chuanqisun/warp-stt/blob/c146aa55453c7d89af10c7c3fedb2a894d9d4373/README.md#L130-L159) · [Speech recognition](../topics.md#t-asr) · [↑ Index](#overview)

<a id="p-warp-tts"></a>

## Warp TTS

[chuanqisun/warp-tts](https://github.com/chuanqisun/warp-tts) · 2026-12-29 · updated 2026-12-31

| Metric | Benchmark |
|:---|:---|
| First output | Emit the first audio chunk of a short English phrase |
| Time | 43.41 ms → [**0.64 ms**](https://github.com/chuanqisun/warp-tts/blob/bd12d893f28ecc2d83911bc73525027ec2b8c43c/README.md#L121-L133) |
| Baseline | kanti-tts 1.0.0, scalar WebAssembly |
| Setup | Median time to first audio, single-threaded Node 26.7.0 on a Ryzen AI 9 HX PRO 370. Both engines synthesize at 24 kHz. |
| Method | Unroll the synthesis kernels with relaxed SIMD and emit audio in small chunks. |
| Trade-offs | This excludes playback and the rest of the sentence. The authors report matching output checksums for 50 sentences. |

[Repo](https://github.com/chuanqisun/warp-tts) · [Benchmark table, median TTFA](https://github.com/chuanqisun/warp-tts/blob/bd12d893f28ecc2d83911bc73525027ec2b8c43c/README.md#L121-L133) · [Speech synthesis](../topics.md#t-tts) · [↑ Index](#overview)

<a id="p-43749"></a>

## PACT-TTS

[PACT-TTS: Learning to Coordinate Parallel Decisions for One-Pass Speech Synthesis](https://arxiv.org/abs/2612.43749v1) · 2026-12-27

| Metric | Benchmark |
|:---|:---|
| Full task | Synthesize a complete long-form English passage |
| Time | 6.83 s → [**630 ms**](https://arxiv.org/html/2612.43749v1#S4.T1) |
| Baseline | Piper |
| Setup | One A100, geometric mean of the medians on long LibriTTS and Gutenberg passages |
| Method | Word boundaries give audio frames and codebooks a shared timeline for parallel synthesis. Training can focus locally on mispronounced words. |
| Trade-offs | Mean word error rate across four benchmarks fell from 1.76% to 1.47%. FastSpeech 2 Conformer took 830 ms on long passages. This timing ends at full audio completion. |

[Paper](https://arxiv.org/abs/2612.43749v1) · [Table 1, Appendix B](https://arxiv.org/html/2612.43749v1#S4.T1) · [Speech synthesis](../topics.md#t-tts) · [↑ Index](#overview)

<a id="p-12517"></a>

## Sophon-Realtime v2

[Speak Early, Commit Late: An Anchor-Producer Architecture for Thinking While Speaking in a Full-Duplex Voice Model](https://arxiv.org/abs/2612.12517v1) · 2026-12-08

| Metric | Benchmark |
|:---|:---|
| First output | Start speaking after the user finishes |
| Time | 5.58 s → [**1.22 s**](https://arxiv.org/html/2612.12517v1#S8.T6) |
| Baseline | Think before speaking |
| Setup | Same weights and GPU, 1,000 Big Bench Audio questions, character streaming, median |
| Method | Speech, turn detection and private reasoning run concurrently. The assistant limits its claims until it has a reliable answer. |
| Trade-offs | Spoken accuracy moved from 98.1% to 97.6%. Time to state the actual answer increased from 5.6 to 12.5 s. |
| Comparison | Only the onset of speech is timed. |

[Paper](https://arxiv.org/abs/2612.12517v1) · [Repo](https://github.com/adventists-ai/sophon-realtime) · [Table 6](https://arxiv.org/html/2612.12517v1#S8.T6) · [Real-time voice interaction](../topics.md#t-voice) · [↑ Index](#overview)

<a id="p-08475"></a>

## Spero-1

[Spero-1: An open-weight English text-to-speech system with zero-MOS post-training, defect-gated synthesis, and lossless Triton serving](https://arxiv.org/abs/2612.08475v1) · 2026-12-05

| Metric | Benchmark |
|:---|:---|
| First output | Deliver the first packet of synthesized English |
| Time | 2.044 s → [**318 ms**](https://arxiv.org/html/2612.08475v1#S10.T12) |
| Baseline | Return the complete file after synthesis |
| Setup | Mac client to public API, spero-f1, client-side median |
| Method | Causal synthesis sends two frames first and grows packet size as playback progresses. |
| Trade-offs | Public-network p90 reached 431 ms. In a separate streaming test the female voice met the word error threshold and the male voice missed it. Full utterance time is separate. |

[Paper](https://arxiv.org/abs/2612.08475v1) · [Repo](https://github.com/0daycloud/spero-1) · [Table 12, Figure 14](https://arxiv.org/html/2612.08475v1#S10.T12) · [Speech synthesis](../topics.md#t-tts) · [↑ Index](#overview)

<a id="p-07804"></a>

## VoXtream3

[VoXtream3: Efficient Streaming Multilingual TTS](https://arxiv.org/abs/2612.07804v1) · 2026-12-04

| Metric | Benchmark |
|:---|:---|
| First output | Start synthesized speech from the first word |
| Time | 74 ms → [**20 ms**](https://arxiv.org/html/2612.07804v1#S4.T10) |
| Baseline | VoXtream2 |
| Setup | RTX 3090, BF16, streaming input and output |
| Method | Four decoding steps handle 32 audio codebooks by predicting the other 28 together from a continuous representation. |
| Trade-offs | Real-time factor fell from 0.256 to 0.091. INT8 on one M4 CPU core took 204 ms to the first output packet under a different input protocol. |

[Paper](https://arxiv.org/abs/2612.07804v1) · [Repo](https://github.com/herimor/voxtream) · [Table 10, §4.3](https://arxiv.org/html/2612.07804v1#S4.T10) · [Speech synthesis](../topics.md#t-tts) · [↑ Index](#overview)

<a id="p-28911"></a>

## Project Alicization

[Project Alicization Technical Report: Building ALICE, a Modular Full-Duplex AI Companion with Long-Term Memory and Expressive Speech](https://arxiv.org/abs/2612.28911v1) · 2026-12-17

| Metric | Benchmark |
|:---|:---|
| Stage | Synthesize the first English audio chunk |
| Time | 2.562 s → [**72.9 ms**](https://arxiv.org/html/2612.28911v1#A5.SS0.SSS0.Px3.p1.1) |
| Baseline | Reference audio loaded on demand |
| Setup | B300, first English turn, reference audio set in advance |
| Method | Loading known voice references at startup removes conditioning work from the first request. |
| Trade-offs | Preparation now occurs at startup. A new voice may miss this benefit. Recognition and response generation add time to the conversation. |

[Paper](https://arxiv.org/abs/2612.28911v1) · [Appendix E, Table E.1](https://arxiv.org/html/2612.28911v1#A5.SS0.SSS0.Px3.p1.1) · [Speech synthesis](../topics.md#t-tts) · [↑ Index](#overview)

<a id="p-20795"></a>

## Hojo-TTS-Light V2

[Hojo-TTS-Light V2 Technical Report](https://arxiv.org/abs/2612.20795v1) · 2026-12-13

| Metric | Benchmark |
|:---|:---|
| First output | Stream a first playable clip from zero-shot TTS |
| Time | 628.2 ms → [**11.9 ms**](https://arxiv.org/html/2612.20795v1#S3.T5) |
| Baseline | F5-TTS |
| Setup | RTX 4090, Seed-TTS, one function evaluation, mean time to first audio |
| Method | The model predicts continuous speech latents and distills the diffusion head to a single evaluation. |
| Trade-offs | The p95 was 12.3 ms and real-time factor 0.032. The CPU mean was 105.1 ms. This measures the onset of playable audio. |

[Paper](https://arxiv.org/abs/2612.20795v1) · [Repo](https://github.com/HojoAI/Hojo-TTS-Light-V2) · [Table 5, §3](https://arxiv.org/html/2612.20795v1#S3.T5) · [Speech synthesis](../topics.md#t-tts) · [↑ Index](#overview)

<a id="p-cohere-metal"></a>

## cohere-metal

[BradleyFarquharson/cohere-metal](https://github.com/BradleyFarquharson/cohere-metal) · 2026-12-08

| Metric | Benchmark |
|:---|:---|
| Full task | Transcribe an English audio clip on a Mac |
| Time | 92.3 ms → [**16.1 ms**](https://github.com/BradleyFarquharson/cohere-metal/blob/f48edd5f476d1e65d2cb652f2f1a6458dce51aec/README.md#L9-L29) |
| Baseline | Cohere PyTorch MPS BF16 |
| Setup | M5 Pro 24 GB, 2,620 LibriSpeech test-clean clips, median per clip |
| Method | Handwritten Metal kernels and a 4-bit decoder transcribe in-memory audio with a median duration of 5.8 s. |
| Trade-offs | Word error rate moved from 1.78% to 1.77%. The p95 was 34 ms. The two implementations produced different text for 155 clips. |

[Repo](https://github.com/BradleyFarquharson/cohere-metal) · [Results](https://github.com/BradleyFarquharson/cohere-metal/blob/f48edd5f476d1e65d2cb652f2f1a6458dce51aec/README.md#L9-L29) · [Speech recognition](../topics.md#t-asr) · [↑ Index](#overview)

<a id="p-05293"></a>

## Listen, Then Resynthesize

[Listen, Then Resynthesize: Streaming Target Speaker Extraction with Target-Aware Semantic Conditioning](https://arxiv.org/abs/2612.05293v1) · 2026-12-03

| Metric | Benchmark |
|:---|:---|
| First output | Return the first playable packet of an isolated voice |
| Time | [**208 ms**](https://arxiv.org/html/2612.05293v1#S3.SS6.p2.1) |
| Baseline | LauraTSE streaming with a four-second input buffer |
| Setup | One A800, batch size one. The mean includes an 80 ms input chunk and 128 ms of processing. |
| Method | Recognize the enrolled speaker in short chunks and condition a streaming speech codec on that transcript and its features. |
| Trade-offs | Smaller buffers leave less context for intelligibility. The comparison system uses a different chunk size. |

[Paper](https://arxiv.org/abs/2612.05293v1) · [Repo](https://github.com/AmphionTeam/Listen-Then-Resynthesize) · [§3.6, Figure 2](https://arxiv.org/html/2612.05293v1#S3.SS6.p2.1) · [Real-time voice interaction](../topics.md#t-voice) · [↑ Index](#overview)

<a id="p-42954"></a>

## StreamFlowTSE

[StreamFlowTSE: Flow-Based Streaming Target Speaker Extraction with Role-Aware History Conditioning](https://arxiv.org/abs/2612.42954v1) · 2026-12-26

| Metric | Benchmark |
|:---|:---|
| First output | Deliver the first audio from a streaming speaker extractor |
| Time | 240.6 ms → [**79.3 ms**](https://arxiv.org/html/2612.42954v1#as1_S8.T10) |
| Baseline | Listen, Then Resynthesize with 160 ms chunks |
| Setup | RTX 5090, 50-mixture timing protocol. StreamFlowTSE uses two Euler steps on 64 ms chunks. |
| Method | Refine the buffered mixture directly and track which speaker appeared in earlier outputs. |
| Trade-offs | The fastest presets use different buffers. On clean Libri2Mix, moving from 512 ms to 64 ms chunks raises word error from 3.95% to 4.92%. |

[Paper](https://arxiv.org/abs/2612.42954v1) · [Table S-X and accompanying text](https://arxiv.org/html/2612.42954v1#as1_S8.T10) · [Real-time voice interaction](../topics.md#t-voice) · [↑ Index](#overview)

<a id="p-14970"></a>

## L3Voice

[Mid-Layer Speech Alignment: From 2.4-Second Closed-Form Ridge to Local Full-Duplex Tool-Using Voice Agents](https://arxiv.org/abs/2612.14970v1) · 2026-12-09

| Metric | Benchmark |
|:---|:---|
| Stage | Fit a speech adapter to a frozen language model |
| Time | 13.96 s → [**2.42 s**](https://arxiv.org/html/2612.14970v1#S5.T3) |
| Baseline | Linear projector trained for 30 epochs at layer 3 |
| Setup | 3,480 cached Whisper-turbo examples, Qwen3.5-4B, 3.3M parameters at layer 3. The authors report a laptop for the ridge solve. |
| Method | Fit a ridge regression directly to a middle layer of the language model. |
| Trade-offs | Feature extraction and optional distillation sit outside the fit. QA accuracy rose from 73.3% to 76.7%, while word F1 fell from 66.4 to 63.7. |

[Paper](https://arxiv.org/abs/2612.14970v1) · [Repo](https://github.com/aswincsekar/l3-voice) · [Table 3, layer 3 linear models](https://arxiv.org/html/2612.14970v1#S5.T3) · [Real-time voice interaction](../topics.md#t-voice) · [↑ Index](#overview)
