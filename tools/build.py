"""Rebuild the Markdown reading paths, exports, figures and offline index."""
from __future__ import annotations

import argparse
from collections import Counter
import csv
from datetime import date
from html import escape
import io
import json
import math
from pathlib import Path
import re
import sys
from urllib.parse import urlsplit
from xml.etree import ElementTree as ET

import art

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"


def load(name):
    return json.loads((DATA / f"{name}.json").read_text(encoding="utf-8"))


BOOK, FIELDS, TOPICS, RECORDS = map(load, ("edition", "fields", "topics", "projects"))
INDEX = {r["id"]: r for r in RECORDS}
REPO = BOOK["repository"]
SCOPE = {"任务": "整项任务", "单步": "单步决策", "首响": "首次响应", "阶段": "局部阶段", "摊销": "批量均摊"}
ROUTES = {
    "复用与预计算": ("哪些工作只需要做一次？", "把一次昂贵的建索引、状态更新或读取提前完成。再检查缓存何时失效，以及只用一次是否划算。"),
    "减少搜索与重复计算": ("能不能先知道哪里值得算？", "先缩小候选、局部搜索或提早退出。检查困难输入是否被筛掉，保留回退成本。"),
    "压缩表示": ("保留哪些信息就够做决定？", "降低状态、历史或空间表示的规模。优先找丢失的细节，特别是罕见动作和局部几何。"),
    "少步生成与蒸馏": ("许多步能学成一步吗？", "把反复迭代的教师压成少数前向。对齐采样分辨率和质量，再比较延迟与训练代价。"),
    "模型替代与直接预测": ("能否直接得到下游要用的量？", "用预测器替代求解过程，或跳过不必要的中间输出。验证实际输入是否仍落在适用范围内。"),
    "并行与内核优化": ("同样的运算能少搬几次数据吗？", "同时处理更多独立工作，合并内核或改变数据布局。对照时记下设备数、内存和预热。"),
    "调度与流水线": ("用户真正等的是哪一段？", "重排跨模块的先后关系，让最重要的结果优先出现。检查完整过程和下一次请求是否更慢。"),
}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def valid_number(v):
    return type(v) in (float, int) and v > 0 and math.isfinite(v)


