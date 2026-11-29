# USCR — Universal Structure & Consciousness Research

> 宇宙基础结构与意识属性形成研究

USCR 是一个探索性、可证伪的跨学科研究项目，研究基础结构、环境及其相互作用是否可能形成新的系统结构与属性，并进一步讨论其中某些属性是否符合明确的意识判据。

**项目立场：研究假说，而非宣称结论。** 本项目不预设宇宙基础结构本身就是意识，也不把复杂性、信息处理、刺激响应或自组织直接等同于意识。

## 当前状态

- 当前研究文档阶段：v1.9（独立可证伪性与经验验证方案开发分支，尚非正式发布）
- 可执行模型与 Python 包：0.4.0；新增每个维度的可及性 A 输出，方程与默认参数不变
- 研究状态：概念与计算框架探索；尚无本项目自己的经验验证数据
- 当前重点：功能模型的可检验性、证据层级审查、理论竞争预测、文献综述可复现性与出版合规

## v1.9 研究设计增量

- [v1.9 独立可证伪性与经验验证方案](docs/research/v1.9-falsifiability-and-validation-plan.md)
- 将 H1-A–H1-D 与 H2-A–H2-C 分别登记，并要求与同层竞争解释比较。
- 将功能模型验证（Programme A）与本体论／现象桥接验证（Programme B）严格分开。
- 当前仅完成研究设计；没有本项目经验数据、伦理批准、已注册实验或外部同行评审。

## 核心研究问题

1. 是否存在可跨不同物理系统描述的普遍基础结构？
2. 基础结构与外部环境如何相互作用，是否会形成特定结构或属性？
3. 特定结构—环境组合是否会使新的系统属性出现？
4. 若某种属性出现，哪些可检验判据能够判断它是否属于意识？
5. 大脑是否为意识的必要条件，还是意识与现实交互的一种实现媒介？

## 非预设意识原则

基础结构、环境、相互作用及其产生的结构，在得到充分定义和证据前均使用中性术语。只有在观察到某种属性后，才根据事先明确的判据讨论它是否符合意识定义。

## 研究纪律

- 将原始哲学假说、后续模型假设、模拟结果与经验结论分层记录。
- 同时保留支持证据、反面证据及竞争性解释。
- 区分行为复杂性、信息处理、环境响应、生命活动与主观体验。
- 每项可检验假说必须给出可观测预测、反例条件和失败标准。
- 不以“尚不能识别”作为免疫反证的理由。
- 不因实验失败而临时增加未预先说明的隐藏条件。
- 涉及人类参与者的研究必须经过适当伦理审查、知情同意和风险保护。
- 外部文献在核验作者、题名、出版信息和 DOI 后方可进入正式书目。

## 数值模型：个体功能呈现代理

模型把瞬时可及性、能力储备和支持结构分开，输出归一化的功能呈现代理值。它不模拟主观体验，不测量意识，也不检验宇宙意识基础假说。

- [模型说明与边界](docs/experiments/presentation-model-v0.1.md)
- [模型架构](docs/architecture/model-architecture.md)
- [嵌套模型比较](docs/experiments/model-comparison.md)
- [呈现聚合规则敏感性](docs/experiments/aggregation-sensitivity.md)
- [参数敏感性分析](docs/experiments/parameter-sensitivity.md)

v0.4 在轨迹、CSV 和摘要中分别导出可及性 A、能力 C、结构 S 与呈现代理 P。v0.3 提供三种可选呈现聚合规则：乘法、加法平均、最小值瓶颈。默认保留乘法规则以兼容早期模型，但不将其视为自然定律。v0.5 数学审计表明，仅凭一个标量呈现输出不能独立识别 C、S、A 三个潜变量；更换聚合规则也不会增加观测信息。

### 运行

Python 3.10+，运行时仅使用标准库。可从仓库根目录安装：

~~~bash
python -m pip install .
~~~

命令行运行示例：

~~~bash
python -m models.presentation_model --outdir outputs --replicates 100 --steps 120 --seed 20261129 --revision "$(git rev-parse HEAD)"
python -m models.aggregation_analysis --out outputs/aggregation_comparison.csv --steps 120 --revision "$(git rev-parse HEAD)"
python -m models.sensitivity_analysis --out outputs/sensitivity.csv --steps 120 --revision "$(git rev-parse HEAD)"
python -m models.model_comparison --out outputs/model_comparison.csv --steps 120 --revision "$(git rev-parse HEAD)"
python -m models.identifiability_audit --out outputs/identifiability_audit.json
python -m models.measurement_scheme_audit --out outputs/measurement_scheme_audit.json
python -m models.global_sensitivity_screen --out outputs/global_sensitivity_screen.csv --steps 120 --trajectories 20 --seed 20261129 --relative-range 0.2 --revision "$(git rev-parse HEAD)"
python -m unittest discover -s tests -v
~~~

所有参数和情景均为说明性设计值，尚未通过经验数据拟合。重复模拟范围不是总体置信区间。模型不是临床工具、意识检测器，也不能作为意识死后延续与否的证据。

## 理论、文献与操作化

