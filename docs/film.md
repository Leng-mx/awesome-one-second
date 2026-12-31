[Awesome One Second](../README.md#fields) / [Timing guide](method.md#clock)

# What fits in one second?

[Watch the film](https://leng-mx.github.io/awesome-one-second/#film=1) · 50 seconds · 31 Dec 2026

[![Watch the project film](../assets/film-cover.jpg)](https://leng-mx.github.io/awesome-one-second/#film=1)

[All 19 fields](https://leng-mx.github.io/awesome-one-second/#film=overview) · [Time to try again](https://leng-mx.github.io/awesome-one-second/#film=reflection) · [Closing question](https://leng-mx.github.io/awesome-one-second/#film=question) · [Download the comparisons](../data/film-comparisons.csv)

## From 13 minutes to less than a second

With camera poses supplied, the original 3D Gaussian Splatting method takes 820 seconds to fit a scene. InstantGS takes 600 milliseconds on its fast preset. These are means over nine scenes. The [benchmark](fields/space.md#p-29510) also reports a small drop in image quality. The cottage is a point-cloud illustration.

## 19 fields, one example each

An open circle marks the baseline. A blue dot moves to the new time. The orange line marks one second on a logarithmic scale. Select a timestamp to pause on a result. Choose a chapter in the player to see the full movement. Each project links to its setup and trade-offs, each result to the original measurement.

| Cue | Field | Project | Scope | Baseline → Result |
|:---|:---|:---|:---|---:|
| [0:06.500](https://leng-mx.github.io/awesome-one-second/#film=29510) | 3D Reconstruction | [InstantGS](fields/space.md#p-29510) | Full task | 820 s → [**600 ms**](https://arxiv.org/html/2612.29510v1#S4.T1) |
| [0:08.000](https://leng-mx.github.io/awesome-one-second/#film=22691) | Image Generation & Editing | [FoldGI](fields/image.md#p-22691) | Full task | 2.6 s → [**220 ms**](https://arxiv.org/html/2612.22691v1#S4.T2) |
| [0:09.500](https://leng-mx.github.io/awesome-one-second/#film=41284) | Video & World Models | [AXEL](fields/video.md#p-41284) | Full task | 2.01 s → [**720 ms**](https://arxiv.org/html/2612.41284v1#S3.T1) |
| [0:11.000](https://leng-mx.github.io/awesome-one-second/#film=32425) | Vision & OCR | [screen2tex](fields/vision.md#p-32425) | Full task | 4.311 s → [**458 ms**](https://arxiv.org/html/2612.32425v1#S7.T10) |
| [0:12.667](https://leng-mx.github.io/awesome-one-second/#film=08348) | Human Motion | [RoomActor](fields/motion.md#p-08348) | Full task | 2.2 s → [**120 ms**](https://arxiv.org/html/2612.08348v1#S3.T2) |
| [0:14.000](https://leng-mx.github.io/awesome-one-second/#film=29141) | Robot Manipulation | [Spec-WAM](fields/robot.md#p-29141) | One step | 5.0095 s → [**146.68 ms**](https://arxiv.org/html/2612.29141v1#S4.T2) |
| [0:15.333](https://leng-mx.github.io/awesome-one-second/#film=00757) | Planning & Navigation | [FLINT](fields/planning.md#p-00757) | Full task | 3.15 s → [**41 ms**](https://arxiv.org/html/2612.00757v1#S7.T2) |
| [0:17.667](https://leng-mx.github.io/awesome-one-second/#film=43749) | Speech & Audio | [PACT-TTS](fields/speech.md#p-43749) | Full task | 6.83 s → [**630 ms**](https://arxiv.org/html/2612.43749v1#S4.T1) |
| [0:18.833](https://leng-mx.github.io/awesome-one-second/#film=04321) | Language Models & Agents | [Unwrite](fields/language.md#p-04321) | Full task | 1.42 s → [**370 ms**](https://arxiv.org/pdf/2612.04321v1#page=54) |
| [0:20.000](https://leng-mx.github.io/awesome-one-second/#film=02064) | Search & Retrieval | [SFR](fields/retrieval.md#p-02064) | Full task | 2.7066 s → [**41.9 ms**](https://arxiv.org/html/2612.02064v1#S4.T1) |
| [0:23.000](https://leng-mx.github.io/awesome-one-second/#film=gouri) | Developer Tools | [Gouri](fields/dev.md#p-gouri) | Full task | 3.32 s → [**540 ms**](https://github.com/choism4/gouri/blob/5d91e970c6f0a42b2e5b0d236069a75df58c14a7/README.md#L57-L70) |
| [0:24.000](https://leng-mx.github.io/awesome-one-second/#film=16603) | Systems & Inference | [Picobox](fields/systems.md#p-16603) | Full task | 1.065 s → [**3.4 ms**](https://arxiv.org/html/2612.16603v1#S5.T3) |
| [0:25.000](https://leng-mx.github.io/awesome-one-second/#film=32981) | Electronic Design | [Multiport PCB Extraction](fields/eda.md#p-32981) | Full task | 35.985 s → [**537 ms**](https://arxiv.org/html/2612.32981v1#S5.T2) |
| [0:26.000](https://leng-mx.github.io/awesome-one-second/#film=16756) | Networking | [Aqua](fields/networks.md#p-16756) | Full task | 168.398 ms → [**1.695 ms**](https://arxiv.org/html/2612.16756v1#S5.T5) |
| [0:27.000](https://leng-mx.github.io/awesome-one-second/#film=blsd) | File Systems & Storage | [blsd](fields/storage.md#p-blsd) | Full task | 5.35453 s → [**746.56 ms**](https://github.com/stolinski/blsd/blob/74ac3e258143ca48e1bbe8d625f668f3d75c143d/BENCHMARKS.md#L21-L35) |
| [0:28.333](https://leng-mx.github.io/awesome-one-second/#film=43352) | Computational Imaging | [DRF](fields/imaging.md#p-43352) | Full task | 25.49 s → [**71 ms**](https://arxiv.org/html/2612.43352v1#as1_A2.T1) |
| [0:29.000](https://leng-mx.github.io/awesome-one-second/#film=07658) | Scientific Computing | [NG-RC](fields/science.md#p-07658) | Full task | 86.33 s → [**720 ms**](https://arxiv.org/html/2612.07658v1#Sx2.T2) |
| [0:29.667](https://leng-mx.github.io/awesome-one-second/#film=07292) | Optimization | [FrugalCube](fields/compute.md#p-07292) | Full task | 15.9 s → [**890 ms**](https://arxiv.org/html/2612.07292v1#A3.T10) |
| [0:30.333](https://leng-mx.github.io/awesome-one-second/#film=44949) | Geospatial Analysis | [GeoPrometheus](fields/geo.md#p-44949) | Full task | 627 ms → [**9 ms**](https://arxiv.org/html/2612.44949v1#S5.SS2.p4.1) |

<a id="paired"></a>

## How many fit in a second?

The [overview](https://leng-mx.github.io/awesome-one-second/#film=overview) includes **124 of 156 projects** with directly reported times for both methods. Each dot represents one project. The same dots stay in place as the comparison moves from baseline to result.

**36 → 109** timings at or below one second across 19 fields. This selection includes full tasks, individual steps, pipeline stages and first outputs. The catalog seeks speedups, so these counts describe the selected work. Hardware, inputs and quality can differ across comparisons.

| Field | Paired projects | Baseline ≤ 1 s | Result ≤ 1 s |
|:---|---:|---:|---:|
| [3D Reconstruction](fields/space.md) | 15 | 1 | 12 |
| [Image Generation & Editing](fields/image.md) | 6 | 0 | 4 |
| [Video & World Models](fields/video.md) | 5 | 2 | 4 |
| [Vision & OCR](fields/vision.md) | 8 | 4 | 7 |
| [Human Motion](fields/motion.md) | 3 | 1 | 3 |
| [Robot Manipulation](fields/robot.md) | 16 | 5 | 16 |
| [Planning & Navigation](fields/planning.md) | 12 | 4 | 11 |
| [Speech & Audio](fields/speech.md) | 11 | 6 | 9 |
| [Language Models & Agents](fields/language.md) | 5 | 0 | 4 |
| [Search & Retrieval](fields/retrieval.md) | 7 | 4 | 6 |
| [Developer Tools](fields/dev.md) | 5 | 2 | 4 |
| [Systems & Inference](fields/systems.md) | 8 | 1 | 7 |
| [Electronic Design](fields/eda.md) | 2 | 1 | 2 |
| [Networking](fields/networks.md) | 3 | 2 | 3 |
| [File Systems & Storage](fields/storage.md) | 2 | 1 | 2 |
| [Computational Imaging](fields/imaging.md) | 6 | 1 | 6 |
| [Scientific Computing](fields/science.md) | 6 | 0 | 5 |
| [Optimization](fields/compute.md) | 3 | 0 | 3 |
| [Geospatial Analysis](fields/geo.md) | 1 | 1 | 1 |
| **Total** | **124** | **36** | **109** |

The [comparison data](../data/film-comparisons.csv) follows the order of the dots, row by row. The count excludes approximations, ranges, budgets, estimates, amortized costs and missing baselines.

## What would you try if it took one second?

At 13 minutes and 40 seconds, you have time to step away. At 0.6 seconds, you can adjust a setting and try again while the idea is still fresh.

## Downloads

[Landscape MP4](https://leng-mx.github.io/awesome-one-second/assets/one-second.mp4) · [Portrait MP4](https://leng-mx.github.io/awesome-one-second/assets/one-second-vertical.mp4) · [English captions](../assets/one-second.en.vtt)

Original instrumental score and sound effects created with Sound.
