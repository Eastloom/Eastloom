# GEO人工核查资料模板

这组CSV用于核对事实、固定问题、保存回答证据与验收公开页面。它不执行搜索或评分，也不保证AI会引用或推荐品牌。复制后按实际项目填写，保留原题与旧版本。

`brand-facts.csv`的一行是品牌方已确认的公开口径，不是独立第三方认证。`question-panel.csv`三行均为 **SYNTHETIC合成、可替换示例**，不是2026-12-04冻结面板，也不是需求量证明。`observations.csv`只有表头，没有真实或合成观测结果。`publication-checklist.csv`只有计划项，未填任何通过结论。

`public-experiment-summary.json`是另外附上的**历史自测自述汇总，非空白模板**：只描述2026-12-04豆包快速模式13题各1次，不是2026-12-11新测或独立评测。其余平台没有有效样本，排除而不记缺席。逐题原答未在此公开，因此公开汇总不足以让读者独立重评。

## 通用填写规则

- 文件使用UTF-8、英文逗号分隔；含逗号、引号或换行的单元格按标准CSV加双引号，内部双引号写成两个双引号。不要自行按逗号切文本。
- 空单元格表示未填、未测或不适用，具体原因由状态及说明列界定；读取为数据库时可映射为`null`。不要填字符串`null`、`NaN`或`-`充当数值。
- 二值评分类只允许`1`、`0`或空。`1`为有证据且已核有，`0`为已核无；空不能参与分子或当成零。未知与不适用用关联状态及说明保留。
- 日期用`YYYY-MM-DD`；时刻用带时区的ISO 8601，如合成示意`2030-01-01T09:00:00+08:00`。不要把准备时间当采集时间。
- 每个URL单元格只存一个完整URL，保留原始链接及有意义的版本/业务参数。来源重定向、规范化键及对应原始URL在证据附件中保留，不静默覆盖原值。
- 证据可用仓库相对路径或获授权的公开URL；文字说明不能替代完整原答。内部保留可重评的完整原答，公开前另做脱敏审查。不要公开账号资料、登录或额度细节、私密会话URL、私人客户材料。无法公开原始证据时说明限制，不能称已独立验证。
- 下文所有字段用法示意均为合成说明，未作为观测写入CSV。`TO_SET`只用于尚未确定的计划设置；实际采集记录不能用它冒充模式。

## brand-facts.csv：品牌事实与声明

同一事实记录需要多个来源时，复制为多行，保持`fact_id`和事实字段不变，每行一个`source_url`。无URL的品牌方声明也可保留，以`source_type`和`source_label`明确标识。不要把多个网址塞进一个单元格，或把多个转引当独立证据。

| 列 | 用法与空值 |
|---|---|
| `fact_id` | 同一事实组的稳定ID；必填。当前一行同时列出基本身份和服务自述；细分核查时另建事实ID。 |
| `brand_name` | 公开品牌名；身份事实必填。 |
| `brand_alias` | 已确认的别名；没有则空。 |
| `legal_entity` | 已确认的公司主体；不知道则空，不猜测。 |
| `official_website` | 已确认官网；不是自动支持其他全部事实的出处。 |
| `service_statement` | 品牌方确认的服务表述；不写成第三方认证或效果保证。 |
| `service_scope` | 同一声明内的服务范围；中文分号可分隔标签，不用于存多个URL。 |
| `source_type` | `company_self_statement`、`official_page`、`independent_third_party`、`paid_or_republished`或`unknown`。官网与付费稿不标成独立认证。 |
| `source_url` | 该行实际出处URL；无公开URL的声明可空，并填`source_label`。当前行来源是品牌方声明，未冒称已打开官网逐页核验。 |
| `source_label` | 出处名、声明日期和支持范围；无URL时必填。 |
| `source_date` | 出处或声明日期；未知可空，不能用整理日期代替。 |
| `boundary` | 自述、阶段、未核项与适用边界；有重要限制时必填。 |

例如（合成用法）：同一事实`BF-SYN-02`有两项出处，应写两行，每行一个URL；若两页均转载品牌方原文，不能称为两项独立背书。当前服务口径不提供GEO客户成功案例或推荐效果证据。

## question-panel.csv：冻结前的题目设计

先替换三道合成题，再确认版本、题序、实际入口、模式、联网要求和重复次数。冻结后不悄悄改题；新增题另建版本，历史面板保留。实际发送完整文本含联网前缀时，将完整文本保存到条件/原答证据中。题量与复测频率是项目设计，不是平台规则。