def verify():
    require(len(RECORDS) == len(INDEX) >= 100, "Missing projects or duplicate IDs")
    require(len({r["name"].casefold() for r in RECORDS}) == len(RECORDS), "Duplicate names")
    require(len({r["source"]["url"] for r in RECORDS}) == len(RECORDS), "Duplicate sources")
    require(set(BOOK["picks"]) <= INDEX.keys() and len(set(BOOK["picks"])) == len(BOOK["picks"]), "Missing or duplicate pick")
    require((date.fromisoformat(BOOK["through"])-date.fromisoformat(BOOK["from"])).days == 29, "Window")
    for key, mapping in (("field", FIELDS), ("route", ROUTES), ("topic", TOPICS), ("scope", SCOPE)):
        require({r[key] for r in RECORDS} == set(mapping), f"Unknown or unused {key}")
    for i, r in INDEX.items():
        require(bool(re.fullmatch(r"[a-z0-9-]+", i)), i)
        require(BOOK["from"] <= r["date"] <= BOOK["through"], f"{i} outside date window")
        date.fromisoformat(r["date"])
        if "updated" in r:
            require(r["date"] <= r["updated"] <= BOOK["through"], f"{i} update")
        require(valid_number(r["ms"]), f"Missing time for {i}")
        require(r["before_ms"] is None or valid_number(r["before_ms"]), f"Bad baseline for {i}")
        require(r["before_ms"] is None or r["before_ms"] > r["ms"], f"Check speedup for {i}")
        require(r["timing"] in ("上界","均摊","预算","推算","范围","约数","报告值"), f"Unknown timing {i}")
        require((r["scope"] == "摊销") == (r["timing"] == "均摊"), f"Amortization {i}")
        require(("lower_ms" in r) == (r["timing"] == "范围"), f"Range {i}")
        if "lower_ms" in r:
            require(0 < r["lower_ms"] < r["ms"], f"Invalid range {i}")
        for k in ("task","name","baseline","method","setup","caveat"):
            require(r[k] and r[k].strip() == r[k] and "|" not in r[k] and "\n" not in r[k], f"{i}: {k}")
        s = r["source"]
        require(s["title"].strip() and s["location"].strip(), f"Empty source {i}")
        for url in (s["url"], s["evidence"], r.get("resource", s["url"])):
            u = urlsplit(url)
            require(u.scheme == "https" and u.hostname and not u.username and not re.search(r"\s",url), url)
        if i.isdigit():
            require(s["type"] == "预印本" and s["url"] == f"https://arxiv.org/abs/2612.{i}v1", i)
            require(re.fullmatch(r"https://arxiv\.org/(?:html|pdf)/2612\." + i + r"v1#.+",s["evidence"]), i)
        elif s["type"] == "代码库":
            require(re.search(r"/blob/[0-9a-f]{40}/.+#.+",s["evidence"]), f"Unpinned {i}")
    counts = Counter()
    seen = set()
    with (DATA / "matches.csv").open(encoding="utf-8") as f:
        for hit in csv.DictReader(f):
            aid, keys = hit["arxiv_id"], hit["topics"].split()
            require(re.fullmatch(r"2612\.\d{5}",aid) and aid not in seen, aid)
            require(keys and len(keys) == len(set(keys)) and set(keys) <= TOPICS.keys(), aid)
            seen.add(aid)
            counts.update(keys)
    require(len(seen) <= BOOK["snapshot_size"], "Invalid study population")
    for k, t in TOPICS.items():
        require(t["count"] == counts[k] and counts[k] > 0, f"Check activity data for {k}")
        re.compile(t["pattern"])
    print(f'{len(RECORDS)} projects · {len(FIELDS)} fields · {len(TOPICS)} topics · {len(seen)} matched papers')


def number(n):
    return f"{n:.6f}".rstrip("0").rstrip(".")


def fmt(ms):
    if ms is None:
        return "—"
    for unit, scale in (("h", 3600000), ("min", 60000)):
        if ms >= scale and ms % scale == 0:
            return f"{number(ms / scale)} {unit}"
    if ms >= 1000:
        return number(ms / 1000) + " s"
    if ms < 0.1:
        return number(ms * 1000) + " µs"
    return number(ms) + " ms"


def now(r):
    value = fmt(r["ms"])
    if r["timing"] == "范围":
        a = fmt(r["lower_ms"])
        if a.split()[-1] == value.split()[-1]:
            a = a.split()[0]
        return a + "–" + value
    prefix = {"上界": "< ", "推算": "推算 ", "约数": "≈ ", "预算": "预算 ", "均摊": "均摊 "}.get(r["timing"], "")
    return prefix + value


def before(r):
    if r["before_ms"] is None:
        return "—"
    if r["id"] in {"14447","44427"}:
        return {"14447":"20–30 min", "44427":"30–60 s"}[r["id"]]
    value = fmt(r["before_ms"])
    if "预算" in r["baseline"]:
        return "预算 " + value
    if "约 " in r["baseline"] or r["id"] == "gpucc":
        return "≈ " + value
    return value


def clock_md(r):
    end = f'**{escape(now(r))}**'
    return end if r["before_ms"] is None else before(r) + " → " + end


def ref(r, prefix=""):
    return f'{prefix}fields/{r["field"]}.md#p-{r["id"]}'


