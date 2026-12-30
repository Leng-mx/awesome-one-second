[Awesome One Second](../../README.md) / [All categories](../../README.md#fields) / Developer Tools

<a id="overview"></a>

# Developer Tools

Compilation, builds, code repair and diagnostics.

**6 projects** · [Filter in explorer](https://leng-mx.github.io/awesome-one-second/#field=dev) · [Timing definitions](../method.md#clock)

[gpucc](#p-gpucc) · [Gouri](#p-gouri) · [fastsh](#p-fastsh) · [Remask to Repair](#p-26721) · [Deckard FFmpeg](#p-deckard) · [Superlog Photon](#p-04258)

<a id="p-gpucc"></a>

## gpucc

[kklemon/gpucc](https://github.com/kklemon/gpucc) · 2026-12-25

| Metric | Benchmark |
|:---|:---|
| Full task | Compile SQLite 3.47 from C to an object file |
| Time | ≈ 3.8 s → [**≈ 60 ms**](https://github.com/kklemon/gpucc/blob/15c7fcf6ddff818b627531815f4acb3fce88c94c/README.md#L26-L37) |
| Baseline | GCC -O0 |
| Setup | Resident RTX 3090 compiler versus 31 EPYC 7H12 vCPUs, roughly 294,000 lines |
| Method | GPU kernels handle preprocessing, parsing, register allocation and object generation. The host moves data. |
| Trade-offs | Both times are approximate. The author reports byte-identical SQL test output. Initial CUDA startup and runtime performance of the binary are separate. |
| Comparison | GPU versus CPU. |

[Repo](https://github.com/kklemon/gpucc) · [What It Compiles](https://github.com/kklemon/gpucc/blob/15c7fcf6ddff818b627531815f4acb3fce88c94c/README.md#L26-L37) · [Compilers and build systems](../topics.md#t-compile) · [↑ Index](#overview)

<a id="p-gouri"></a>

## Gouri

[choism4/gouri](https://github.com/choism4/gouri) · 2026-12-06

| Metric | Benchmark |
|:---|:---|
| Full task | Rebuild OpenPencil after a one-line change |
| Time | 3.32 s → [**540 ms**](https://github.com/choism4/gouri/blob/5d91e970c6f0a42b2e5b0d236069a75df58c14a7/README.md#L57-L70) |
| Baseline | Rust Tauri v2 |
| Setup | 12-core Apple M4 Pro, macOS, 57 native commands ported |
| Method | A Go shell calls the system WebView directly and reuses a shared build cache to narrow recompilation. |
| Trade-offs | The frontend stayed unchanged. A fresh debug build still takes 4.20 s. Incremental gains depend on the change and cache state. |
| Comparison | The native application shell was ported. |

[Repo](https://github.com/choism4/gouri) · [OpenPencil incremental build](https://github.com/choism4/gouri/blob/5d91e970c6f0a42b2e5b0d236069a75df58c14a7/README.md#L57-L70) · [Compilers and build systems](../topics.md#t-compile) · [↑ Index](#overview)

<a id="p-fastsh"></a>

## fastsh

[QwinkleTee/fastsh](https://github.com/QwinkleTee/fastsh) · 2026-12-06

| Metric | Benchmark |
|:---|:---|
| Stage | Run 22 repository and log checks for a coding agent |
| Time | 25.2 s → [**750 ms**](https://github.com/QwinkleTee/fastsh/blob/a7e48b6962de662028d938dd613a7c57643caae6/README.md#L49-L57) |
| Baseline | Default Claude Code CLI tool execution |
| Setup | Windows 11, 22 checks in one author-recorded CLI run |
| Method | A resident Rust process batches commands, shares file traversal and closes child-process pipes promptly. |
| Trade-offs | All 22 checks passed. Calls fell from 11 to 2. The full interaction fell from 39.1 to 21.3 s and includes model scheduling. |
| Comparison | Single recorded run of the tool stage. |

[Repo](https://github.com/QwinkleTee/fastsh) · [22-check comparison](https://github.com/QwinkleTee/fastsh/blob/a7e48b6962de662028d938dd613a7c57643caae6/README.md#L49-L57) · [Code generation and repair](../topics.md#t-coding) · [↑ Index](#overview)

<a id="p-26721"></a>

## Remask to Repair

[Remask to Repair: Efficient Test-Gated Edit-First Code Repair for Diffusion and Autoregressive Models](https://arxiv.org/abs/2612.26721v1) · 2026-12-16

| Metric | Benchmark |
|:---|:---|
| Full task | Repair a faulty function and run visible tests |
| Time | 2.8 s → [**2.1 s**](https://arxiv.org/html/2612.26721v1#S4.T7) |
| Baseline | Dream-Coder-7B rewrite with tests |
| Setup | One A100, HumanEvalFix, single example including visible test execution |
| Method | Localized masking and repair run first. Test results determine whether a full rewrite is needed. |
| Trade-offs | Dream-Coder repair rate rose from 75.0% to 82.3%. With Qwen2.5-Coder-7B the time fell from 14.9 to 5.7 s at a 93.9% repair rate. |

[Paper](https://arxiv.org/abs/2612.26721v1) · [Repo](https://github.com/TalOved1/RtR) · [Table 7](https://arxiv.org/html/2612.26721v1#S4.T7) · [Code generation and repair](../topics.md#t-coding) · [↑ Index](#overview)

<a id="p-deckard"></a>

## Deckard FFmpeg

[timsoret/deckard-ffmpeg](https://github.com/timsoret/deckard-ffmpeg) · 2026-12-13

| Metric | Benchmark |
|:---|:---|
| Stage | Seek to 20 seconds in an unindexed 4K video |
| Time | 11.94 ms → [**0.17 ms**](https://github.com/timsoret/deckard-ffmpeg/blob/df646f7cc5a140c2ff6a4c798a4ec7f6f27aead3/README.md#L90-L96) |
| Baseline | Upstream FFmpeg |
| Setup | Xeon 6975P-C, 4K60 HEVC MKV, one av_seek_frame call |
| Method | Binary search over Matroska cluster boundaries avoids parsing packets from the beginning. |
| Trade-offs | Both methods reached PTS 20000. This covers the seek call, excluding first-frame decoding and video export. |

[Repo](https://github.com/timsoret/deckard-ffmpeg) · [MKV seek benchmark](https://github.com/timsoret/deckard-ffmpeg/blob/df646f7cc5a140c2ff6a4c798a4ec7f6f27aead3/README.md#L90-L96) · [Video coding and delivery](../topics.md#t-video) · [↑ Index](#overview)

<a id="p-04258"></a>

## Superlog Photon

[Superlog Photon 1.0: Matching Frontier LLM Accuracy in Log Anomaly Detection at 65,000x Lower Latency on CPU](https://arxiv.org/abs/2612.04258v1) · 2026-12-02

| Metric | Benchmark |
|:---|:---|
| Full task | Screen a 100-line system log window |
| Time | 7.263 ms → [**84 µs**](https://arxiv.org/html/2612.04258v1#S5.SS5.p1.1) |
| Baseline | LSTM component of three-expert LogMoE |
| Setup | One CPU core, four unseen systems, mean routine masking and scoring time |
| Method | A small encoder runs only on new templates. Investigation feedback updates online window scores. |
| Trade-offs | Maximum p99 was 0.163 ms. Unseen templates add 9.2–12.3 ms of encoding plus hashing. Per-template model calls have a different unit. |
| Comparison | The baseline includes only the LSTM. |

[Paper](https://arxiv.org/abs/2612.04258v1) · [§5.5, Figure 3](https://arxiv.org/html/2612.04258v1#S5.SS5.p1.1) · [Log analysis and anomaly detection](../topics.md#t-logs) · [↑ Index](#overview)
