# Awesome Enterprise Ontology [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

[中文](README.zh-CN.md)

> Can your ontology say no to an agent? Platforms, standards, tools and research for giving AI agents a governed model of a business.

<img src="assets/four-questions.svg" alt="Four questions to ask of an enterprise ontology, using a refund as the example. Meaning: what is a refund? Rules: when is one allowed? Actions: how is it issued, and what blocks it? Evidence: did it turn out right?" width="100%">

Most products called an "ontology" answer the first question. Fewer answer the second. The comparison below shows which ones go further.

## Which one do I need?

| You want to | Start with | Why |
|---|---|---|
| Understand the idea by reading code | [Operational Ontology](https://github.com/gura105/operational-ontology) | Small TypeScript reference where a shipped order cannot be cancelled, by an agent or a person |
| Draft an ontology from your warehouse | [NVIDIA Auto Ontology](https://github.com/NVIDIA/auto-ontology) | Works from schemas, metadata and query history |
| Draft one from documents and files | [Ontology Anything](https://github.com/gogoymh/ontology-anything) | Reads many formats and keeps a source for each fact |
| Stay on Databricks | [OntoBricks](https://github.com/databrickslabs/ontobricks) or [Unity Ontology](https://github.com/unitycatalog/unitycatalog/blob/ontology/docs/usage/ontology.md) | OntoBricks has rules and class actions today. Unity Ontology's open source version is a prototype |
| Self-host, and ask what was true on a given date | [Utopia](https://github.com/deeplethe/utopia) | Keeps both when a fact held and when the system learned it |
| Decide who may act | [OPA](https://github.com/open-policy-agent/opa), [Cedar](https://github.com/cedar-policy/cedar) or [OpenFGA](https://github.com/openfga/openfga) | An ontology says what a refund is. These decide who may issue one |
| Avoid lock-in | [Apache Ossie](https://github.com/apache/ossie), [OWL](https://www.w3.org/TR/owl2-overview/) and [SHACL](https://www.w3.org/TR/shacl/) | Open formats for definitions and constraints |
| Reuse a finance model | [FIBO](https://github.com/edmcouncil/fibo) | Maintained by the EDM Council |

## Can it act, or only describe?

### Commercial platforms

| | Rules | Actions in the model | Open formats | Status |
|---|---|---|---|---|
| [Palantir Foundry](https://www.palantir.com/docs/foundry/ontology/core-concepts) | Action rules, submission criteria | ✅ [Action types](https://www.palantir.com/docs/foundry/action-types/overview/) | [JSON export](https://www.palantir.com/docs/foundry/ontology-manager/export-import/), schema may change | Available |
| [Microsoft Fabric IQ](https://learn.microsoft.com/en-us/fabric/iq/ontology/overview) | Natural-language rules | ➖ Not listed as a core concept | RDF, Turtle, OWL | Preview |
| [Snowflake Business Ontology](https://docs.snowflake.com/en/user-guide/snowflake-horizon/business-ontology) | Policy nodes | ❌ Ruled out in the docs for the preview | None listed | Preview |

### Open source

| | Rules | Actions in the model | Open formats | MCP |
|---|---|---|---|---|
| [Operational Ontology](https://github.com/gura105/operational-ontology) | Preconditions on each action | ✅ With audit log and write-back | None listed | ✅ |
| [foundry-ontology-open](https://github.com/cloudbadal007/foundry-ontology-open) | Validation rules | ✅ With audit log | OWL, SHACL export | ✅ Can execute actions |
| [OntoBricks](https://github.com/databrickslabs/ontobricks) | SWRL, decision tables, SHACL | ✅ Databricks jobs and functions attached to classes | OWL, R2RML, SHACL | ✅ |
| [Semantica](https://github.com/semantica-agi/semantica) | Rule engine, SHACL | ➖ Policy gate and decision records | OWL, SHACL, SKOS, PROV-O | ✅ |
| [Context Ontology Accelerator](https://github.com/aws/context-ontology-accelerator) | Rule-based validation | ➖ Not described in the README | SPARQL | ✅ |
| [Utopia](https://github.com/deeplethe/utopia) | Ontology axioms | ❌ Execution gate is on the roadmap | None listed | ✅ Writes are proposals |
| [Unity Ontology](https://github.com/unitycatalog/unitycatalog/blob/ontology/docs/usage/ontology.md) (prototype) | Written as pages | ➖ Not in the docs | RDF, OWL import; Turtle export | ✅ |
| [Helix Foundry](https://github.com/HelixDB/helix-foundry) | ➖ Not described in the README | ➖ Not described in the README | None listed | ✅ |
| [NVIDIA Auto Ontology](https://github.com/NVIDIA/auto-ontology) | ➖ Not described in the README | ❌ MCP tools are read-only | None listed | ✅ Read-only |

✅ documented · ➖ not found in the linked page, which does not prove it is missing · ❌ the project says no, or not yet

Read from public documentation in December 2026, not tested hands-on. Found a mistake? [Send a correction](https://github.com/opensilex-ai/awesome-enterprise-ontology/issues/new?template=correction.yml) with a link and we will fix the table.

## Contents

- [New and rising](#new-and-rising)
- [Latest papers](#latest-papers)
- [Enterprise platforms](#enterprise-platforms)
- [Open source ontology and context layers](#open-source-ontology-and-context-layers)
- [Building ontologies from data](#building-ontologies-from-data)
- [Semantic layers](#semantic-layers)
- [Catalogs and metadata](#catalogs-and-metadata)
- [Knowledge graphs for agents](#knowledge-graphs-for-agents)
- [Policy and authorization](#policy-and-authorization)
- [Standards](#standards)
- [Reusable ontologies](#reusable-ontologies)
- [Modeling and validation tools](#modeling-and-validation-tools)
- [Graph databases and reasoners](#graph-databases-and-reasoners)
- [Benchmarks](#benchmarks)
- [Papers](#papers)
- [Learning](#learning)

## New and rising

Picked by a script twice a week and **not reviewed**: ontology projects under six months old, outside the list below. Check a repository before you run its code.

| Repository | Stars | Created |
|---|---|---|
| [yuezhiai/jonex](https://github.com/yuezhiai/jonex) | 2.4k | 2026-07-19 |
| [sharptoolbox/ontology-driven-dev](https://github.com/sharptoolbox/ontology-driven-dev) | 626 | 2026-08-30 |
| [FengZhenfei/carrel](https://github.com/FengZhenfei/carrel) | 431 | 2026-09-28 |
| [utopian-yuan/ontology-book](https://github.com/utopian-yuan/ontology-book) | 186 | 2026-11-20 |
| [NingyuSUN/bioai-evidence-validator](https://github.com/NingyuSUN/bioai-evidence-validator) | 149 | 2026-09-17 |
| [jesstalisman-ia/intentional-arrangement-skos](https://github.com/jesstalisman-ia/intentional-arrangement-skos) | 129 | 2026-08-06 |

## Latest papers

The newest arXiv papers with ontology in the title that mention agents or enterprises. Also picked by script.

- 2026-12-30 [Does the Decision Change When the Agent Does? A Shared Decision Ontology for LLM Agents](https://arxiv.org/abs/2612.48057)
- 2026-12-29 [Semantic-Agent: A Framework for Ontology Engineering with LLM-based Agents](https://arxiv.org/abs/2612.47277)
- 2026-12-22 [maPO-Exec: An Execution Ontology for Efficient Multi-Agent Plan Execution and Fault Diagnosis](https://arxiv.org/abs/2612.38064)
- 2026-12-22 [The Ontology Bound: Measuring What Evaluations of Enterprise LLM Agents Can Detect](https://arxiv.org/abs/2612.40776)
- 2026-12-21 [OGen: Ontology-Grounded Generative UI in Enterprise Design Systems via Knowledge Graphs](https://arxiv.org/abs/2612.34248)
- 2026-12-16 [An Ontology-Guided Policy Compiler for Verifiable Agentic Security Operations](https://arxiv.org/abs/2612.26294)
- 2026-12-16 [FinDO: A Point-in-Time Financial Decision Ontology for Quantitative Research Agents](https://arxiv.org/abs/2612.25869)
- 2026-12-14 [Ontology-Guided Memory for Consequence-Aware Visual Task Planning](https://arxiv.org/abs/2612.21501)

## The list

Repositories are sorted by stars, last refreshed 2026-12-31. Stars measure attention, not quality.

### Enterprise platforms

- [Palantir Foundry Ontology](https://www.palantir.com/docs/foundry/ontology/overview/) - Operational layer that maps data to objects and links, and changes them through action types and functions.
- [Databricks Unity Ontology](https://www.databricks.com/blog/introducing-unity-ontology-open-governed-context-layer-enterprise-ai) - Context layer in Unity Catalog that combines curated pages with learned snippets, served to agents over MCP.
- [Microsoft Fabric IQ](https://learn.microsoft.com/en-us/fabric/iq/overview) - Fabric workload that binds a business ontology to data in OneLake and grounds data and operations agents.
- [Snowflake Business Ontology](https://docs.snowflake.com/en/user-guide/snowflake-horizon/business-ontology) - Governed definitions in Horizon Catalog, bound to semantic views and other assets.

### Open source ontology and context layers

- [NVIDIA Auto Ontology](https://github.com/NVIDIA/auto-ontology) ★21.2k - Drafts an ontology from schemas, metadata and query history, then serves it to agents.
- [Semantica](https://github.com/semantica-agi/semantica) ★15.2k - Graph-native semantic layer with decision records, rules and PROV-O provenance.
- [Utopia](https://github.com/deeplethe/utopia) ★8.3k - Self-hosted enterprise world model on a bitemporal knowledge graph in PostgreSQL.
- [Unity Catalog](https://github.com/unitycatalog/unitycatalog) ★4.5k - Open catalog for data and AI. The Unity Ontology prototype is on its `ontology` branch.
- [Helix Foundry](https://github.com/HelixDB/helix-foundry) ★2.9k - Turns databases, SaaS tools and documents into one ontology, with each fact traced to its source.
- [Context Ontology Accelerator](https://github.com/aws/context-ontology-accelerator) ★1.6k - Semantic context layer from AWS combining knowledge graphs, formal ontologies and rules.
- [OntoBricks](https://github.com/databrickslabs/ontobricks) ★699 - Builds knowledge graphs over Databricks tables with OWL, SHACL and R2RML.
- [Auto Ontology MCP](https://github.com/gogoymh/auto-ontology-mcp) ★676 - Independent MCP server that keeps ontologies and facts in a store assistants can query.
- [qOntology](https://github.com/qiantongtech/qOntology) ★643 - Ontology engineering platform for enterprise governance, built on semantic web standards. Chinese-language project.
- [ClickHouse Loom](https://github.com/ClickHouse/loom) ★414 - Self-hosted context server for coding agents whose team vocabulary gives each term usage notes and code refs checked against its code index, flags a term when that code changes, and exports to a YAML file that is planned and applied through pull requests.
- [SelfGraph](https://github.com/hydra-db/selfgraph) ★393 - Versioned context graphs for agents, on any graph database.
- [Operational Ontology](https://github.com/gura105/operational-ontology) ★248 - Minimal, readable reference implementation with action-gated writes, audit and write-back.
- [Palantir OSDK for TypeScript](https://github.com/palantir/osdk-ts) ★135 - Client libraries for building applications on a Foundry ontology.
- [foundry-ontology-open](https://github.com/cloudbadal007/foundry-ontology-open) ★130 - Independent Python implementation of a Foundry-style ontology with OWL and SHACL export.
- [Palantir MCP](https://github.com/palantir/palantir-mcp) ★22 - MCP server from Palantir.
- [OpenOntologyAgent](https://github.com/OntoForgeLab/OpenOntologyAgent) ★1 - Agents build interactive web apps from a versioned business ontology and check the results against its rules.

### Building ontologies from data

- [Ontology Anything](https://github.com/gogoymh/ontology-anything) ★2.0k - Extracts a schema-grounded ontology from documents, tables, code and media, with a source for every fact.
- [EvoOntology](https://github.com/ruc-datalab/EvoOntology) ★1.5k - Builds and evolves an ontology layer for data agents, as a Claude Code and Codex plugin.
- [OntoGPT](https://github.com/monarch-initiative/ontogpt) ★1.1k - LLM-based extraction of structured knowledge, including the SPIRES method.
- [OntoSmith](https://github.com/Dongbumlee/ontosmith) ★373 - Builds knowledge graphs from documents, with each fact gated and traceable to its evidence.
- [DeepOnto](https://github.com/KRR-Oxford/DeepOnto) ★339 - Ontology engineering with deep learning and language models.
- [OntoPOC](https://github.com/Longado/ontopoc) ★202 - Human confirmation gate between a team's data and the AI that answers from it.
- [Meta Ontology Lean](https://github.com/gogoymh/meta-ontology-lean) ★99 - Checks mappings between different groups' ontologies with the Lean prover.

### Semantic layers

- [Cube](https://github.com/cube-js/cube) ★21.8k - Semantic layer for AI, BI and embedded analytics.
- [WrenAI](https://github.com/Canner/WrenAI) ★18.7k - Governed text-to-SQL for agents through an open context layer.
- [MetricFlow](https://github.com/dbt-labs/metricflow) ★2.0k - Define and maintain metrics in code, from dbt Labs.
- [Ontology2SQL](https://github.com/deeplethe/ontology2sql) ★49 - Ontology-grounded text-to-SQL, evaluated on BIRD Mini-Dev.

### Catalogs and metadata

- [OpenMetadata](https://github.com/open-metadata/OpenMetadata) ★16.2k - Metadata platform with business semantics, lineage and an MCP server.
- [DataHub](https://github.com/datahub-project/datahub) ★13.2k - Metadata and context platform for data and AI.
- [Apache Atlas](https://github.com/apache/atlas) ★2.2k - Metadata management and governance for Hadoop and beyond.

### Knowledge graphs for agents

- [GraphRAG](https://github.com/microsoft/graphrag) ★37.6k - Graph-based retrieval-augmented generation from Microsoft.
- [Cognee](https://github.com/topoteretes/cognee) ★34.3k - Agent memory backed by graphs and vectors.
- [Graphiti](https://github.com/getzep/graphiti) ★34.1k - Real-time knowledge graphs for agents.
- [Neo4j GraphRAG for Python](https://github.com/neo4j/neo4j-graphrag-python) ★1.4k - GraphRAG library for Neo4j.
- [agentic-graphrag](https://github.com/ontogr/agentic-graphrag) ★213 - Context graphs that link enterprise knowledge, conversations and decision traces.

### Policy and authorization

- [ODRL](https://www.w3.org/TR/odrl-model/) - W3C model for permissions, prohibitions and obligations.
- [Open Policy Agent](https://github.com/open-policy-agent/opa) ★12.7k - General-purpose policy engine.
- [OpenFGA](https://github.com/openfga/openfga) ★6.4k - Relationship-based authorization inspired by Google Zanzibar.
- [Cedar](https://github.com/cedar-policy/cedar) ★2.0k - Authorization policy language and engine.
- [OpenAPPA](https://github.com/archestra-ai/OpenAPPA) ★1.7k - Deterministic guardrails for agents.

### Standards

- [RDF 1.1](https://www.w3.org/TR/rdf11-primer/) - Graph data model that the other W3C standards here build on.
- [OWL 2](https://www.w3.org/TR/owl2-overview/) - Web Ontology Language for classes, properties and axioms.
- [SHACL](https://www.w3.org/TR/shacl/) - Constraints for validating graph data.
- [SKOS](https://www.w3.org/TR/skos-reference/) - Glossaries, taxonomies and thesauri.
- [PROV-O](https://www.w3.org/TR/prov-o/) - Provenance: which activity and agent produced what.
- [R2RML](https://www.w3.org/TR/r2rml/) - Mappings from relational databases to RDF.
- [SPARQL 1.1](https://www.w3.org/TR/sparql11-query/) - Query language for RDF.
- [Apache Ossie (incubating)](https://github.com/apache/ossie) ★3.1k - Vendor-neutral format for exchanging semantic models and ontologies. Whether it should [describe actions](https://datalakehousehub.com/blog/ossie-actions-describe-not-execute-agents/) is under discussion.

### Reusable ontologies

- [Schema.org](https://github.com/schemaorg/schemaorg) ★6.4k - Shared vocabulary for organizations, products, orders and actions.
- [FIBO](https://github.com/edmcouncil/fibo) ★869 - Financial Industry Business Ontology, from the EDM Council.
- [Brick](https://github.com/BrickSchema/Brick) ★424 - Metadata schema for buildings and their equipment.
- [BFO 2020](https://github.com/BFO-ontology/BFO-2020) ★265 - Basic Formal Ontology, the top-level ontology in ISO/IEC 21838-2.
- [gist](https://github.com/semanticarts/gist) ★254 - Compact upper ontology for enterprises, from Semantic Arts.

### Modeling and validation tools

- [RDFLib](https://github.com/RDFLib/rdflib) ★2.6k - Python library for RDF.
- [Protégé](https://github.com/protegeproject/protege) ★1.7k - Desktop ontology editor.
- [LinkML](https://github.com/linkml/linkml) ★763 - Model in YAML, then generate JSON Schema, OWL, SHACL and Pydantic.
- [WIDOCO](https://github.com/dgarijo/Widoco) ★413 - Generates documentation pages for an ontology.
- [pySHACL](https://github.com/RDFLib/pySHACL) ★393 - SHACL validator for Python.
- [ROBOT](https://github.com/ontodev/robot) ★342 - Command-line tool for automating ontology workflows.
- [Owlready2](https://github.com/pwin/owlready2) ★234 - Ontology-oriented programming in Python.
- [ohi](https://github.com/NeverBlink-OSS/ohi) ★171 - Command-line tool to find and download ontologies, and to validate and convert LinkML schemas.

### Graph databases and reasoners

- [TypeDB](https://github.com/typedb/typedb) ★4.6k - Strongly typed database with inference.
- [TerminusDB](https://github.com/terminusdb/terminusdb) ★3.5k - Knowledge graph database with Git-style version control.
- [Oxigraph](https://github.com/oxigraph/oxigraph) ★2.1k - SPARQL database written in Rust.
- [Apache Jena](https://github.com/apache/jena) ★1.5k - Java framework and triple store.
- [Ontop](https://github.com/ontop/ontop) ★1.1k - Queries relational databases as virtual knowledge graphs, without copying the data.
- [Eclipse RDF4J](https://github.com/eclipse-rdf4j/rdf4j) ★431 - Java framework for RDF.

### Benchmarks

- [tau2-bench](https://github.com/sierra-research/tau2-bench) ★2.7k - Agents using tools with users in real-world domains.
- [WorkArena](https://github.com/ServiceNow/WorkArena) ★285 - Web agents on common knowledge-work tasks, from ServiceNow.
- [NVIDIA Auto Ontology Eval](https://github.com/NVIDIA/auto-ontology-eval) ★275 - Text-to-SQL evaluation toolkit, from NVIDIA.
- [Lingee-Bench](https://github.com/kingdee/lingee-bench) ★191 - Business outcomes in finance, supply chain and manufacturing systems, from Kingdee.
- [AutoOntologyBench](https://github.com/VinyehShaw/AutoOntologyBench) ★136 - Task-grounded benchmark for agentic knowledge engineering.
- [STATE-Bench](https://github.com/microsoft/STATE-Bench) ★118 - Agents on enterprise workflows, from Microsoft.
- [Enterprise-Bench](https://github.com/devrev/enterprise-bench) ★106 - Open benchmark for enterprise agents, from DevRev.
- [Unity Ontology Lab](https://github.com/Angel-Shresth/unity-ontology-lab) - Small independent test of whether an ontology layer improves agent answers, in Nepali and English.

### Papers

- [Ontology-Constrained Neural Reasoning in Enterprise Agentic Systems (2026)](https://arxiv.org/abs/2604.00555) - Role, domain and interaction ontologies for grounding agents.
- [Toward Pre-Deployment Assurance for Enterprise AI Agents (2026)](https://arxiv.org/abs/2606.04037) - Ontology-grounded simulation to test agents before release.
- [The Authority Resolution Framework (2026)](https://arxiv.org/abs/2608.15832) - Machine-readable authority records that let an agent check whether it may act.
- [LLM-Driven Ontology Construction for Enterprise Knowledge Graphs (2026)](https://arxiv.org/abs/2602.01276) - Generates ontologies from unstructured enterprise documents.
- [Unifying Ontology Construction and Semantic Alignment (2026)](https://arxiv.org/abs/2604.09608) - One model that builds, aligns to and reasons over an ontology.
- [Towards Automated Ontology Generation from Unstructured Text (2026)](https://arxiv.org/abs/2604.23090) - Multi-agent approach, studied on insurance contracts.
- [CQ4OE (2026)](https://arxiv.org/abs/2609.26029) - Benchmark for generating ontologies from competency questions.
- [Ontology Generation using Large Language Models (2025)](https://arxiv.org/abs/2503.05388) - Prompting techniques for drafting OWL from requirements.

### Learning

- [Ontology Development 101](https://protege.stanford.edu/publications/ontology_development/ontology101.pdf) - Classic short guide to building a first ontology.
- [Getting Started with Business Ontology](https://www.snowflake.com/en/developers/guides/getting-started-with-business-ontology/) - Hands-on Snowflake guide.
- [FDE knowledge base](https://github.com/VanGong1999/FDE) ★593 - Chinese-language material on forward-deployed engineering, including ontology.
- [Palantir Ontology Strategy](https://github.com/Leading-AI-IO/palantir-ontology-strategy) ★273 - Open book on the strategy behind Foundry's ontology.

## Contributing

Edit `data/entries.json`, not this file. Read the [guidelines](CONTRIBUTING.md) first.

For general semantic web resources, see [awesome-ontology](https://github.com/ozekik/awesome-ontology).

Maintained by [opensilex-ai](https://github.com/opensilex-ai). Listing is not an endorsement.