def field_doc(key, field):
    rows = [r for r in RECORDS if r["field"] == key]
    num = list(FIELDS).index(key) + 1
    text = [f'[一秒量级](../../README.md)　/　领域 {num:02}　/　{field["en"]}',
            '<a id="overview"></a>', f'# {field["label"]}',field["intro"],
            f'**{len(rows)} 项**　·　[计时口径](../method.md#clock)　·　[按加速方法选读](../methods.md)']
    if BOOK["website"]:
        text[-1] += f'　·　[在线筛选本领域 ↗]({BOOK["website"]}#field={key})'
    table = ["| 工作 | 交付结果 | 口径 | 之前 → 现在 |","|---|---|---|---:|"]
    for r in rows:
        table.append(f'| [{r["name"]}](#p-{r["id"]}) | {r["task"]} | {r["scope"]} | {clock_md(r)} |')
    text.append("\n".join(table))
    text.append("只有一个读数时，来源未列可并排的旧耗时。比较前请先核对输入与计时范围。")
    for j, r in enumerate(rows,1):
        i, source, topic = r["id"], r["source"], TOPICS[r["topic"]]
        date_tag = r["date"]
        if "updated" in r:
            date_tag += "，" + r["updated"][5:] + " 增补"
        text += ["---", f'<a id="p-{i}"></a>', f'### {j:02}　{r["name"]}',
                 f'**{r["task"]}**　·　{clock_md(r)}　·　{SCOPE[r["scope"]]}',
                 f'**对照**　{r["baseline"]}。\n\n**条件**　{r["setup"]}。',
                 f'**做法**　{r["method"]}\n\n**边界**　{r["caveat"]}']
        if r.get("note") and r["note"] not in r["caveat"]:
            text.append(f'**比较时注意**　{r["note"]}。')
        links = [f'[{source["type"]} · {date_tag}]({source["url"]})',
                 f'[{source["location"]}]({source["evidence"]})']
        if "resource" in r:
            links.append(f'[项目入口]({r["resource"]})')
        if i in {"spansfm", "weng"}:
            links.append('[本地复算](../lab.md#' + ("span" if i == "spansfm" else "pen") + ')')
        links.extend([f'[{topic["label"]} · {topic["count"]} 篇](../topics.md#t-{r["topic"]})',
                      '[回到目录](#overview)'])
        text.append("　·　".join(links))
    next_key = list(FIELDS)[num % len(FIELDS)]
    text += ["---",f'[全部领域](../../README.md#fields)　·　下一篇　[{FIELDS[next_key]["label"]} →]({next_key}.md)']
    return "\n\n".join(text) + "\n"


def topics_doc():
    lines = ["[一秒量级](../README.md)　/　[编辑说明](method.md#interest)", "",
             "# 哪些任务常被当月研究提及？", "",
             f'数据来自当月 **{BOOK["snapshot_size"]:,}** 条 arXiv 元数据。下表按对应方向提及量排序。同一篇可以命中多个方向。名次只反映所选英文词组的覆盖范围，不能当作开发者人数或产品使用量。', "",
             "[查看匹配式](../data/topics.json)　·　[核对命中编号](../data/matches.csv)　·　[统计方法](method.md#interest)", "",
             "| 方向 | 命中篇数 | 收录 | 代表工作 |", "|---|---:|---:|---|"]
    for key, t in sorted(TOPICS.items(), key=lambda item:-item[1]["count"]):
        rows = [r for r in RECORDS if r["topic"] == key]
        links = "、".join(f'[{r["name"]}]({ref(r)})' for r in rows[:3])
        lines.append(f'| <a id="t-{key}"></a>{t["label"]} | {t["count"]:,} | {len(rows)} | {links} |')
    return "\n".join(lines) + "\n"


def methods_doc():
    sections = ["[一秒量级](../README.md)　/　技术路线", "# 时间是从哪里省出来的？",
                "同一个方法可以跨领域借用。下面按最值得迁移的一个做法给每个项目归类。若有几种优化叠加，实际测量仍以整套配置为准。"]
    sections.append("　·　".join(f"[{method}](#m{n})" for n,method in enumerate(ROUTES,1)))
    for n, (route, (head, desc)) in enumerate(ROUTES.items(),1):
        rs = [r for r in RECORDS if r["route"] == route]
        sections += [f'<a id="m{n}"></a>', f'## {n:02}　{route}　·　{len(rs)} 项',f"**{head}** {desc}"]
        if BOOK["website"]:
            sections[-1] += f'　[在线筛选 ↗]({BOOK["website"]}#route={route})'
        table = ["| 工作 | 具体做法 | 口径 | 读数 |", "|---|---|---|---:|"]
        for r in rs:
            table.append(f'| [{r["name"]}]({ref(r)}) | {r["method"]} | {r["scope"]} | {escape(now(r))} |')
        sections.append("\n".join(table))
    sections.append("[把方法变成八个实验](ideas.md)　·　[回首页](../README.md)")
    return "\n\n".join(sections) + "\n"


