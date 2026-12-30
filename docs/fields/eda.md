[Awesome One Second](../../README.md) / [All categories](../../README.md#fields) / Electronic Design

<a id="overview"></a>

# Electronic Design

Circuit simulation, parasitic extraction and hardware design tools.

**3 projects** · [Filter in explorer](https://leng-mx.github.io/awesome-one-second/#field=eda) · [Timing definitions](../method.md#clock)

[Multiport PCB Extraction](#p-32981) · [svlang-sdk](#p-03431) · [SPX](#p-29878)

<a id="p-32981"></a>

## Multiport PCB Extraction

[A Fast Multiport Parasitic Extraction Method for Printed Circuit Boards in Power Converters](https://arxiv.org/abs/2612.32981v1) · 2026-12-20

| Metric | Benchmark |
|:---|:---|
| Full task | Extract PCB parasitics at eight frequencies |
| Time | 35.985 s → [**537 ms**](https://arxiv.org/html/2612.32981v1#S5.T2) |
| Baseline | FastHenry Arnoldi |
| Setup | TPS5430 board, DC to 100 kHz, full resistance and inductance matrices on the same shared Linux VM |
| Method | One excitation per port and a reduced basis shared across the frequency sweep avoid resolving the full system for each input. |
| Trade-offs | On TPS5430, maximum discrepancies against FastHenry were 0.37% for resistance and 1.06% for inductance. Eight of nine boards finished below 1 s. The DCDC LLC board took 6.908 s. |

[Paper](https://arxiv.org/abs/2612.32981v1) · [Tables 2 and 3](https://arxiv.org/html/2612.32981v1#S5.T2) · [Electronic design automation and circuits](../topics.md#t-electronics) · [↑ Index](#overview)

<a id="p-03431"></a>

## svlang-sdk

[svlang-sdk: A Zero-Dependency Multi-Domain Compiler SDK for Modular VLSI Frontend Verification and EDA](https://arxiv.org/abs/2612.03431v1) · 2026-12-02

| Metric | Benchmark |
|:---|:---|
| Stage | Transfer 53,005 chip design entities to Python |
| Time | 33.544 ms → [**0.899 ms**](https://arxiv.org/html/2612.03431v1#S7.T5) |
| Baseline | Python ingestion through JSON |
| Setup | arm64 macOS, Apple Clang 21, Python 3.13.5, PyArrow 21, synthetic SystemVerilog SoC, median of five runs |
| Method | The Arrow C Data Interface exposes typed entity columns to PyArrow without serializing and parsing a 6.16 MiB JSON payload. |
| Trade-offs | The clock covers entity export and Python ingestion. Parsing, elaboration and full design verification are outside the measurement. The C-only export took 0.745 ms. |

[Paper](https://arxiv.org/abs/2612.03431v1) · [Table V, §VII-C](https://arxiv.org/html/2612.03431v1#S7.T5) · [Electronic design automation and circuits](../topics.md#t-electronics) · [↑ Index](#overview)

<a id="p-29878"></a>

## SPX

[SPX: Shared-Pole Exponential Operators for GPU-Native Full-Chip Dynamic IR Drop and ECO](https://arxiv.org/abs/2612.29878v1) · 2026-12-18

| Metric | Benchmark |
|:---|:---|
| Stage | Simulate transient voltage drop on the CVA6 chip grid |
| Time | [**339 ms**](https://arxiv.org/html/2612.29878v1#S7.T2) |
| Baseline | cuDSS trapezoidal solver on the same A100 (27× the SPX time) |
| Setup | C2 CVA6, one A100-SXM4 80 GB. Median synchronized runtime for propagation, mixing and application. |
| Method | Precompute a shared set of poles for a power grid and reuse the operator across current traces. |
| Trade-offs | The C2 operator takes 152 s to build on 16 CPU cores. Host readback is excluded. Peak droop error is 6.39 µV. |

[Paper](https://arxiv.org/abs/2612.29878v1) · [Table II, C2 and §VII-E](https://arxiv.org/html/2612.29878v1#S7.T2) · [Electronic design automation and circuits](../topics.md#t-electronics) · [↑ Index](#overview)
