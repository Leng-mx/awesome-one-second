[Awesome One Second](../README.md#fields) / [Benchmark comparisons](origins.md)

# Reproduction

Run `python3 tools/lab.py` from the repository root with Python 3.10 or newer. This reads the three committed CSVs offline. The optional commands below import fresh upstream results and replace the corresponding CSV files.

<a id="span"></a>

## SpanSfM

[Benchmark commit](https://github.com/Leng-mx/SpanSfM/tree/8ededd9a184532a3354485581c2ccac3c1fc51c8/benchmarks/results) · [Scene data](../data/lab/span.csv) · [Timing chart](origins.md#registration)

| Dataset | Scenes | Registered images | Complete scenes | Mean | Median |
|:---|---:|---:|---:|---:|---:|
| ETH3D | 25 | 796 / 898 | 10 | 1.026 s | 962 ms |
| Mip-NeRF 360 | 9 | 1,935 / 1,940 | 7 | 2.168 s | 1.940 s |
| Tanks and Temples | 21 | 7,442 / 7,467 | 19 | 2.685 s | 2.595 s |
| **Total** | **55** | **10,173 / 10,305** | **36** | **1.847 s** | **1.571 s** |

This reanalysis uses upstream measurements. No new GPU reconstruction was performed.

1. Combine `eth3d.csv` and `tnt.csv` with the nine Mip-NeRF 360 scenes in `views.csv`. Exclude `train`, `truck`, `drjohnson` and `playroom` from the last file.
2. Join `timings.csv` by dataset and scene. Check the selected run and camera counts against the median of three warm timings. Give each scene equal weight.
3. Count a scene as complete only when every camera registered. Budget comparisons include equality. Keep 55 as the denominator even when filtering by completeness.

<details>
<summary>Import the four pinned benchmark files</summary>

~~~sh
git clone --filter=blob:none https://github.com/Leng-mx/SpanSfM.git ../span-source
git -C ../span-source checkout --detach 8ededd9a184532a3354485581c2ccac3c1fc51c8
python3 tools/lab.py --span-from ../span-source/benchmarks/results
~~~

</details>

<a id="pen"></a>

## Pen spinning

[Upstream commit](https://github.com/Trinkle23897/beating-neural-nets/tree/bbf62bc062c414a93d293769867ca0a9adfae2ae/unitree) · [Default trials](../data/lab/pen-default.csv) · [Extension](../data/lab/pen-extended.csv) · [Outcome chart](origins.md#pen)

| Thick pen, 17.6 mm | Default 128 pairs | Additional 1,024 pairs |
|:---|---:|---:|
| Original passes | 113 | 873 |
| Adjusted passes | 118 | 905 |
| Both pass | 108 | 834 |
| Adjusted only | 10 | 71 |
| Original only | 5 | 39 |
| Both fail | 5 | 80 |
| Difference, percentage points | +3.90625 | +3.125 |
| Exact two-sided McNemar p | 0.3018 | 0.00294 |

- **Environment** · Linux x86-64, Intel Xeon Platinum 8362, CPython 3.12.3, NumPy 2.2.6 and MuJoCo 3.15.0. Single-threaded numerical libraries. Unmodified policies, scene, initial conditions and evaluator.
- **Outcome** · A 60 s trial at 50 Hz must touch the pen, keep it off the ground and achieve at least ten net turns. Use the evaluator’s PASS flag because printed turns are rounded.
- **Protocol** · Seeds 845230–845357 cover three arms, including the original 16 mm control with 111/128 passes. The prespecified extension covers seeds 845358–846381 for both 17.6 mm policies. In total, 2,432 simulations ran. Interrupted chunks resumed on missing seeds only. Import rejects duplicate or missing seeds.
- **Analysis** · The exact conditional test compares discordant pairs under equal probability for either direction. The extension had 71 gains and 39 losses. Possible overlap with seeds in the author’s video is unknown. Results apply to this simulation distribution. Contact solvers and CPU differences can change individual outcomes.

<details>
<summary>Rerun the simulation with Python 3.12 and Git LFS</summary>

~~~sh
set -eu
GIT_LFS_SKIP_SMUDGE=1 git clone https://github.com/Trinkle23897/beating-neural-nets.git ../pen-source
GIT_LFS_SKIP_SMUDGE=1 git -C ../pen-source checkout --detach bbf62bc062c414a93d293769867ca0a9adfae2ae
git -C ../pen-source lfs pull -I unitree/scene.npz
python3.12 -m venv ../pen-env
py=../pen-env/bin/python
"$py" -m pip install numpy==2.2.6 mujoco==3.15.0
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
unit=../pen-source/unitree
logs=../pen-runs
mkdir -p "$logs/extension"
"$py" "$unit/eval.py" > "$logs/nominal.log"
"$py" "$unit/eval.py" --thick > "$logs/thick.log"
"$py" "$unit/eval.py" --thick "$unit/365b-thick.py" > "$logs/adjusted.log"
"$py" "$unit/eval.py" --seed 845358 --trials 1024 --thick > "$logs/extension/thick.log"
"$py" "$unit/eval.py" --seed 845358 --trials 1024 --thick "$unit/365b-thick.py" > "$logs/extension/adjusted.log"
python3 tools/lab.py --pen-from "$logs"
~~~

The LFS scene is 4,351,182 bytes. Its SHA-256 is `04d32013c179d2f3272e0d4bb07e473465a25f9193ab30be94ae449903fd22cc`. A file around 130 bytes is a pointer.

</details>