# Both exports share one column order, including optional values and formatted times.
COLUMNS = ("id name date updated field topic papers route task scope timing ms lower_ms reading baseline "
           "before_ms before_reading setup method caveat note source_type title source evidence location resource").split()
CSV_KEYS = dict.fromkeys(COLUMNS)
CSV_KEYS.update(field="field_name", topic="topic_name", papers="heat", reading="after",
                before_reading="prior", source_type="source.type", title="source.title",
                source="source.url", evidence="source.evidence", location="source.location")


def item(r):
    topic = TOPICS[r["topic"]]
    return dict(r, field_name=FIELDS[r["field"]]["label"], topic_name=topic["label"],
                heat=topic["count"], after=now(r), prior=before(r))


def export_csv():
    f = io.StringIO(newline="")
    w = csv.writer(f, lineterminator="\n")
    w.writerow(COLUMNS)
    for record in RECORDS:
        r = item(record)
        row = []
        for col, key in CSV_KEYS.items():
            value = r
            for part in (key or col).split("."):
                value = value.get(part, "")
            if isinstance(value, str):
                require(not value.startswith(("=", "+", "-", "@", "\t", "\r")), f"Check CSV cell {r['id']}/{col}")
            row.append(value)
        w.writerow(row)
    return "\ufeff" + f.getvalue()


def crossing():
    return [r for r in RECORDS if r["scope"] == "任务" and (r["before_ms"] or 0) > 1000 >= r["ms"]]


def crossing_doc():
    rows = crossing()
    lines = ["[一秒量级](../README.md)　/　对照表", "", "# 哪些任务跨过了一秒？", "",
             f"这里把范围收窄到 **{len(rows)} 项**。每项有数字基线，原先超过一秒，现在至多一秒。只比较约定输入下的完整任务，单步决策、首次响应、局部阶段与均摊读数另见[全目录](../README.md#fields)。", "",
             "点项目名查看计时条件和质量变化，点右栏查看原始证据。不同设备、缓存和测量条件仍会影响结果。", ""]
    if BOOK["website"]:
        lines += [f'[在线筛选这组结果 ↗]({BOOK["website"]}#scope=任务&time=cross)', ""]
    for k, f in FIELDS.items():
        entries = [r for r in rows if r["field"] == k]
        if not entries:
            continue
        lines += [f'## {f["label"]}', "", "| 工作 | 等到的结果 | 之前 → 现在 | 条件 | 证据 |", "|---|---|---:|---|---|"]
        for r in entries:
            s = r["source"]
            lines.append(f'| [{r["name"]}]({ref(r)}) | {r["task"]} | {clock_md(r)} | {r["setup"]} | [{s["location"]}]({s["evidence"]}) |')
        lines.append("")
    return "\n".join(lines + ["[计时说明](method.md#clock)　·　[按做法查找](methods.md)　·　[所有领域](../README.md#fields)", ""])


