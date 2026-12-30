[Awesome One Second](../../README.md) / [All categories](../../README.md#fields) / Networking

<a id="overview"></a>

# Networking

Network routing, wireless coverage and low-latency handover.

**3 projects** · [Filter in explorer](https://leng-mx.github.io/awesome-one-second/#field=networks) · [Timing definitions](../method.md#clock)

[ICC-AIRMap-CA](#p-02118) · [B-LEgato](#p-13668) · [Aqua](#p-16756)

<a id="p-02118"></a>

## ICC-AIRMap-CA

[In-Context Calibration of AI-Generated Radio Maps from Sparse Measurements](https://arxiv.org/abs/2612.02118v1) · 2026-12-01

| Metric | Benchmark |
|:---|:---|
| Full task | Calibrate a radio map from 128 measurements |
| Time | 1.1975 s → [**56.6 ms**](https://arxiv.org/html/2612.02118v1#S5.T2) |
| Baseline | ICC-AIRMap-GP |
| Setup | 200 × 200 grid, map generation, adaptation and uncertainty estimation, device unspecified |
| Method | Tuning twelve parameters followed by one cross-attention pass replaces per-deployment Gaussian process fitting. |
| Trade-offs | Extrapolation errors improved in six of eight frequency bands. Gaussian processes often gave better interpolation close to sensors. |

[Paper](https://arxiv.org/abs/2612.02118v1) · [Tables II and III](https://arxiv.org/html/2612.02118v1#S5.T2) · [Wireless communication and networking](../topics.md#t-wireless) · [↑ Index](#overview)

<a id="p-13668"></a>

## B-LEgato

[B-LEgato: Seamless Handover for Wide-Area Auracast](https://arxiv.org/abs/2612.13668v1) · 2026-12-08

| Metric | Benchmark |
|:---|:---|
| Full task | Switch Bluetooth broadcast sources while walking |
| Time | 1 s → [**10 ms**](https://arxiv.org/html/2612.13668v1#A5.T4) |
| Baseline | Disconnect and rescan |
| Setup | nRF54L15 broadcast system, ten walks, median inter-frame gap at handover |
| Method | Synchronized stations announce neighboring channels. The receiver evaluates candidates early and changes channels at a slot boundary. |
| Trade-offs | Of 74 handovers, 91% lost no frames and the longest gap was 30 ms. The rescan group had 79 handovers with a p90 of 3.44 s. |

[Paper](https://arxiv.org/abs/2612.13668v1) · [Supplementary Table 4, §5](https://arxiv.org/html/2612.13668v1#A5.T4) · [Wireless communication and networking](../topics.md#t-wireless) · [↑ Index](#overview)

<a id="p-16756"></a>

## Aqua

[Aqua: A Linear-Time Fast Reroute Framework for Satellite Networks](https://arxiv.org/abs/2612.16756v1) · 2026-12-10

| Metric | Benchmark |
|:---|:---|
| Full task | Reroute a path in a 1,600-satellite network |
| Time | 168.398 ms → [**1.695 ms**](https://arxiv.org/html/2612.16756v1#S5.T5) |
| Baseline | Dijkstra shortest path |
| Setup | Starlink-b simulation, one Ryzen 9 7940HX thread, Windows 11, Python 3.12, mean across source–destination pairs and four link failure rates |
| Method | Satellite phase information gives a precomputed routing cost table. Stored predecessors reconstruct the recovery path. |
| Trade-offs | Precomputation averaged 14.5 ms per satellite. On Starlink-b at 5% link failure, mean relative path error reached 13.70% against Dijkstra. These are simulated paths. |

[Paper](https://arxiv.org/abs/2612.16756v1) · [Tables II–VI](https://arxiv.org/html/2612.16756v1#S5.T5) · [Satellite networking and communications](../topics.md#t-satcom) · [↑ Index](#overview)
