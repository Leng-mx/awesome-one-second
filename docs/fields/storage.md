[Awesome One Second](../../README.md) / [All categories](../../README.md#fields) / File Systems & Storage

<a id="overview"></a>

# File Systems & Storage

Directory operations, file I/O and checkpoint storage.

**2 projects** · [Filter in explorer](https://leng-mx.github.io/awesome-one-second/#field=storage) · [Timing definitions](../method.md#clock)

[blsd](#p-blsd) · [TachyonVM](#p-tachyonvm)

<a id="p-blsd"></a>

## blsd

[stolinski/blsd](https://github.com/stolinski/blsd) · 2026-12-28

| Metric | Benchmark |
|:---|:---|
| Full task | List 100,000 files in long format and pipe the output |
| Time | 5.35453 s → [**746.56 ms**](https://github.com/stolinski/blsd/blob/74ac3e258143ca48e1bbe8d625f668f3d75c143d/BENCHMARKS.md#L21-L35) |
| Baseline | lsd 1.2.0 |
| Setup | Apple M1 Max, macOS and APFS. Median of three to five runs after one warmup, including process startup. The directory contains empty files. |
| Method | Read only the metadata needed for the selected columns, sort compact indices and stream formatted entries. |
| Trade-offs | The output goes to a pipe. Apple’s built-in ls takes 877.86 ms here. Cold caches and network volumes were untested. |

[Repo](https://github.com/stolinski/blsd) · [Runtime table, 100k files with -la](https://github.com/stolinski/blsd/blob/74ac3e258143ca48e1bbe8d625f668f3d75c143d/BENCHMARKS.md#L21-L35) · [Directory listing](../topics.md#t-listing) · [↑ Index](#overview)

<a id="p-tachyonvm"></a>

## TachyonVM

[ashleyrudland/TachyonVM](https://github.com/ashleyrudland/TachyonVM) · 2026-12-28 · updated 2026-12-29

| Metric | Benchmark |
|:---|:---|
| Full task | Write a full snapshot of a paused Linux microVM |
| Time | 339.353 ms → [**20.844 ms**](https://github.com/ashleyrudland/TachyonVM/blob/1bf9df69ce3115e86217916b4a3a0d01c780cd21/results/linux/http-release.md#L5-L16) |
| Baseline | Firecracker 1.19.0 |
| Setup | 95th percentile over 60 fresh saves per monitor on the same x86-64 KVM host. One virtual CPU, 512 MiB of guest memory, tmpfs storage. |
| Method | Identify zero pages and regular memory patterns and store them in a compact checkpoint format. |
| Trade-offs | The guest is idle and already paused. Saving to a memory-backed file excludes durable disk latency and restart time. |

[Repo](https://github.com/ashleyrudland/TachyonVM) · [Idle snapshots, fresh full snapshot p95](https://github.com/ashleyrudland/TachyonVM/blob/1bf9df69ce3115e86217916b4a3a0d01c780cd21/results/linux/http-release.md#L5-L16) · [MicroVM snapshots](../topics.md#t-checkpoints) · [↑ Index](#overview)