def readme():
    site = f'**[在线检索 ↗]({BOOK["website"]})**　·　' if BOOK["website"] else ""
    n = sum(r["before_ms"] is not None for r in RECORDS)
    available = sum("resource" in r or r["source"]["type"] == "代码库" for r in RECORDS)
    browse = f'[其中 {available} 项]({BOOK["website"]}#resource=1)' if BOOK["website"] else f'其中 {available} 项'
    items = ["![One Second · A field guide to near-instant computing](assets/cover.svg)",
        "# 一秒量级",
        site + "[按领域浏览](#fields)　·　[按方法查找](docs/methods.md)　·　[复现实验](docs/lab.md)　·　[八个选题](docs/ideas.md)　·　[数据表](data/projects.csv)",
        "拍完一圈照片，来得及在离开现场前发现漏拍吗？换一支粗一点的笔，灵巧手要从头学会转笔吗？",
        "**这里的「一秒」是一个量级。** 0.6 秒训练出一个高斯场景，1.3 秒改写机械手的握法，2.9 秒模拟一次抓取。我们关心的是，原先需要等的结果，现在能不能边做边看？",
        f'**2026.12.01 — 12.30**　·　{len(RECORDS)} 项独立工作　·　{len(FIELDS)} 个领域　·　{n} 项有数字基线　·　[选题与计时标准](docs/method.md)',
        f'只想看跨过一秒的完整任务？[这 {len(crossing())} 项](docs/crossing.md)给出了从超过 1 秒降至 1 秒以内的对照数字。预处理和硬件差异见各条说明。',
        "## 从三条线索开始",
        "1. [**InstantGS 与 FlashSfM**](docs/origins.md#photo)　已知相机位姿时，训练只需 0.60 秒。从照片文件开始，FlashSfM 在热启动时用 0.95 秒完成相机位姿求解与训练。\n"
        "2. [**SpanSfM**](docs/origins.md#registration)　我们重算了 55 个场景。14 个能在一秒内跑完，其中 8 个注册了全部照片。把预算放到三秒，这两个数变为 50 和 32。\n"
        "3. [**翁家翌的 365 字节程序**](docs/origins.md#pen)　追加 1024 组仿真落笔后，新握法让 71 次失败变成成功，也让 39 次成功变成失败。净增 32 次。",
        "## 先读这八项"]
    t = ["| 工作 | 等到的结果 | 之前 → 现在 | 容易忽略的条件 |","|---|---|---:|---|"]
    for i,result,condition in [
        ("45186","照片变成可渲染场景","RTX 4090，热启动，13 个场景"),
        ("43749","整段长篇英文朗读","A100，两组中位数的几何平均"),
        ("45769","跨机架同步 671B 权重","64 张卡，首次编译另需 74.2 s"),
        ("32524","全身 CT 分出 117 个结构","89 例中位数，边界精度下降"),
        ("gpucc","编译 SQLite 目标文件","GPU 编译进程常驻，对照为 CPU"),
        ("06445","从光谱推断行星大气参数","V100，预先花约 45 分钟训练"),
        ("08979","画面响应操作","24 会话，计到播放时刻的 p50"),
        ("23728","模拟 4.96 秒抓取与掉落","碰撞样本学到的形变基对挤压偏硬")]:
        r=INDEX[i]
        t.append(f'| [{r["name"]}]({ref(r,"docs/")}) | {result} | {clock_md(r)} | {condition} |')
    items += ["\n".join(t),
              "原始数字来自作者。每个链接都能查看输入、基线、设备、质量代价和原文位置。不同实验的倍数不宜直接横比。",
              '<a id="fields"></a>',"## 领域目录"]
    table=["| # | 领域 | 项数 | 从这里读起 |","|---:|---|---:|---|"]
    for n,(key,field) in enumerate(FIELDS.items(),1):
        rows = [r for r in RECORDS if r["field"] == key]
        start=" · ".join(f'[{r["name"]}]({ref(r,"docs/")})' for r in rows[:2])
        table.append(f'| {n:02} | [**{field["label"]}**](docs/fields/{key}.md) | {len(rows)} | {start} |')
    items += ["\n".join(table),"## 读秒之前",
              "\n".join([
                "- **看终点。** 「任务」给出约定输入下的完整结果。「单步」只计一次决策或更新。「首响」表示开始输出。「阶段」只覆盖部分流程。「摊销」是批内平均成本。",
                "- **找代价。** 预热、缓存、传感器、计算设备和质量都会改变结论。比如[让助手早开口](docs/fields/speech.md#p-12517)，也可能让用户更晚听到答案。",
                f'- **查热度。** [这 {len(TOPICS)} 个任务方向](docs/topics.md)附当月论文命中数、匹配规则与编号。这里衡量研究活跃度，不能替代产品用户量。']),
              "## 拿去使用",
              f'{browse}可以直接打开代码库、权重或官方项目页。其余条目也都有计时出处。检索页支持组合筛选，点 **↓ CSV** 可以导出当前全部结果，包括尚未展开的项目。收藏仅保存在当前浏览器。',
              f'需要离线用？在[网页底部]({BOOK["website"] or REPO})选择「下载离线版」，或从[仓库]({REPO}/blob/main/index.html)下载 `index.html`。浏览器打开即可，检索与导出均可离线使用。',
              "[项目 JSON](data/projects.json)　·　[CSV](data/projects.csv)　·　[字段说明](data/README.md)　·　[复算数据](data/lab)　·　[选题提示词](docs/brief.md)　·　[参与整理](CONTRIBUTING.md)",
              "用 Python 3.10+ 在本地核对目录和实验，标准库即可。",
              "~~~sh\npython3 tools/build.py --check\npython3 tools/lab.py\n~~~",
              "原项目、论文与博客归各自作者所有。欢迎附上更公平的基线、更准确的读数和可复现的失败样本。"]
    return "\n\n".join(items) + "\n"


