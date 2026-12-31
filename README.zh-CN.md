# Awesome Enterprise Ontology [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

[English](README.md)

> 你的 ontology 能对 agent 说“不”吗？这里收集让 AI agent 理解并遵守企业业务规则的平台、标准、工具和研究。

<img src="assets/four-questions.svg" alt="以退款为例，评估企业 ontology 的四个问题。含义：什么是退款？规则：什么时候允许退款？动作：怎么执行，什么会拦住它？证据：结果对不对？" width="100%">

大多数叫“ontology”的产品只回答第一个问题：退款是什么意思。能回答第二个的更少。下面的对比表列出谁走得更远。

## 我该选哪个？

| 你想做什么 | 从这里开始 | 原因 |
|---|---|---|
| 读代码理解概念 | [Operational Ontology](https://github.com/gura105/operational-ontology) | 小型 TypeScript 参考实现：已发货的订单，人和 agent 都不能取消 |
| 从数据仓库起草 ontology | [NVIDIA Auto Ontology](https://github.com/NVIDIA/auto-ontology) | 利用 schema、元数据和查询历史 |
| 从文档和文件起草 ontology | [Ontology Anything](https://github.com/gogoymh/ontology-anything) | 支持多种格式，每条事实保留来源 |
| 留在 Databricks 上 | [OntoBricks](https://github.com/databrickslabs/ontobricks) 或 [Unity Ontology](https://github.com/unitycatalog/unitycatalog/blob/ontology/docs/usage/ontology.md) | OntoBricks 已有规则和类动作；Unity Ontology 的开源版还是原型 |
| 自托管，并查询某一天的事实 | [Utopia](https://github.com/deeplethe/utopia) | 同时记录事实何时成立、系统何时得知 |
| 决定谁有权行动 | [OPA](https://github.com/open-policy-agent/opa)、[Cedar](https://github.com/cedar-policy/cedar) 或 [OpenFGA](https://github.com/openfga/openfga) | ontology 说明什么是退款，它们决定谁能退款 |
| 避免厂商锁定 | [Apache Ossie](https://github.com/apache/ossie)、[OWL](https://www.w3.org/TR/owl2-overview/) 和 [SHACL](https://www.w3.org/TR/shacl/) | 定义和约束的开放格式 |
| 复用金融模型 | [FIBO](https://github.com/edmcouncil/fibo) | 由 EDM Council 维护 |

## 能行动，还是只能描述？

### 商业平台

| | 规则 | 模型中的动作 | 开放格式 | 状态 |
|---|---|---|---|---|
| [Palantir Foundry](https://www.palantir.com/docs/foundry/ontology/core-concepts) | 动作规则、提交条件 | ✅ [Action types](https://www.palantir.com/docs/foundry/action-types/overview/) | [JSON 导出](https://www.palantir.com/docs/foundry/ontology-manager/export-import/)，schema 可能变化 | 可用 |
| [Microsoft Fabric IQ](https://learn.microsoft.com/en-us/fabric/iq/ontology/overview) | 自然语言规则 | ➖ 未列为核心概念 | RDF、Turtle、OWL | 预览 |
| [Snowflake Business Ontology](https://docs.snowflake.com/en/user-guide/snowflake-horizon/business-ontology) | Policy 节点 | ❌ 文档说明预览版不含 | 未列出 | 预览 |

### 开源项目

| | 规则 | 模型中的动作 | 开放格式 | MCP |
|---|---|---|---|---|
| [Operational Ontology](https://github.com/gura105/operational-ontology) | 每个动作有前置条件 | ✅ 带审计日志和回写 | 未列出 | ✅ |
| [foundry-ontology-open](https://github.com/cloudbadal007/foundry-ontology-open) | 校验规则 | ✅ 带审计日志 | 导出 OWL、SHACL | ✅ 可执行动作 |
| [OntoBricks](https://github.com/databrickslabs/ontobricks) | SWRL、决策表、SHACL | ✅ 类上可挂 Databricks 作业和函数 | OWL、R2RML、SHACL | ✅ |
| [Semantica](https://github.com/semantica-agi/semantica) | 规则引擎、SHACL | ➖ 策略关口和决策记录 | OWL、SHACL、SKOS、PROV-O | ✅ |
| [Context Ontology Accelerator](https://github.com/aws/context-ontology-accelerator) | 基于规则的校验 | ➖ README 未说明 | SPARQL | ✅ |
| [Utopia](https://github.com/deeplethe/utopia) | 本体公理 | ❌ 执行关口在路线图上 | 未列出 | ✅ 写入仅为提议 |
| [Unity Ontology](https://github.com/unitycatalog/unitycatalog/blob/ontology/docs/usage/ontology.md)（原型） | 写在页面里 | ➖ 文档未提及 | 导入 RDF、OWL；导出 Turtle | ✅ |
| [Helix Foundry](https://github.com/HelixDB/helix-foundry) | ➖ README 未说明 | ➖ README 未说明 | 未列出 | ✅ |
| [NVIDIA Auto Ontology](https://github.com/NVIDIA/auto-ontology) | ➖ README 未说明 | ❌ MCP 工具为只读 | 未列出 | ✅ 只读 |

✅ 有文档说明 · ➖ 在链接页面未找到，不代表一定没有 · ❌ 项目自己说明没有或尚未支持

依据 2026 年 12 月的公开文档整理，未经实测。发现错误请附上链接[提交更正](https://github.com/opensilex-ai/awesome-enterprise-ontology/issues/new?template=correction.yml)，我们会修改。

## 目录

- [新锐项目](#新锐项目)
- [最新论文](#最新论文)
- [企业平台](#企业平台)
- [开源 ontology 与上下文层](#开源-ontology-与上下文层)
- [从数据构建 ontology](#从数据构建-ontology)
- [语义层](#语义层)
- [目录与元数据](#目录与元数据)
- [面向 agent 的知识图谱](#面向-agent-的知识图谱)
- [策略与授权](#策略与授权)
- [标准](#标准)
- [可复用的 ontology](#可复用的-ontology)
- [建模与校验工具](#建模与校验工具)
- [图数据库与推理](#图数据库与推理)
- [评测](#评测)
- [论文](#论文)
- [学习资料](#学习资料)

## 新锐项目

由脚本每周两次自动挑选，**未经人工审核**：创建不到六个月、尚未收入下方列表的 ontology 项目。运行代码前请自行检查。

| 仓库 | Star | 创建日期 |
|---|---|---|
| [yuezhiai/jonex](https://github.com/yuezhiai/jonex) | 2.4k | 2026-07-19 |
| [sharptoolbox/ontology-driven-dev](https://github.com/sharptoolbox/ontology-driven-dev) | 626 | 2026-08-30 |
| [FengZhenfei/carrel](https://github.com/FengZhenfei/carrel) | 431 | 2026-09-28 |
| [utopian-yuan/ontology-book](https://github.com/utopian-yuan/ontology-book) | 186 | 2026-11-20 |
| [NingyuSUN/bioai-evidence-validator](https://github.com/NingyuSUN/bioai-evidence-validator) | 149 | 2026-09-17 |
| [jesstalisman-ia/intentional-arrangement-skos](https://github.com/jesstalisman-ia/intentional-arrangement-skos) | 129 | 2026-08-06 |

## 最新论文

arXiv 上标题含 ontology、且提到 agent 或企业的最新论文，同样由脚本挑选。

- 2026-12-30 [Does the Decision Change When the Agent Does? A Shared Decision Ontology for LLM Agents](https://arxiv.org/abs/2612.48057)
- 2026-12-29 [Semantic-Agent: A Framework for Ontology Engineering with LLM-based Agents](https://arxiv.org/abs/2612.47277)
- 2026-12-22 [maPO-Exec: An Execution Ontology for Efficient Multi-Agent Plan Execution and Fault Diagnosis](https://arxiv.org/abs/2612.38064)
- 2026-12-22 [The Ontology Bound: Measuring What Evaluations of Enterprise LLM Agents Can Detect](https://arxiv.org/abs/2612.40776)
- 2026-12-21 [OGen: Ontology-Grounded Generative UI in Enterprise Design Systems via Knowledge Graphs](https://arxiv.org/abs/2612.34248)
- 2026-12-16 [An Ontology-Guided Policy Compiler for Verifiable Agentic Security Operations](https://arxiv.org/abs/2612.26294)
- 2026-12-16 [FinDO: A Point-in-Time Financial Decision Ontology for Quantitative Research Agents](https://arxiv.org/abs/2612.25869)
- 2026-12-14 [Ontology-Guided Memory for Consequence-Aware Visual Task Planning](https://arxiv.org/abs/2612.21501)

## 完整列表

GitHub 项目按 star 排序，更新于 2026-12-31。star 反映关注度，不代表质量。

### 企业平台

- [Palantir Foundry Ontology](https://www.palantir.com/docs/foundry/ontology/overview/)：把数据映射为对象和关系，并通过 action type 和函数修改它们的运营层。
- [Databricks Unity Ontology](https://www.databricks.com/blog/introducing-unity-ontology-open-governed-context-layer-enterprise-ai)：Unity Catalog 中的上下文层，结合人工维护的页面和自动学习的片段，通过 MCP 提供给 agent。
- [Microsoft Fabric IQ](https://learn.microsoft.com/en-us/fabric/iq/overview)：Fabric 的工作负载，把业务 ontology 绑定到 OneLake 数据，为 agent 提供依据。
- [Snowflake Business Ontology](https://docs.snowflake.com/en/user-guide/snowflake-horizon/business-ontology)：Horizon Catalog 中受治理的业务定义，绑定到语义视图和其他资产。

### 开源 ontology 与上下文层

- [NVIDIA Auto Ontology](https://github.com/NVIDIA/auto-ontology) ★21.2k：从 schema、元数据和查询历史起草 ontology，再提供给 agent。
- [Semantica](https://github.com/semantica-agi/semantica) ★15.2k：图原生语义层，带决策记录、规则和 PROV-O 来源追溯。
- [Utopia](https://github.com/deeplethe/utopia) ★8.3k：可自托管的企业世界模型，基于 PostgreSQL 上的双时态知识图谱。
- [Unity Catalog](https://github.com/unitycatalog/unitycatalog) ★4.5k：面向数据与 AI 的开放目录。Unity Ontology 原型在 `ontology` 分支。
- [Helix Foundry](https://github.com/HelixDB/helix-foundry) ★2.9k：把数据库、SaaS 和文档整合成一个 ontology，每条事实可追溯来源。
- [Context Ontology Accelerator](https://github.com/aws/context-ontology-accelerator) ★1.6k：AWS 的语义上下文层，结合知识图谱、形式化 ontology 和规则。
- [OntoBricks](https://github.com/databrickslabs/ontobricks) ★699：用 OWL、SHACL 和 R2RML 在 Databricks 表上构建知识图谱。
- [Auto Ontology MCP](https://github.com/gogoymh/auto-ontology-mcp) ★676：独立开发的 MCP server，把 ontology 和事实存成可供助手查询的库。
- [qOntology](https://github.com/qiantongtech/qOntology) ★643：面向企业治理的本体工程平台，基于语义网标准。
- [ClickHouse Loom](https://github.com/ClickHouse/loom) ★414：面向编程智能体的自托管上下文服务器：团队词汇表中的每个术语带有使用说明和经代码索引校验的代码引用，代码变更时标记该术语，并可导出为 YAML 文件，通过 pull request 规划和应用。
- [SelfGraph](https://github.com/hydra-db/selfgraph) ★393：面向 agent 的带版本上下文图谱，可搭配任意图数据库。
- [Operational Ontology](https://github.com/gura105/operational-ontology) ★248：极简可读的参考实现，写入必须经过 action，带审计和回写。
- [Palantir OSDK for TypeScript](https://github.com/palantir/osdk-ts) ★135：基于 Foundry ontology 开发应用的客户端库。
- [foundry-ontology-open](https://github.com/cloudbadal007/foundry-ontology-open) ★130：独立的 Python 实现，仿 Foundry 式 ontology，支持导出 OWL 和 SHACL。
- [Palantir MCP](https://github.com/palantir/palantir-mcp) ★22：Palantir 官方 MCP server。
- [OpenOntologyAgent](https://github.com/OntoForgeLab/OpenOntologyAgent) ★1：多个智能体基于同一版本的业务本体生成交互式网页应用，并按本体中的规则核验业务结果。

### 从数据构建 ontology

- [Ontology Anything](https://github.com/gogoymh/ontology-anything) ★2.0k：从文档、表格、代码和音视频中抽取符合 schema 的 ontology，每条事实带来源。
- [EvoOntology](https://github.com/ruc-datalab/EvoOntology) ★1.5k：以 Claude Code / Codex 插件形式，为数据 agent 建立并演化本体层。
- [OntoGPT](https://github.com/monarch-initiative/ontogpt) ★1.1k：基于 LLM 的结构化知识抽取，包含 SPIRES 方法。
- [OntoSmith](https://github.com/Dongbumlee/ontosmith) ★373：从文档构建知识图谱，每条事实经过把关并可追溯证据。
- [DeepOnto](https://github.com/KRR-Oxford/DeepOnto) ★339：用深度学习和语言模型做本体工程。
- [OntoPOC](https://github.com/Longado/ontopoc) ★202：在团队数据和回答问题的 AI 之间设置人工确认关口。
- [Meta Ontology Lean](https://github.com/gogoymh/meta-ontology-lean) ★99：用 Lean 证明器检查不同团队 ontology 之间的映射。

### 语义层

- [Cube](https://github.com/cube-js/cube) ★21.8k：面向 AI、BI 和嵌入式分析的语义层。
- [WrenAI](https://github.com/Canner/WrenAI) ★18.7k：通过开放上下文层，为 agent 提供受治理的 text-to-SQL。
- [MetricFlow](https://github.com/dbt-labs/metricflow) ★2.0k：dbt Labs 出品，用代码定义和维护指标。
- [Ontology2SQL](https://github.com/deeplethe/ontology2sql) ★49：基于 ontology 的 text-to-SQL，在 BIRD Mini-Dev 上评测。

### 目录与元数据

- [OpenMetadata](https://github.com/open-metadata/OpenMetadata) ★16.2k：元数据平台，含业务语义、血缘和 MCP server。
- [DataHub](https://github.com/datahub-project/datahub) ★13.2k：面向数据和 AI 的元数据与上下文平台。
- [Apache Atlas](https://github.com/apache/atlas) ★2.2k：Hadoop 及其他平台的元数据管理与治理。

### 面向 agent 的知识图谱

- [GraphRAG](https://github.com/microsoft/graphrag) ★37.6k：微软的图检索增强生成。
- [Cognee](https://github.com/topoteretes/cognee) ★34.3k：基于图和向量的 agent 记忆。
- [Graphiti](https://github.com/getzep/graphiti) ★34.1k：面向 agent 的实时知识图谱。
- [Neo4j GraphRAG for Python](https://github.com/neo4j/neo4j-graphrag-python) ★1.4k：Neo4j 的 GraphRAG 库。
- [agentic-graphrag](https://github.com/ontogr/agentic-graphrag) ★213：连接企业知识、对话和决策轨迹的上下文图谱。

### 策略与授权

- [ODRL](https://www.w3.org/TR/odrl-model/)：W3C 的许可、禁止和义务模型。
- [Open Policy Agent](https://github.com/open-policy-agent/opa) ★12.7k：通用策略引擎。
- [OpenFGA](https://github.com/openfga/openfga) ★6.4k：受 Google Zanzibar 启发的关系型授权。
- [Cedar](https://github.com/cedar-policy/cedar) ★2.0k：授权策略语言与引擎。
- [OpenAPPA](https://github.com/archestra-ai/OpenAPPA) ★1.7k：面向 agent 的确定性护栏。

### 标准

- [RDF 1.1](https://www.w3.org/TR/rdf11-primer/)：图数据模型，是下列 W3C 标准的基础。
- [OWL 2](https://www.w3.org/TR/owl2-overview/)：描述类、属性和公理的本体语言。
- [SHACL](https://www.w3.org/TR/shacl/)：校验图数据的约束语言。
- [SKOS](https://www.w3.org/TR/skos-reference/)：术语表、分类和叙词表。
- [PROV-O](https://www.w3.org/TR/prov-o/)：来源追溯：什么由哪个活动和主体产生。
- [R2RML](https://www.w3.org/TR/r2rml/)：关系数据库到 RDF 的映射。
- [SPARQL 1.1](https://www.w3.org/TR/sparql11-query/)：RDF 查询语言。
- [Apache Ossie (incubating)](https://github.com/apache/ossie) ★3.1k：交换语义模型和 ontology 的厂商中立格式。是否应该[描述 action](https://datalakehousehub.com/blog/ossie-actions-describe-not-execute-agents/) 仍在讨论。

### 可复用的 ontology

- [Schema.org](https://github.com/schemaorg/schemaorg) ★6.4k：组织、产品、订单和 action 的通用词汇。
- [FIBO](https://github.com/edmcouncil/fibo) ★869：EDM Council 的金融行业业务本体。
- [Brick](https://github.com/BrickSchema/Brick) ★424：楼宇及设备的元数据模型。
- [BFO 2020](https://github.com/BFO-ontology/BFO-2020) ★265：基本形式本体，ISO/IEC 21838-2 的顶层本体。
- [gist](https://github.com/semanticarts/gist) ★254：Semantic Arts 出品，精简的企业上层本体。

### 建模与校验工具

- [RDFLib](https://github.com/RDFLib/rdflib) ★2.6k：Python 的 RDF 库。
- [Protégé](https://github.com/protegeproject/protege) ★1.7k：桌面本体编辑器。
- [LinkML](https://github.com/linkml/linkml) ★763：用 YAML 建模，再生成 JSON Schema、OWL、SHACL 和 Pydantic。
- [WIDOCO](https://github.com/dgarijo/Widoco) ★413：为本体生成文档页面。
- [pySHACL](https://github.com/RDFLib/pySHACL) ★393：Python 的 SHACL 校验器。
- [ROBOT](https://github.com/ontodev/robot) ★342：自动化本体工作流的命令行工具。
- [Owlready2](https://github.com/pwin/owlready2) ★234：Python 的面向本体编程。
- [ohi](https://github.com/NeverBlink-OSS/ohi) ★171：查找和下载 ontology，并校验、转换 LinkML schema 的命令行工具。

### 图数据库与推理

- [TypeDB](https://github.com/typedb/typedb) ★4.6k：带推理的强类型数据库。
- [TerminusDB](https://github.com/terminusdb/terminusdb) ★3.5k：带 Git 式版本控制的知识图谱数据库。
- [Oxigraph](https://github.com/oxigraph/oxigraph) ★2.1k：用 Rust 编写的 SPARQL 数据库。
- [Apache Jena](https://github.com/apache/jena) ★1.5k：Java 框架与三元组存储。
- [Ontop](https://github.com/ontop/ontop) ★1.1k：把关系数据库当作虚拟知识图谱查询，无需复制数据。
- [Eclipse RDF4J](https://github.com/eclipse-rdf4j/rdf4j) ★431：Java 的 RDF 框架。

### 评测

- [tau2-bench](https://github.com/sierra-research/tau2-bench) ★2.7k：agent 在真实领域中与用户交互并使用工具。
- [WorkArena](https://github.com/ServiceNow/WorkArena) ★285：ServiceNow 出品，网页 agent 处理常见知识工作。
- [NVIDIA Auto Ontology Eval](https://github.com/NVIDIA/auto-ontology-eval) ★275：NVIDIA 出品的 text-to-SQL 评测工具。
- [Lingee-Bench](https://github.com/kingdee/lingee-bench) ★191：金蝶出品，评测财务、供应链和制造系统中的业务结果。
- [AutoOntologyBench](https://github.com/VinyehShaw/AutoOntologyBench) ★136：以任务为依据，评测 agent 的知识工程能力。
- [STATE-Bench](https://github.com/microsoft/STATE-Bench) ★118：微软出品，评测 agent 执行企业流程。
- [Enterprise-Bench](https://github.com/devrev/enterprise-bench) ★106：DevRev 出品的企业 agent 开放评测。
- [Unity Ontology Lab](https://github.com/Angel-Shresth/unity-ontology-lab)：小型独立测试：ontology 层能否改善 agent 的回答（尼泊尔语和英语）。

### 论文

- [Ontology-Constrained Neural Reasoning in Enterprise Agentic Systems (2026)](https://arxiv.org/abs/2604.00555)：用角色、领域和交互三层 ontology 约束 agent。
- [Toward Pre-Deployment Assurance for Enterprise AI Agents (2026)](https://arxiv.org/abs/2606.04037)：上线前用基于 ontology 的仿真测试 agent。
- [The Authority Resolution Framework (2026)](https://arxiv.org/abs/2608.15832)：机器可读的权限记录，让 agent 判断自己能否行动。
- [LLM-Driven Ontology Construction for Enterprise Knowledge Graphs (2026)](https://arxiv.org/abs/2602.01276)：从非结构化企业文档生成 ontology。
- [Unifying Ontology Construction and Semantic Alignment (2026)](https://arxiv.org/abs/2604.09608)：用一个模型完成 ontology 的构建、对齐和推理。
- [Towards Automated Ontology Generation from Unstructured Text (2026)](https://arxiv.org/abs/2604.23090)：多 agent 方法，以保险合同为研究对象。
- [CQ4OE (2026)](https://arxiv.org/abs/2609.26029)：从能力问题生成 ontology 的评测。
- [Ontology Generation using Large Language Models (2025)](https://arxiv.org/abs/2503.05388)：根据需求起草 OWL 的提示方法。

### 学习资料

- [Ontology Development 101](https://protege.stanford.edu/publications/ontology_development/ontology101.pdf)：构建第一个 ontology 的经典短指南。
- [Getting Started with Business Ontology](https://www.snowflake.com/en/developers/guides/getting-started-with-business-ontology/)：Snowflake 动手教程。
- [FDE knowledge base](https://github.com/VanGong1999/FDE) ★593：中文 FDE 知识库，包含 ontology 内容。
- [Palantir Ontology Strategy](https://github.com/Leading-AI-IO/palantir-ontology-strategy) ★273：讲解 Foundry ontology 战略的开源书。

## 参与贡献

请修改 `data/entries.json`，不要直接改本文件。提交前请先读[贡献指南](CONTRIBUTING.md)。

通用语义网资源见 [awesome-ontology](https://github.com/ozekik/awesome-ontology)。

由 [opensilex-ai](https://github.com/opensilex-ai) 维护。收录不代表推荐。