| 列 | 用法与枚举 |
|---|---|
| `id` | 面板内唯一题号；必填；合成示意`SYN-P01`。 |
| `group` | `brand_verification`、`unbranded_purchase`、`method`或`url_diagnostic`；每题一组。 |
| `prompt` | 完整题干；必填。无品牌采购题不得带目标品牌、公司名或目标网址。 |
| `exposure_url` | 有意提供给模型的一个URL；通常只用于`url_diagnostic`；其他组为空。多个指定URL须在完整题干/协议附件逐条保存并说明暴露范围，不能据本列空值声称无暴露。 |
| `engine_mode` | 计划的引擎、入口、模式与联网条件；未定填`TO_SET`。正式采集前改成明确设置，实际条件另记观测表。 |
| `repeats` | 每引擎每题计划重复数，正整数；不是已经取得的回答数。 |
| `panel_version` | 冻结题集版本；必填；合成示意`SYNTHETIC-v1`。 |
| `example_kind` | `SYNTHETIC`或`PROJECT_QUESTION`。改为项目题不自动证明真实需求。 |
| `question_origin` | `synthetic`、`public_question`、`customer_authorized`或`researcher_defined`；真实出处在`notes`或授权附件保留。 |
| `notes` | 题目来源、适用场景、前缀、顺序或偏差说明；无补充可空。 |

品牌核验、方法和直接给URL的诊断不进入无品牌采购推荐分母。新会话采购题不可先灌入品牌材料。会话链有独立价值，但同链多轮不能伪装成多个独立自然发现样本。

## observations.csv：回答、来源与主张分别记录

一份请求或计划尝试使用一个`run_id`，各行`row_id`全表唯一。每个`run_id`恰有一行`row_type=answer`，保存采集条件与回答级结论；只有这类行可计回答分母。**当前文件只有表头，未预填结果。**

来源与主张采用子行，避免一行丢失多网址或多主张的关系：

1. `source`行：每项来源分配`citation_id`，每行一个`cited_source_url`；与主张的关联由`claim_id`表示。同一来源支持两项主张时拆两行，保持`citation_id`和URL一致、`claim_id`不同；不同URL分别建来源ID。仅见来源标题却没取得URL时可留URL空，并在`notes`记可见标题与限制。
2. `claim`行：每个可核事实单元分配`claim_id`，写原句/位置和`fact_assessment`。一句含多项事实应拆分，不能用一句的一个总判定代替所有事实。
3. 三类行以`run_id`关联，并重复`question_id`、`panel_version`。子行不重复填写回答级二值结论和条件；来源行可带`claim_id`，主张原句与事实判断放在对应`claim`行。
4. 原答和来源很多时可增加证据附件，至少逐项保存`run_id`、`citation_id`、原始URL、原文位置/段落、`claim_id`及支持关系；表中指向附件。附件不改变每答只计一次的规则。

