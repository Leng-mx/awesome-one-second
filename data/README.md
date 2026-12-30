[一秒量级](../README.md)　/　数据字典

# 数据文件

[projects.json](projects.json) 是项目主表，UTF-8 编码，每项一条对象。[projects.csv](projects.csv) 为扁平导出，带 UTF-8 BOM，适合用表格应用打开。所有原始数值用毫秒，超过一秒也一样。

| 字段 | 含义 |
|---|---|
| `id` / `name` | 期内稳定的字符串键和展示名。论文键为当期 arXiv 号的五位尾段，保留前导零 |
| `field` / `topic` / `route` | [领域键](fields.json)、[任务专题键](topics.json)、主要加速方法。路线为编辑选择 |
| `date` / `updated` | 论文首版、独立项目建库或文章首发日期，均按 YYYY-MM-DD。相关增补日期可选 |
| `task` / `scope` | 等到的结果与任务、单步、首响、阶段、摊销五种口径之一 |
| `ms` / `timing` | 读数及其性质。上界值不能当成精确耗时，范围记录上端，预算和推算独立标注 |
| `lower_ms` | 范围下端，仅在有上下端时提供 |
| `baseline` / `before_ms` | 基线名称与耗时。没有可以并列的明确读数则为 null。基线为区间时可能取下端，见说明 |
| `setup` / `method` / `caveat` | 计时条件、为什么能快、代价与失效条件 |
| `note` | 可选的对比提示。未附提示也应核对实验条件 |
| `source` | `type` / `title` / `url` 是原始出处，`evidence` / `location` 对应计时链接与文字定位 |
| `resource` | 可选的代码、权重或官方项目页。代码库自身作为出处时直接取 `source.url` |

## 专题活跃度

`topics.json` 记录方向名称、匹配式和去重后的论文数。`matches.csv` 为所有命中论文的去重并集，每行是一个完整编号和空格分隔的专题键。一篇文章可以计入多个方向。不要对不同专题直接求和。详见[口径与复算](../docs/method.md#interest)。

## 实验

[lab/span.csv](lab/span.csv) 保留每场景选中轮的相机数、注册数和三次计时（秒）。[pen-default.csv](lab/pen-default.csv) 和 [pen-extended.csv](lab/pen-extended.csv) 按随机种子配对。`nominal` 为 16 mm 原握法，`thick` 为 17.6 mm 原握法，`adjusted` 为 17.6 mm 新握法。`turns` 表示有效转数，`pass` 为评测器输出的 0 或 1。见[复算记录](../docs/lab.md)。
