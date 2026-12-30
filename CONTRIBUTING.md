[一秒量级](README.md)　/　参与整理

# 增补一项工作

最有帮助的补充是一组能核对的数字。可以直接[开一个 Issue](https://github.com/Leng-mx/awesome-one-second/issues/new)，也可以提交数据修改。

1. 给出项目或想法的首发时间、正式名称、原始链接和具体表格或行号。标明这次有什么新进展。
2. 说清原来在等什么、现在等多久，列出设备、输入规模、预热、并发和完成条件。质量退步、排除步骤与失败场景同样重要。
3. 如果只有假设，请写清实验对象、基线、指标与什么结果会推翻它。放进研究笔记，不计作实测。
4. 本期固定在 2026-12-01 至 12-30。其他月份可以开议题留给下一期。相同方法的独立复测作为原条目的补充。

## 本地修改

- 修改 [data/projects.json](data/projects.json)，沿用已有的稳定 `id`，对照[字段说明](data/README.md)。领域、任务活跃度和技术路线是三个独立维度。
- 一般只需要复用已有专题。增设专题时提供匹配式与可核对的记录编号。切换快照时保留上期语料口径。
- [README.md](README.md)、`docs/fields/`、`docs/crossing.md`、`docs/topics.md`、`docs/methods.md`、`assets/`、CSV 导出和检索页是生成结果。首页文案在 `tools/build.py`，页面模板在 `web/`。

~~~sh
python3 tools/build.py
python3 tools/build.py --check
python3 tools/lab.py
~~~

构建依赖 Python 3.10+ 标准库。用浏览器打开 `index.html` 即可检查交互。请勿提交下载的论文全文、第三方权重、个人令牌或本地虚拟环境。