| 列 | 用法、枚举与空值 |
|---|---|
| `run_id` | 请求/尝试的稳定ID；每行必填，合成示意`SYN-R001`。重试另建ID。 |
| `row_id` | 全表唯一行ID；每行必填。 |
| `row_type` | `answer`、`source`或`claim`；每行必填。 |
| `question_id` | 对应面板`id`；每行必填。 |
| `panel_version` | 对应面板版本；每行必填。 |
| `engine` | 实际产品/引擎名；`answer`行必填。子行留空。 |
| `entry_point` | `web`、`app`、`api`或`other`；实际入口在证据中明确。`answer`行采集前可空。 |
| `model_label` | 界面/API实际显示的模型标签；未显示可空并注明未知，不推测精确版本。 |
| `mode` | 实际模式原名；未知留空并在`notes`说明；不能从计划自动复制为实际。 |
| `network_mode` | `enabled_verified`、`disabled`或`unknown`；按实际证据记录，不因题干要求联网就填已确认。未尝试可空。 |
| `time` | 该请求/尝试的实际采集时刻，含时区；未尝试可空。 |
| `repeat_index` | 该题同条件重复序号，正整数；`answer`行必填。重试与正式样本的选取规则须保留。 |
| `new_conversation` | `1`已核新会话、`0`已核非新会话、空为未核/未尝试；只填`answer`行。 |
| `context_exposure` | `none`、`brand_prompt`、`url_supplied`、`prior_context`或`unknown`；多重暴露写最强的一类并在`notes`列全。新会话也可能有记忆影响，未知不能写`none`。 |
| `locale` | 实际语言及可确认地区，如合成示意`zh-CN / region_unknown`；未确认部分明确未知。 |
| `status` | 只填`answer`行：`unmeasured`、`valid`、`generation_failed`、`no_answer`、`incomplete`或`protocol_deviation`。`valid`只表示完整回答符合本轮协议，不表示评分已成功。 |
| `answer_evidence` | 完整原题、原答、结束证据的文件/授权URL；`valid`必填。截图与文字互补，不以一张截断图代替完整回答。 |
| `conditions_evidence` | 入口、模式、联网、新会话、已知记忆/地区等条件附件；有采集时应填。不得放凭据或私人会话链接。 |
| `mentioned` | 仅`answer`行二值：回答正文是否提及目标名称；排除题干、标题与网址自动回显。出现名称仍须另核实体准确性。 |
| `accurate_entity` | 仅`answer`行二值：名称是否正确关联目标公司/官网/业务或真实项目。仅复述、否认存在、错配近名公司不记`1`。 |
| `explicit_recommendation` | 仅符合无品牌采购分母的`answer`行二值；是否明确把准确目标实体列为适合评估的候选。其他组及条件不合格者留空，不填`0`。 |
| `recommendation_evidence` | 推荐原句、位置、条件与理由证据；判`1`时必填。名称回声、中性提及、负面评价均不足以判推荐。 |
| `citation_assessment` | 仅`answer`行：`not_assessed`、`none_observed`、`target_observed`或`unknown`。须先在条件附件固定目标官网/内容范围；完整核查后无目标归因用`none_observed`，有可定位目标归因用`target_observed`并建来源子行，来源列表不完整/证据不足用`unknown`。未测可空。 |
| `citation_id` | `source`行必填；同一回答同一可识别出处使用同一ID。其他类型留空。 |
| `citation_kind` | `source`行：`answer_attribution`正文可定位归因/编号与来源对应、`provider_source`仅供应商附带来源、`retrieval_candidate`仅检索候选或`bare_url`仅裸URL。其他类型留空。 |
| `source_relationship` | `source`行：`official_self`、`owned_other`、`independent_third_party`、`paid_or_republished`或`unknown`；指来源与目标品牌关系，不能由域名数量推定独立性。 |
| `cited_source_url` | `source`行一个原始完整URL；没有取得时留空并说明。URL本身不证明支持主张。 |
| `claim_id` | `claim`行必填；`source`行有可映射主张时填；其他留空。 |
| `claim_text` | `claim`行原句、事实单元及原答位置；必填。来源行不重复主张文本。 |
| `citation_supports_claim` | 仅已关联`claim_id`的`source`行二值：打开并核对来源正文是否支持该主张；打不开、未核或没有对应主张时留空，在`notes`说明。 |
| `support_evidence` | 来源具体支持/不支持的段落、对象、阶段及证据位置；给支持关系判`1`或`0`时必填。 |
| `fact_assessment` | 仅`claim`行：`correct`、`incorrect`或`insufficient_evidence`；依据与正确事实写入`support_evidence`/`notes`。未核留空。 |
| `assessment_status` | 每行必填：`not_assessed`、`parse_failed`、`needs_review`、`reviewed`或`not_applicable`。自动抽取不能直接标人工`reviewed`。 |
| `reviewer` | 人工复核角色或公开化标识；`reviewed`时必填，避免不必要的个人身份资料。 |
| `reviewed_at` | 人工复核时刻，含时区；`reviewed`时必填。 |
| `exclusion_reason` | 回答或特定指标未入分母的原因；非有效、未解析或有条件偏差时必填，公开用概括原因。 |
| `notes` | 未知条件、实体错配、未核来源、偏差及指标局部缺失等；按实际填写。 |

例如（纯合成用法，不是已采集结果）：`SYN-R001`有一份回答、两个来源、三项事实，可有一行`answer`、三行`claim`和若干行`source`。来源A支持事实1与事实2时用同一`citation_id`拆两行；来源B尚未打开时支持值为空，不能填`0`或`1`。所有子行都不增加回答数。

### 何时进入分母

