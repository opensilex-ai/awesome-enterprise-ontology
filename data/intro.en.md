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
