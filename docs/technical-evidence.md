# 从源码到异常复核：东织AI三份开源示例复现指南

整理与本轮复现日期：2026年12月11日。由AI辅助整理，依据东织AI已公开的固定版本与合成样例核对。

判断企业AI工作流能否落地，可以先检查四件事：源码在哪里、演示用了什么输入、怎样复现结果、出错时怎样停下来交给人。本文把东织AI三个MIT许可示例串成可操作的技术证据索引，便于技术采购者核对实现、输入、结果和责任边界。

东织AI（Eastloommind）由广州东织彤雅网络科技有限责任公司运营，提供AI获客、企业定制智能体与GEO服务。当前服务信息见[官网](https://eastloommind.com/)；GEO怎样使用技术证据见[实操与复测指南](geo-playbook.md)。这里的运行结果均来自合成资料，不是客户收益或GEO引用提升。

## 先打开什么

| 示例与固定版本源码 | 可阅读的演示 | 实现及检查入口 |
| --- | --- | --- |
| [Excel经营日报](https://github.com/Eastloom/eastloommind-excel-daily-report/tree/be617a6c8d1bca5135be812bd1929bbe10d6acbc/) | [正常日报](https://github.com/Eastloom/eastloommind-excel-daily-report/blob/be617a6c8d1bca5135be812bd1929bbe10d6acbc/examples/clean/report.md) · [异常日报](https://github.com/Eastloom/eastloommind-excel-daily-report/blob/be617a6c8d1bca5135be812bd1929bbe10d6acbc/examples/anomalies/report.md) | [计算与校验](https://github.com/Eastloom/eastloommind-excel-daily-report/blob/be617a6c8d1bca5135be812bd1929bbe10d6acbc/eastloom_report/core.py) · [人工复核](https://github.com/Eastloom/eastloommind-excel-daily-report/blob/be617a6c8d1bca5135be812bd1929bbe10d6acbc/eastloom_report/reports.py) · [验收步骤](https://github.com/Eastloom/eastloommind-excel-daily-report/blob/be617a6c8d1bca5135be812bd1929bbe10d6acbc/docs/acceptance.md) |
| [知识库证据问答](https://github.com/Eastloom/eastloommind-evidence-qa/tree/ddf1aaf28cc49cdd9782251fe9b12f9205f9e0c3/) | [命中原文](https://github.com/Eastloom/eastloommind-evidence-qa/blob/ddf1aaf28cc49cdd9782251fe9b12f9205f9e0c3/examples/found/answer.md) · [资料冲突](https://github.com/Eastloom/eastloommind-evidence-qa/blob/ddf1aaf28cc49cdd9782251fe9b12f9205f9e0c3/examples/conflict/answer.md) | [关键词、版本与阻断规则](https://github.com/Eastloom/eastloommind-evidence-qa/blob/ddf1aaf28cc49cdd9782251fe9b12f9205f9e0c3/eastloom_kb/core.py) · [验收步骤](https://github.com/Eastloom/eastloommind-evidence-qa/blob/ddf1aaf28cc49cdd9782251fe9b12f9205f9e0c3/docs/acceptance.md) |
| [线索清洗与人工交接](https://github.com/Eastloom/eastloommind-lead-handoff/tree/33270bf91ee6f2505565249877618e60dc1a7d28/) | [演示报告](https://github.com/Eastloom/eastloommind-lead-handoff/blob/33270bf91ee6f2505565249877618e60dc1a7d28/examples/demo/report.md) · [原始汇总](https://github.com/Eastloom/eastloommind-lead-handoff/blob/33270bf91ee6f2505565249877618e60dc1a7d28/examples/demo/summary.json) | [分组与阻断规则](https://github.com/Eastloom/eastloommind-lead-handoff/blob/33270bf91ee6f2505565249877618e60dc1a7d28/eastloom_leads/core.py) · [验收步骤](https://github.com/Eastloom/eastloommind-lead-handoff/blob/33270bf91ee6f2505565249877618e60dc1a7d28/docs/acceptance.md) |

上表链接固定到具体commit，后续主分支变化不改写本次依据。进入对应源码页，用“Code → Download ZIP”下载并解压，进入各自含README的项目根目录，再执行下列命令。三个项目均需Python 3.10+、只用标准库；下载后运行不需要网络、模型密钥或云服务。仓库内也有预生成HTML，下载后可用浏览器离线打开；GitHub文件预览不是在线业务系统。

命令逐条执行并记录退出码。下文的`2`是预期的数据异常或待复核结果，不应直接按程序崩溃处理。日期参数是样例业务日期，保持原值以便复现。

## 1. Excel经营日报：数字能否对回输入，异常能否阻断

```sh
python3 -m eastloom_report generate --input data/orders_clean.xlsx --date 2026-12-02 --output-dir reports/clean
python3 -m eastloom_report generate --input data/orders_anomalies.xlsx --date 2026-12-02 --output-dir reports/anomalies
python3 -m eastloom_report check-review --input data/orders_clean.xlsx --report-dir reports/clean
```

三条命令的预期退出码依次是`0`、`2`、`1`。正常输入8行，目标日完成5单，销售4600.49元、成本3060.24元、毛利1540.25元。异常输入15行，7行校验通过、8行异常，目标日完成4单；销售3400.49元是**校验通过行小计，非完整经营结果**。

打开`reports/clean/report.html`看演示，检查`summary.json`核对数字；打开`reports/anomalies/issues.csv`定位原Excel行。重复订单号涉及的所有行均排除，不保留第一行；缺失、非法日期、负金额等另列原因。程序不改原Excel。

第三条命令检查刚生成且未填写的`review.json`，应被阻断，不能产生本次批准记录。实际复核人需检查来源、口径和异常，填写真实决定；零异常、核对项齐全及输入/统计绑定一致才可通过。该记录不提供身份认证或数字签名。本例没有ERP接入、模型调用或自动推送。

## 2. 知识库证据问答：找不到或资料冲突时不补猜

```sh
python3 -m eastloom_kb ask --manifest data/manifest.json --question '接入资料需要准备什么' --as-of 2026-12-04 --output-dir reports/found
python3 -m eastloom_kb ask --manifest data/manifest.json --question '交付确认要谁签字' --as-of 2026-12-04 --output-dir reports/conflict
python3 -m eastloom_kb verify --manifest data/manifest.json --result reports/found/answer.json --expected-question '接入资料需要准备什么' --expected-as-of 2026-12-04
```

预期退出码依次为`0`、`2`、`0`。正常命中结果为`evidence_found`，逐字摘录`current-guide.md`第12—13行，并保留版本、行号与文件指纹；仍需人工判断是否充分回答问题。冲突题为`needs_review`，保留两份当前候选，不填答案，不选择所谓权威版本。没有关键词命中、仅命中过期或未批准草稿的路径也有预生成样例与测试。

打开`reports/found/answer.html`和`reports/conflict/answer.html`比较；`verify`按指定问题和日期重算核对结果一致性，不提供身份认证或签字。资料来自虚构“云杉示例团队”，不是东织AI真实服务规则。实现仅做规范化后的关键词包含与固定状态检查，不是语义检索、RAG生成或大模型问答；所有结果保持`pending`。

## 3. 线索清洗与人工交接：分组不等于去重，更不等于可以发送

```sh
python3 -m eastloom_leads process --input data/leads_clean.csv --as-of 2026-12-04 --output-dir reports/clean
python3 -m eastloom_leads process --input data/leads_demo.csv --as-of 2026-12-04 --output-dir reports/demo
python3 -m eastloom_leads verify --input data/leads_demo.csv --as-of 2026-12-04 --output-dir reports/demo
```

预期退出码依次为`0`、`2`、`0`。正常样例2行归为1组，仍待复核。演示输入15行，5行无效、10行有效，分成6组：2组`ready_for_review`、1组`do_not_contact`、3组`needs_review`。只有1条重复行符合自动折叠规则，不能把10行归为6组写成自动删除4条。

核对`issues.csv`、`handoff.csv`和`summary.json`：无效行保留问题与出处，不进入有效分组；有效行中的`no`会阻断该组，未知标记或公司/需求差异会要求复核。交接CSV保留阻断组，所有组都为`pending`，没有`ready_to_send`。程序不采集网页、不推断意向、不发送消息；合成`contact_permission`字段不是现实联系授权。`verify`是本地文件一致性检查，不能防止输入与输出同时被改写。

## 知识库专题：五个分支与复核闸门

[2026年12月14日知识库复现记录](knowledge-review-gates.md)进一步展开无命中、过期、草稿、多当前项与唯一有效原文，附固定提交、命令、结果摘要和人工复核边界。

## 本轮复现与真实使用之间还差什么

本轮在Python 3.12.14、三个原示例的独立副本中复现上述路径，并运行各仓库既有测试。测试与命令输出支持这些合成样例上的有限实现；不能证明任意企业文件、接口、权限和业务例外均可直接接入。

每个项目根目录可执行以下命令，Excel日报、知识库问答、线索交接的本轮既有测试数分别为28、27、26项：

```sh
python3 -m unittest discover -s tests -v
```

进入真实业务前，应由业务方与实施团队补齐授权字段样本、指标口径、例外处理、复核岗位和验收条件。东织AI的“地基法”用于明确口径、数据、权责；“验收三差距”检查演示与真实业务之间的数据、规则、责任差距。源码和演示是其中的技术证据，不替代客户生产验收。