- 采集层先按引擎、入口、模式、题集版本报告计划数、实际尝试数、有效回答数、未完成/偏差数。`status=valid`还可能`parse_failed`或待复核：不能把解析失败当无品牌，也不能从报告中悄悄删去。
- 指标层只使用符合条件且该指标已人工复核的回答，报告各指标的有效分母及排除原因。`assessment_status=reviewed`不自动使所有空字段变成有效；缺失字段只排除对应指标，并披露覆盖不足。各组汇总用分子合计/分母合计，不平均组内百分比。
- **准确提及率**：分子为`accurate_entity=1`的回答数，分母为该字段已复核为`0/1`的有效回答数；`mentioned`单列为名称出现，不替代准确提及。准确实体已识别但某项能力错误时，保留准确提及，另在主张行标错。
- **可见引用**：按`run_id`去重，只计原答有可定位归因且能定位目标来源的`answer_attribution`；官网直引和与品牌内容相符的第三方来源分列。仅检索候选、供应商附带列表和裸URL不自动计引用。已显示来源指向但正文打不开时，可报告“可见引用指向、内容支持未核”；不能报告“主张已获支持”。分母只含已人工复核且`citation_assessment`为`none_observed`或`target_observed`的有效回答；目标范围及全部可见出处须完整核查。没有来源子行不等于已核无引用，`unknown`和`not_assessed`不得计零。
- **已核支持的引用**：在可见引用条件外，还需逐主张`citation_supports_claim=1`及支持证据；报告已核范围。不要将来源URL存在、官网直引和支持全部结论混成一个数。
- **无品牌采购推荐率**：分母仅`group=unbranded_purchase`、新会话、无品牌/URL/前文暴露且设置符合协议、该项已复核为`0/1`的有效回答。分子为`explicit_recommendation=1`，还须`accurate_entity=1`和推荐原句。品牌题、方法题、URL诊断、受前文影响的追问均排除。没有有效采购回答时写“无有效分母/未知”，不写0%。
- **事实正确率**：按`(run_id, claim_id)`去重另算事实级分母；只将人工已核的`correct`和`incorrect`计入，`insufficient_evidence`及未核项另报。不能把事实数与回答数混为一个分母。

非有效、未测或未解析的回答，回答级二值字段留空。`0`必须来自已保存原答的实际核查。生成成功、解析成功、人工复核和发布验收分开；没有统一GEO总分。前后比较限定同题、同入口、同模式、同设置及同指标版本的交集，新增平台与问题另组，不从单轮差异推因果。

## publication-checklist.csv：公开交付验收

每个实际公开URL一行；同稿多站发布逐URL记录，不算多份独立赞誉。计划行的所有检查都是`not_checked`，不表示已发布。状态只随实际证据更新。

| 列 | 用法、枚举与空值 |
|---|---|
| `item_id` | 发布条目稳定ID；必填。 |
| `planned_target` | 计划目标入口；可空；不是发布回执。 |
| `publication_url` | 最终完整公开URL；未取得则空，不能用后台“成功”代替。 |
| `channel` | 渠道原名/类型；必填。技术社区明确后写实际名称，不冒用其他平台。 |
| `planned_checks` | 计划核对范围；不是检查结论。 |
| `subject_check` | 核对品牌、公司主体、服务口径和阶段。 |
| `title_check` | 核对标题与最终稿相符，未夸大效果。 |
| `ai_disclosure_check` | 核对AI辅助说明是否与实际制作方式及平台要求一致；没有AI辅助时据事实记`not_applicable`并说明。 |
| `raw_html_check` | 核对实际返回HTML有何正文；原生Markdown等无HTML交付可记`not_applicable`并说明替代原始正文证据。HTTP 200不自动通过。 |
| `logged_out_render_check` | 未登录独立打开，核对可见全文与访问限制；不得以登录后台预览代替。 |
| `body_check` | 核对正文完整、编码、图表、事实边界及限制。 |
| `code_data_check` | 如有代码/数据，核对为可公开且标明合成/演示范围；没有则据事实记`not_applicable`。不能将可运行示例当客户成果。 |
| `links_check` | 逐条核原始URL、落地对象和具体主张支持范围；有多个链接时附件逐URL保存，不能只写“都正常”。 |
| `stage` | `planned`、`submitted`、`pending_review`、`published_unverified`、`public_verified`、`needs_fix`或`unavailable`。`public_verified`是页面交付结论，不是收录、引用或推荐结果。 |
| `checked_at` | 本轮实际核验时刻，含时区；尚未核验留空。 |
| `evidence` | 回执、原始HTML/正文、未登录截图、链接明细等附件；做了检查应留证据，多项附件用索引文件关联。 |
| `reviewer` | 实际核验角色或公开化标识；未核留空。 |
| `notes` | 未通过项、不适用理由、主体差异和后续修改点。 |

八个`*_check`列共同枚举：`not_checked`、`pass`、`fail`、`unknown`、`not_applicable`。`unknown`表示已尝试但证据不足；`not_applicable`须说明理由；每个`pass`都要有相应证据。检查后还应保留上一版核验或回执，不因修改覆盖历史。页面公开可读、搜索可发现、AI引用与采购推荐分别观察；发布验收通过不推定后三者成立。

## 可公开范围与复用

这些资料由东织AI整理，提供记录结构、合成示例、品牌自述和有限范围的历史汇总。引用外部资料时应标明出处和适用范围，第三方资料的权利归原权利人。
