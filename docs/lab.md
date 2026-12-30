[一秒量级](../README.md)　/　[专题 01](origins.md)　/　复算记录

# 两项可以独立核对的实验

在仓库根目录执行 `python3 tools/lab.py`。离线复算只读三份 CSV，使用 Python 3.10 或更新版本的标准库。脚本将打印场景耗时、相机注册数量、转笔成功率和精确检验结果。

<a id="span"></a>

## SpanSfM 的 55 个场景

**数据来源**　[官方基准的固定提交](https://github.com/Leng-mx/SpanSfM/tree/8ededd9a184532a3354485581c2ccac3c1fc51c8/benchmarks/results)。我们核对了四个原始 CSV 与对应提交的文件版本，提取每次用时和选中轮的相机数。这里重算已有记录，未重新运行 GPU 重建。

- 取 `eth3d.csv` 的 25 个场景、`tnt.csv` 的 21 个场景和 `views.csv` 的 9 个 Mip-NeRF 360 场景。从最后一个文件排除 `train`、`truck`、`drjohnson`、`playroom`，不掺入 13 场景汇总、训练划分或 ScanNet++。
- 按数据集和场景连接 `timings.csv`。从三次热启动计时中取居中的一轮，核对官方的 `selected` 和注册数。逐场计时保留八位小数，先算每场的中位数，再对场景等权平均。
- 一张相机也不能少才计为完整。统计「达标且完整」时，依然用 55 作为分母。阈值采用小于等于。默认不按照片数加权。

| 数据集 | 场景 | 注册照片 | 完整场景 | 平均用时 | 中位用时 |
|---|---:|---:|---:|---:|---:|
| ETH3D | 25 | 796 / 898 | 10 | 1.026 s | 0.962 s |
| Mip-NeRF 360 | 9 | 1935 / 1940 | 7 | 2.168 s | 1.940 s |
| Tanks and Temples | 21 | 7442 / 7467 | 19 | 2.685 s | 2.595 s |
| 合计 | 55 | 10173 / 10305 | 36 | 1.847 s | 1.571 s |

用原始文件重建[汇总 CSV](../data/lab/span.csv) 时，把上游仓库检出到邻近目录，运行以下命令。

~~~sh
git clone --filter=blob:none https://github.com/Leng-mx/SpanSfM.git ../span-source
git -C ../span-source checkout --detach 8ededd9a184532a3354485581c2ccac3c1fc51c8
python3 tools/lab.py --span-from ../span-source/benchmarks/results
~~~

<a id="pen"></a>

## 让两套握法接住同样的落笔

**运行环境**　Linux x86-64，Intel Xeon Platinum 8362，CPython 3.12.3，NumPy 2.2.6，MuJoCo 3.15.0，单进程数值库线程设为 1。场景与两个 365 字节程序都取自[作者固定提交](https://github.com/Trinkle23897/beating-neural-nets/tree/bbf62bc062c414a93d293769867ca0a9adfae2ae/unitree)，未修改评测器、策略和初始条件。

**通过标准**　每次模拟 60 秒，控制频率 50 Hz。必须碰过笔、笔全程不触地且有效转数至少为 10。反转会抵消正转，显示的转数只保留两位小数，通过与否直接读评测器的 PASS 标记。不同 CPU 和接触求解的微小差异可能改变个别结果。

**样本安排**　先用上游默认的 845230–845357 跑三组。16 mm 原笔和原策略通过 111 / 128 次。再固定接下来的 845358–846381，仅比较 17.6 mm 粗笔上的两种策略，样本量预定为 1024 对。追加组分块执行，一次进程中断后从各块尚未完成的种子继续。导入时拒绝缺失、越界与重复种子。两批合计 2432 次仿真，每个编号在各自的策略组内只出现一次。

| 粗笔上的配对结果 | [默认 128 对](../data/lab/pen-default.csv) | [追加 1024 对](../data/lab/pen-extended.csv) |
|---|---:|---:|
| 旧、新都通过 | 108 | 834 |
| 仅新握法通过 | 10 | 71 |
| 仅旧握法通过 | 5 | 39 |
| 两者都失败 | 5 | 80 |
| 成功率差，百分点 | +3.91 | +3.13 |
| 双侧精确 McNemar 检验 | p = 0.3018 | p = 0.00294 |

配对检验只看结果不一致的种子。在两种方向等可能的零假设下，追加组 110 个不一致配对中有 71 次偏向新握法，按二项分布计算双侧尾概率。小样本默认组单独看证据较弱。追加组支持在这套仿真分布中换握法有收益，不能证明硬件实机、其他直径或任意随机分布都能受益。我们也没有核实作者视频的种子是否与追加组重叠。

### 从上游重新模拟

需要 Git LFS 和 Python 3.12。以下命令在仓库根目录启动，在邻近目录保存上游代码、虚拟环境和终端输出。最后一条命令会用新结果覆盖本仓库的两份转笔 CSV。只想检查已提交的数据时，单独执行 `python3 tools/lab.py` 即可。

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

如果 `scene.npz` 只有约 130 字节，拿到的仍是 LFS 指针。实测使用的场景大小为 4351182 字节，SHA-256 为 `04d32013c179d2f3272e0d4bb07e473465a25f9193ab30be94ae449903fd22cc`。

[回到专题](origins.md#pen)　·　[计算脚本](../tools/lab.py)　·　[筛选说明](method.md)
