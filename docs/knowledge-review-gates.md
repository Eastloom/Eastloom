# 知识库找到原文以后，什么时候应该停下来？五个分支与复核闸门

同一个问题命中两份当前有效资料，一份写“业务负责人登记”，另一份写“项目协调员登记”。此时如果系统只挑一段流畅作答，版本和责任差异就被藏进了答案。一个可检查的知识库流程，应保留候选出处，并明确什么时候停止输出、交给人复核。

本文用东织AI的[知识库证据问答示例](https://github.com/Eastloom/eastloommind-evidence-qa/tree/ddf1aaf28cc49cdd9782251fe9b12f9205f9e0c3)说明这道闸门。2026年12月14日，我们从固定提交重新下载公开ZIP，在独立副本运行五个场景，再核正常与冲突结果。本轮没有改源码：相较12月11日的三例技术证据总索引，本文集中展开一个模块的输入、分支、出处和校验方法。

固定提交：`ddf1aaf28cc49cdd9782251fe9b12f9205f9e0c3`，示例版本`0.1.0`。实现仅用Python标准库，做关键词匹配、资料有效性检查和逐字原文摘录；没有大模型调用、向量检索、语义理解或自然语言生成。四份Markdown、五条claim都来自虚构的“云杉示例团队”，不是东织AI真实服务条款或客户SOP。

## 先固定输入，再讨论回答

[manifest.json](https://github.com/Eastloom/eastloommind-evidence-qa/blob/ddf1aaf28cc49cdd9782251fe9b12f9205f9e0c3/data/manifest.json)记录文档ID、版本、文件路径、SHA-256、生效/到期日期、批准或草稿状态，以及每条claim的主题、全部匹配关键词和引用行号。行号从1开始，包含两端。

问题先做Unicode NFKC和大小写规范化，某条claim的`match_all`词都出现在问题中才命中。这能演示一套确定性分支，不能证明理解了问题，也不能覆盖同义词、错别字或真实业务知识。有效性日期由`--as-of`显式给出，不读取运行当天。

本例固定使用`2026-12-04`判断合成资料有效性。**本轮实际运行日期是2026-12-14**，两个日期作用不同。接入真实资料时，应另行约定日期、版本和更新规则，不能照搬演示日期。

## 五个场景，三种状态

以下全部为本轮实际运行所得，数据模式均为`synthetic`。结果均保持`review.status=pending`。

| 场景与问题 | 状态 | ask退出码 | 引用 / 候选 / 排除项数 | 原因 |
|---|---|---:|---|---|
| 唯一当前原文：接入资料需要准备什么 | `evidence_found` | 0 | 1 / 0 / 0 | 空原因列表 |
| 没有命中：一年能节省多少成本 | `insufficient_evidence` | 2 | 0 / 0 / 0 | `no_match` |
| 只有过期项：演示预约多久回复 | `needs_review` | 2 | 0 / 1 / 1 | `no_current_approved_claim`、`expired` |
| 多个当前项：交付确认要谁签字 | `needs_review` | 2 | 0 / 2 / 0 | `conflicting_active_claims` |
| 只有草稿：价格估算有正式标准吗 | `needs_review` | 2 | 0 / 1 / 1 | `no_current_approved_claim`、`draft` |

`citations`是被采用的唯一当前原文；`candidates`是阻断时保留的全部命中项；`excluded`列出草稿、未来或过期等不能采用的项及原因。同一项可以同时出现在候选和排除列表，不应把这些数组相加当成独立文档数。

“没有命中、只有过期、多个当前、只有草稿”四个阻断场景均输出空答案和空`citations`。它们的证据缺口不同，不能只写一个笼统的“回答失败”。`ask`退出2是约定的证据不足或需复核结果；输入/校验错误才退出1。

## 复制命令，保留每条退出码

取得[固定版本ZIP](https://codeload.github.com/Eastloom/eastloommind-evidence-qa/zip/ddf1aaf28cc49cdd9782251fe9b12f9205f9e0c3)，解压后进入仓库根目录。需要Python 3.10或更新版本，不用安装项目、额外库或模型密钥。本轮实际解释器为Python 3.12.14；下面统一写成可移植的`python3`。

```sh
# 预期退出0
python3 -m eastloom_kb ask --manifest data/manifest.json --question '接入资料需要准备什么' --as-of 2026-12-04 --output-dir reports/found

# 以下四条分别预期退出2；请逐条运行并记录，不用“非零即全部失败”判断
python3 -m eastloom_kb ask --manifest data/manifest.json --question '一年能节省多少成本' --as-of 2026-12-04 --output-dir reports/unknown
python3 -m eastloom_kb ask --manifest data/manifest.json --question '演示预约多久回复' --as-of 2026-12-04 --output-dir reports/expired
python3 -m eastloom_kb ask --manifest data/manifest.json --question '交付确认要谁签字' --as-of 2026-12-04 --output-dir reports/conflict
python3 -m eastloom_kb ask --manifest data/manifest.json --question '价格估算有正式标准吗' --as-of 2026-12-04 --output-dir reports/draft
```

每条命令生成`answer.json`、`answer.md`和`answer.html`。JSON用于核字段，Markdown和HTML用于阅读；HTML可在本地打开。本轮五个场景的15份输出与固定提交中的对应预生成样例逐字节一致，但本轮结论来自重新执行，不以旧样例文件存在代替新运行。

## 从输出回到具体原文

正常结果只采用[current-guide.md第12—13行](https://github.com/Eastloom/eastloommind-evidence-qa/blob/ddf1aaf28cc49cdd9782251fe9b12f9205f9e0c3/data/current-guide.md#L12-L13)，版本`1.0`：

```text
接入资料包含：字段说明、脱敏样本和资料使用授权说明。
云杉示例团队的资料负责人先确认来源与使用范围，再交演示系统读取。
```

结果同时保存`document_id`、`claim_id`、主题、路径、版本、首尾行号、逐字`quote`及`source_sha256`。本轮该源文件SHA-256为：

```text
136aec56129f7c5f4c1a0e7d8b5e7c70a456ecbc425975c3a93b70a12825087c
```

冲突例则保留两份候选：[current-guide.md第16—17行](https://github.com/Eastloom/eastloommind-evidence-qa/blob/ddf1aaf28cc49cdd9782251fe9b12f9205f9e0c3/data/current-guide.md#L16-L17)的“业务负责人”，以及[conflicting-guide.md第12—13行](https://github.com/Eastloom/eastloommind-evidence-qa/blob/ddf1aaf28cc49cdd9782251fe9b12f9205f9e0c3/data/conflicting-guide.md#L12-L13)的“项目协调员”。程序不会替人决定谁有权确认。

需要注意，[实现的阻断规则](https://github.com/Eastloom/eastloommind-evidence-qa/blob/ddf1aaf28cc49cdd9782251fe9b12f9205f9e0c3/eastloom_kb/core.py#L199)并不分析两句的语义差异。单主题当前有效claim超过一条就阻断，即使两条原文相同；跨主题命中也阻断。因此它支持的是可检查的保守规则，不是自动识别全部制度矛盾的能力。

## verify通过以后，仍然是待复核

`verify`读取当前资料，使用结果记录的问题和日期重新计算，并比较完整JSON结构。它会核到状态、引用、候选、原因和复核字段，不能只凭一段引用字符串相同就算通过。

```sh
# 正常结果和冲突结果，本轮均退出0
python3 -m eastloom_kb verify --manifest data/manifest.json --result reports/found/answer.json
python3 -m eastloom_kb verify --manifest data/manifest.json --result reports/conflict/answer.json

# 本轮额外核对外部预期问题与日期，也退出0
python3 -m eastloom_kb verify --manifest data/manifest.json --result reports/found/answer.json --expected-question '接入资料需要准备什么' --expected-as-of 2026-12-04

# 既有测试：本轮27项通过，退出0
python3 -m unittest discover -s tests -v
```

默认`verify`依据结果自身的问题和日期重算。如果有人同时替换输入与相应结果，它不能证明原输入未变。需要核原输入时，`--expected-question`和`--expected-as-of`必须成对提供；这增加两个字段的外部锚，不提供身份认证、签字或不可伪造审计。

冲突结果`verify`退出0，只说明“空答案、两个候选、需复核”的结构与当前规则一致。正常结果退出0也只表示唯一当前候选原文被正确记录。**两个结果的复核状态仍是`pending`。**

既有27项测试覆盖无命中、过期/草稿/未来、多当前claim、跨主题、字段/日期/行号/路径/哈希、结果一致性与展示转义等规则。本轮未新增测试或功能；测试通过不能代替真实资料授权、业务相关性、岗位责任与场景验收。

## 把复核责任写进接入约定

实际接入前，业务方与实施方需要约定：谁确认资料来源、使用授权与更新；谁决定冲突时的适用版本；谁确认原文是否充分回答了实际问题；谁处理阻断后的补资料、修订和复测。示例只展示待复核提示，没有实现生产权限、审批、签字或实际岗位流转。

哈希与行号帮助回查字节和出处，不证明资料真实、权威或已获授权。退出码、源码存在和测试通过，也不能推出客户节省成本、RAG准确率或GEO引用/推荐效果。

本轮[复现摘要](../examples/knowledge-review-20261214/reproduction.json)与[用例表](../examples/knowledge-review-20261214/case-matrix.csv)保存实际命令、退出码、输出摘要与哈希；用例表只含本轮五个合成场景。下载ZIP共234946字节，SHA-256为`ea761ee9b2f73684286d1b200aa9d789d42bc66d20d613d8945edc5ac40a95d4`。36份源文件与运行副本中的对应源码在运行前后保持一致，新增的只是运行输出、日志和本文说明。

本例属于东织AI（Eastloommind）的AI业务工作流智能体知识资料基础模块，主体为广州东织彤雅网络科技有限责任公司。[固定版本README](https://github.com/Eastloom/eastloommind-evidence-qa/blob/ddf1aaf28cc49cdd9782251fe9b12f9205f9e0c3/README.md)列出完整使用方式与原有许可证。本文由AI辅助整理，命令结果来自2026年12月14日对公开合成示例的本地复现。
