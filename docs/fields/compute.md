[Awesome One Second](../../README.md) / [All categories](../../README.md#fields) / Optimization

<a id="overview"></a>

# Optimization

Optimal transport, combinatorial search and feasibility.

**3 projects** · [Filter in explorer](https://leng-mx.github.io/awesome-one-second/#field=compute) · [Timing definitions](../method.md#clock)

[deblais](#p-10976) · [FrugalCube](#p-07292) · [ReCALL](#p-08659)

<a id="p-10976"></a>

## deblais

[deblais: A Network Simplex for Exact Optimal Transport in Linear Memory](https://arxiv.org/abs/2612.10976v1) · 2026-12-07

| Metric | Benchmark |
|:---|:---|
| Full task | Solve exact transport between two 100k-point sets |
| Time | 770 s → [**662 ms**](https://arxiv.org/html/2612.10976v1#S12.T3) |
| Baseline | Bonneel simplex phase |
| Setup | EPYC 9655, 16 threads, independent random 2D points, median over three instances |
| Method | A network simplex solver generates improving edges on demand and avoids storing every pairwise cost. |
| Trade-offs | The new time covers the whole solve while the baseline covers only the simplex phase. The method assumes squared Euclidean cost. |

[Paper](https://arxiv.org/abs/2612.10976v1) · [Repo](https://github.com/keckj/deblais) · [Table 3, §12](https://arxiv.org/html/2612.10976v1#S12.T3) · [Optimal transport](../topics.md#t-ot) · [↑ Index](#overview)

<a id="p-07292"></a>

## FrugalCube

[FrugalCube: Compute-Efficient Learned Search from the Rubik's Cube to CNOT Synthesis](https://arxiv.org/abs/2612.07292v1) · 2026-12-04

| Metric | Benchmark |
|:---|:---|
| Full task | Search for short solutions to a 3×3×3 cube |
| Time | 15.9 s → [**890 ms**](https://arxiv.org/html/2612.07292v1#A3.T10) |
| Baseline | CayleyPy single-network rerun on 200 cases |
| Setup | RTX A6000, 1,000 DeepCubeA puzzles, endgame table, mean solve time |
| Method | Parallel searches explore the cube and its inverse, switching to exact lookup within eight moves of the goal. |
| Trade-offs | Optimal solutions reached 84.1% over 1,000 puzzles. On the first 200 with matched hardware the rates were 84.5% versus 77.5%. A 4.5 s budget reached 92.5% across all puzzles. |
| Comparison | Only 200 baseline cases were rerun. |

[Paper](https://arxiv.org/abs/2612.07292v1) · [Repo](https://github.com/Kiyogen24/FrugalCube) · [Tables 10 and 1, §4.2](https://arxiv.org/html/2612.07292v1#A3.T10) · [Search and planning](../topics.md#t-search) · [↑ Index](#overview)

<a id="p-08659"></a>

## ReCALL

[ReCALL: Re-Certified Affine Lagrangian Lower Bounds on ACOPF Across Load Profiles](https://arxiv.org/abs/2612.08659v1) · 2026-12-05

| Metric | Benchmark |
|:---|:---|
| Stage | Screen power-flow scenarios for infeasibility |
| Time | 2.9 s → [**19.7 µs**](https://arxiv.org/html/2612.08659v1#S5.T7) |
| Baseline | Independent Clarabel solve per scenario |
| Setup | One CPU core, pegase1354, 3,000 test scenarios, two enrichment rounds |
| Method | A small set of offline solves produces half-space certificates. Screening checks whether a new load vector falls inside these regions. |
| Trade-offs | After 248 offline solves, the screen identified 250 infeasible scenarios online. All remaining cases still need a solver. |
| Comparison | Screening and full optimization return different outputs. |

[Paper](https://arxiv.org/abs/2612.08659v1) · [Repo](https://github.com/srafiei95/OPFCertify.jl) · [Table VII, §V-F](https://arxiv.org/html/2612.08659v1#S5.T7) · [Power grids and optimal power flow](../topics.md#t-grid) · [↑ Index](#overview)
