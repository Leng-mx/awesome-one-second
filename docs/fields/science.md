[Awesome One Second](../../README.md) / [All categories](../../README.md#fields) / Scientific Computing

<a id="overview"></a>

# Scientific Computing

Physical simulation, inverse problems and forecasting.

**10 projects** · [Filter in explorer](https://leng-mx.github.io/awesome-one-second/#field=science) · [Timing definitions](../method.md#clock)

[STATE](#p-48897) · [AmoRET](#p-06445) · [Physics Dogma](#p-23728) · [NG-RC](#p-07658) · [Survey-Anchored World Model](#p-33459) · [DABS](#p-22657) · [Hurricane Flood Emulator](#p-23256) · [RF Field Surrogate](#p-14447) · [cuDSS × Chrono](#p-13770) · [Fit2Mix](#p-04974)

<a id="p-48897"></a>

## STATE

[Swift Tsunami Arrival Time Estimation (STATE)](https://arxiv.org/abs/2612.48897v1) · 2026-12-30

| Metric | Benchmark |
|:---|:---|
| Full task | Estimate tsunami arrival times at 14 sites in the Banda Arc |
| Time | 148.36 s → [**580 ms**](https://arxiv.org/html/2612.48897v1#S4.T2) |
| Baseline | GeoClaw, 24 cores |
| Setup | Mean wall time for one scenario. STATE ran on an entry-level laptop and GeoClaw on a supercomputer. |
| Method | Find a least-time path over a grid of ocean depths and integrate travel time along a smoothed curve. |
| Trade-offs | The path model omits the full wave dynamics. In a separate South Java test, mean absolute arrival-time error was 9.6 minutes. |

[Paper](https://arxiv.org/abs/2612.48897v1) · [Table 2, wall time and §4.4](https://arxiv.org/html/2612.48897v1#S4.T2) · [Numerical and physical simulation](../topics.md#t-sim) · [↑ Index](#overview)

<a id="p-06445"></a>

## AmoRET

[AmoRET: Amortised Multi-Target Retrievals of hot Jupiters with Simulation-Based Inference](https://arxiv.org/abs/2612.06445v1) · 2026-12-03

| Metric | Benchmark |
|:---|:---|
| Full task | Infer a hot Jupiter’s atmosphere from a spectrum |
| Time | ≈ 30 min → [**50 ms**](https://arxiv.org/html/2612.06445v1#S3.SS3.SSS3.p3.1) |
| Baseline | Nested sampling, roughly 30 min |
| Setup | One V100, same hardware per spectrum, 45 min for prior simulation and training |
| Method | A posterior estimator trained on synthetic spectra amortizes repeated simulations across new planets. |
| Trade-offs | The reported marginals agree with sampling. Weak signals still leave some parameters unconstrained. New instruments and priors require validation. |

[Paper](https://arxiv.org/abs/2612.06445v1) · [§3.3.3, §4.1](https://arxiv.org/html/2612.06445v1#S3.SS3.SSS3.p3.1) · [Planetary and spectral retrieval](../topics.md#t-astro) · [↑ Index](#overview)

<a id="p-23728"></a>

## Physics Dogma

[Physics Dogma: Fast and High-Fidelity Multiphysics Simulation for Robotic Applications](https://arxiv.org/abs/2612.23728v1) · 2026-12-15

| Metric | Benchmark |
|:---|:---|
| Full task | Simulate a grasp and drop with five impacts |
| Time | 190.82 s → [**2.915 s**](https://arxiv.org/html/2612.23728v1#Sx1.SS7.SSS0.Px2.p1.1) |
| Baseline | Full-coordinate model |
| Setup | 4.96 s of simulated time, 496 control frames, separate appendix measurement |
| Method | A deformation basis learned from impact snapshots reduces the system from 27,783 coordinates to 46. |
| Trade-offs | The impact-trained basis overestimates initial squeeze stiffness by about 3.5×. Grip-force studies would need compression examples as well. |

[Paper](https://arxiv.org/abs/2612.23728v1) · [Appendix G, §4.1](https://arxiv.org/html/2612.23728v1#Sx1.SS7.SSS0.Px2.p1.1) · [Numerical and physical simulation](../topics.md#t-sim) · [↑ Index](#overview)

<a id="p-07658"></a>

## NG-RC

[Fast and accessible day-ahead electricity price forecasting with next-generation reservoir computing](https://arxiv.org/abs/2612.07658v1) · 2026-12-04

| Metric | Benchmark |
|:---|:---|
| Full task | Retrain a day-ahead electricity price forecaster |
| Time | 86.33 s → [**720 ms**](https://arxiv.org/html/2612.07658v1#Sx2.T2) |
| Baseline | LEAR |
| Setup | Single CPU node, hourly German-Luxembourg market data, mean of ten independent builds and fits |
| Method | Lagged observations form features for a linear readout trained with ridge regression, avoiding iterative fitting. |
| Trade-offs | Held-out year MAE fell from 17.94 to 17.32 EUR/MWh. The timing is for the linear model. The more accurate ensemble took 11.26 s. |

[Paper](https://arxiv.org/abs/2612.07658v1) · [Table 2, training time](https://arxiv.org/html/2612.07658v1#Sx2.T2) · [Time series forecasting](../topics.md#t-forecast) · [↑ Index](#overview)

<a id="p-33459"></a>

## Survey-Anchored World Model

[An autoregressive latent world model for forecasting three-dimensional CO2 storage states between monitoring surveys](https://arxiv.org/abs/2612.33459v1) · 2026-12-20

| Metric | Benchmark |
|:---|:---|
| Full task | Predict four years of subsurface CO₂ storage |
| Time | [**700 ms**](https://arxiv.org/html/2612.33459v1#S3.SS4.p1.1) |
| Baseline | OPM Flow full-cycle simulation, 2.1–6.6 hours over a longer horizon |
| Setup | RTX 2080 Ti, 1.3 GB peak, encoding, four updates, full-grid decoding and refinement, excluding disk I/O |
| Method | The model compresses horizontal state while preserving vertical strata. Each update restores fine detail from the survey state. |
| Trade-offs | The baseline spans 14.25 years, precluding a matched speedup. Training uses 47 simulations. Repeated scenarios can reuse the trained model. |
| Comparison | Forecast horizons differ. |

[Paper](https://arxiv.org/abs/2612.33459v1) · [§§3.4 and 5](https://arxiv.org/html/2612.33459v1#S3.SS4.p1.1) · [Numerical and physical simulation](../topics.md#t-sim) · [↑ Index](#overview)

<a id="p-22657"></a>

## DABS

[Multi-Agent Differentiable Simulators](https://arxiv.org/abs/2612.22657v1) · 2026-12-14

| Metric | Benchmark |
|:---|:---|
| Full task | Simulate 88 quarters of the French economy |
| Time | 39.84 s → [**228 ms**](https://arxiv.org/html/2612.22657v1#S5.T4) |
| Baseline | Wiese et al. single-core model, median |
| Setup | 38,219 agents, same server, H200 versus one Xeon Platinum 8558 core |
| Method | A differentiable JAX simulator batches state updates for firms, households and banks while enforcing accounting constraints. |
| Trade-offs | Single-core DABS took 1.072 s. This measures one simulation. Full calibration involves repeated iterations from multiple starting points. |
| Comparison | CPU versus GPU. |

[Paper](https://arxiv.org/abs/2612.22657v1) · [Table 4, §5.1](https://arxiv.org/html/2612.22657v1#S5.T4) · [Numerical and physical simulation](../topics.md#t-sim) · [↑ Index](#overview)

<a id="p-23256"></a>

## Hurricane Flood Emulator

[Deep learning for community-scale emulation of hurricane-driven coastal flooding with generalized stratified sampling](https://arxiv.org/abs/2612.23256v1) · 2026-12-01

| Metric | Benchmark |
|:---|:---|
| Amortized | Predict 109 neighborhood flood maps per hurricane |
| Time | ≈ 7 h → [**170 ms**](https://arxiv.org/html/2612.23256v1#S4.SS5.SSS1.p4.1) |
| Baseline | Regional hydrodynamics simulation, roughly 7 hours |
| Setup | RTX 5090, loaded model, batch of 20 storms, includes preparation, decoding and transfer |
| Method | The model encodes water levels, predicts recurrently and decodes neighborhood maps over an 18-hour horizon. |
| Trade-offs | Local peak correlation on unseen storms reached 0.9935. Training took 9.5 hours. The reference covers a larger area. Single-request latency is unknown. |
| Comparison | Per-storm batch average with different spatial coverage. |

[Paper](https://arxiv.org/abs/2612.23256v1) · [§§4.5 and 5](https://arxiv.org/html/2612.23256v1#S4.SS5.SSS1.p4.1) · [Flood and hydrology simulation](../topics.md#t-flood) · [↑ Index](#overview)

<a id="p-14447"></a>

## RF Field Surrogate

[CNN-Based Surrogate Prediction of MRI RF Field Maps from RF Coil Configuration Parameters: A Feasibility Study](https://arxiv.org/abs/2612.14447v1) · 2026-12-09

| Metric | Benchmark |
|:---|:---|
| Full task | Predict the 3D field of an MRI RF coil |
| Time | 20–30 min → [**3.17 s**](https://arxiv.org/pdf/2612.14447v1#page=12) |
| Baseline | CST full-wave simulation, about 20–30 min |
| Setup | Same workstation, RTX 3070 listed, mean over 20 single-coil configurations |
| Method | A conditional 3D U-Net learns from simulated coil parameters and spatial coordinates to predict fields for new configurations. |
| Trade-offs | Whole-volume RMSE was 0.0955 across 500 test cases. The model underestimated high-field regions with two coils, limiting screening outside the trained conditions. |
| Comparison | The numeric baseline uses the lower end of the range. |

[Paper](https://arxiv.org/abs/2612.14447v1) · [PDF p. 12, §3.3](https://arxiv.org/pdf/2612.14447v1#page=12) · [Numerical and physical simulation](../topics.md#t-sim) · [↑ Index](#overview)

<a id="p-13770"></a>

## cuDSS × Chrono

[GPU-Accelerated Linear Solvers for Implicit Multibody Dynamics](https://arxiv.org/abs/2612.13770v1) · 2026-12-03

| Metric | Benchmark |
|:---|:---|
| Stage | Solve a Newton system for a flexible shell |
| Time | 2.46 s → [**972.9 ms**](https://arxiv.org/html/2612.13770v1#S3.T1) |
| Baseline | CPU Pardiso |
| Setup | Threadripper PRO 7975WX and RTX PRO 6000 Max-Q, 200 × 200 grid, median cold solve |
| Method | GPU analysis, factorization and back substitution solve a sparse system of dimension 485,817. Later steps can reuse the structural analysis. |
| Trade-offs | A first solve takes just under a second. A ten-step simulation at the same resolution still takes 42 s with a single analysis. |
| Comparison | GPU versus CPU. |

[Paper](https://arxiv.org/abs/2612.13770v1) · [Repo](https://github.com/uwsbel/GPU-Linear-Systems) · [Tables 1 and 2](https://arxiv.org/html/2612.13770v1#S3.T1) · [Numerical and physical simulation](../topics.md#t-sim) · [↑ Index](#overview)

<a id="p-04974"></a>

## Fit2Mix

[Fit2Mix: Zero-Shot Time Series Forecasting with 2k Parameters](https://arxiv.org/abs/2612.04974v1) · 2026-12-03

| Metric | Benchmark |
|:---|:---|
| Full task | Forecast an unseen time series |
| Time | 2.2336 s → [**66.8 ms**](https://arxiv.org/html/2612.04974v1#S6.SS3.p1.1) |
| Baseline | TimesFM 2.5 |
| Setup | Single CPU thread, one series per request, including on-demand fitting and three-origin backtesting |
| Method | After fitting local seasonality and residuals, a readout with 2,430 shared parameters combines predictions by reliability. |
| Trade-offs | Peak resident memory was 57.2 MiB. Chronos-2-small took 153.5 ms in the same table. Several baselines run faster on GPU. |

[Paper](https://arxiv.org/abs/2612.04974v1) · [Repo](https://github.com/Oryxo/Fit2Mix) · [§6.3, Appendix Table 9](https://arxiv.org/html/2612.04974v1#S6.SS3.p1.1) · [Time series forecasting](../topics.md#t-forecast) · [↑ Index](#overview)