def index_page():
    payload = {"edition": BOOK, "fields": FIELDS, "scopes": SCOPE, "routes": list(ROUTES),
               "items": [item(r) for r in RECORDS], "columns": CSV_KEYS}
    web = ROOT / "web"
    def get(name):
        return (web / name).read_text(encoding="utf-8").strip()
    # Escape HTML-sensitive characters in inline JSON even if a future source title
    # includes literal markup. Website text is inserted with textContent.
    blob = json.dumps(payload,ensure_ascii=False,separators=(",",":")).replace("<","\\u003c").replace(">","\\u003e").replace("&","\\u0026")
    parts={"STYLES":get("style.css"),"DIAL":art.dial(),"CODE":get("app.js"),"DATA":blob,
           "REPO":REPO,"COUNT":str(len(RECORDS)), "FIELD_COUNT":str(len(FIELDS))}
    result = get("template.html")
    for key,value in parts.items():
        result=result.replace("[["+key+"]]",value)
    return result+"\n"


def check_links(outputs):
    docs = {p.resolve(): p.read_text(encoding="utf-8") for p in ROOT.rglob("*.md") if ".git" not in p.parts}
    docs.update({(ROOT/k).resolve():v for k,v in outputs.items() if k.endswith(".md")})
    for doc,body in docs.items():
        for link in re.findall(r"\]\(([^)]+)\)",body):
            u=urlsplit(link)
            if u.scheme:
                require(u.scheme == "https", f"Unexpected URL {link}")
                continue
            path=(doc.parent/u.path).resolve() if u.path else doc
            require(path.is_relative_to(ROOT) and (path.exists() or str(path.relative_to(ROOT)) in outputs), f"{doc.name} → {link}")
            if u.fragment and path in docs:
                text=docs[path]
                require((f'id="{u.fragment}"' in text) or re.search(r"^#+ "+re.escape(u.fragment)+r" *$",text,re.M), f"Broken anchor {doc.name} → {link}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check",action="store_true",help="Fail on missing, stale or invalid generated files")
    args = parser.parse_args()
    verify()
    outputs = {"README.md":readme(),"docs/crossing.md":crossing_doc(),"docs/methods.md":methods_doc(),"docs/topics.md":topics_doc(),
               "data/projects.csv":export_csv(),"index.html":index_page(),
               "assets/cover.svg":art.cover(RECORDS,FIELDS),"assets/span.svg":art.sceneplot(),
               "assets/pen.svg":art.penplot()}
    outputs.update({f"docs/fields/{k}.md":field_doc(k,d) for k,d in FIELDS.items()})
    check_links(outputs)
    for name, body in outputs.items():
        if name.endswith(".svg"):
            ET.fromstring(body)
        p=ROOT/name
        if args.check:
            require(p.is_file() and p.read_bytes()==body.encode(), f"Stale or missing {name}")
        else:
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_bytes(body.encode())
    print("Verified" if args.check else "Built",len(outputs),"files · local links OK")


if __name__ == "__main__":
    try:
        main()
    except ValueError as e:
        sys.exit(str(e))