- [概念框架论文草稿（内部审阅版）](docs/publication/conceptual-framework-manuscript.md)
- [概念框架中文摘要](docs/publication/abstract-zh.md)
- [论文投稿准备清单](docs/publication/manuscript-readiness.md)
- [宇宙层级假说的可检验性与反证规则](docs/falsification/universe-level-hypothesis.md)
- [术语定义](docs/theory/definitions.md)
- [理论到模型的桥接图](docs/theory/theory-to-model-bridge.md)
- [核心假说与边界](docs/theory/core-hypotheses.md)
- [竞争性解释](docs/theory/competing-models.md)
- [操作化与候选指标](docs/theory/operationalization.md)
- [v0.4 操作化矩阵](docs/experiments/operationalization-matrix-v0.4.md)
- [v0.5 可识别性与数学审计](docs/analysis/identifiability-audit-v0.5.md)
- [v0.6 测量方案与局部秩审计](docs/analysis/measurement-scheme-audit-v0.6.md)
- [v0.7 随机化参数敏感性筛查](docs/analysis/global-sensitivity-screen-v0.7.md)
- [v0.8 本体论比较矩阵](docs/theory/ontological-comparison-matrix-v0.8.md)
- [v0.8 桥接原则与可证伪性审计](docs/theory/bridge-principle-audit-v0.8.md)
- [v0.9 文献综述协议](docs/literature/scoping-review-protocol-v0.9.md)
- [v0.9 文献提取模板](docs/literature/record-extraction-template-v0.9.csv)
- [v0.9 筛选决策日志模板](docs/literature/screening-decision-log-template-v0.9.csv)
- [v1.0 内部批判性审查](docs/publication/internal-critical-review-v1.0.md)
- [v1.1 内部批判性审查（含 AI 政策）](docs/publication/internal-critical-review-v1.1.md)
- [v1.0 投稿准备清单](docs/publication/submission-readiness-checklist-v1.0.md)
- [v1.1 投稿准备清单（含 AI 政策）](docs/publication/submission-readiness-checklist-v1.1.md)
- [v1.1 AI使用溯源记录](docs/publication/ai-use-provenance-v1.1.md)
- [v1.2 文献证据审查](docs/literature/evidence-audit-v1.2.md)
- [v1.2 研究问题登记表](docs/analysis/research-question-register-v1.2.md)
- [v1.2 定向文献检索日志](docs/literature/search-log-v1.2.md)
- [v1.3 本体论与桥接原则审计](docs/theory/ontology-bridge-audit-v1.3.md)
- [v1.3 核心命题拆分登记册](docs/theory/claim-decomposition-v1.3.md)
- [v1.3 可执行模型与输出审计](docs/analysis/model-output-audit-v1.3.md)
- [v1.3 期刊政策与适配审查](docs/publication/journal-policy-audit-v1.3.md)
- [v1.4 发布阻塞项审计](docs/governance/release-blocker-audit-v1.4.md)
- [v1.5 v0.4.0 可及性输出审计](docs/analysis/model-output-audit-v1.5.md)
- [v1.6 期刊适配排序](docs/publication/venue-fit-ranking-v1.6.md)
- [v1.7 期刊政策纠正与投稿条件](docs/publication/venue-fit-correction-v1.7.md)
- [v1.8 人类作者重写与投稿工作簿](docs/publication/human-authorship-workbook-v1.8.md)
- [v1.1 期刊政策与适配审查](docs/publication/journal-policy-audit-v1.1.md)
- [v0.5 聚合结构比较](docs/analysis/aggregation-structure-comparison-v0.5.md)
- [理论比较协议](docs/methodology/theory-comparison-protocol-v0.4.md)
- [预注册模板](docs/methodology/preregistration-template-v0.4.md)
- [感知任务操作化示例](docs/methodology/worked-example-perception.md)
- [研究路线与阶段门槛](docs/experiments/research-roadmap.md)
- [文献综述方法](docs/literature/review-methodology.md)
- [初始文献检索记录](docs/literature/initial-search-log.md)
- [初始证据矩阵与核验书目](docs/literature/evidence-matrix.md)

## 假设、治理与发布

- [研究协议](docs/methodology/research-protocol.md)
- [假设登记册](docs/governance/assumptions-register.md)
- [模型决策日志](docs/governance/decision-log.md)
- [限制与风险](docs/governance/limitations-and-risks.md)
- [发布政策](docs/governance/release-policy.md)
- [发布就绪清单](docs/governance/release-readiness.md)
- [许可与署名待决事项](docs/governance/license-and-attribution-decision.md)
- [验证清单](docs/experiments/validation-checklist.md)
- [贡献规范](CONTRIBUTING.md)
- [版本记录](CHANGELOG.md)

## License and citation

The software is distributed under the MIT License; see [LICENSE](LICENSE). Citation metadata is provided in [CITATION.cff](CITATION.cff). The package remains Pre-Alpha (0.4.0), and a reproducible software release does not imply empirical validation of the model or the project's broader hypotheses.

## 发布原则

软件测试通过只说明指定的软件属性得到验证，不代表模型具有经验效度，更不代表哲学假说得到证明。正式发布前必须核实 CI 结果、版本一致性、可复现命令、文档边界和变更记录。重要理论修改通过独立分支与审阅流程处理，不覆盖原始假说。
