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
