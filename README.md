# Hi, I'm Taha Shaik

**Data Engineer & AI Agents Builder** | Toronto, ON  
Azure · Snowflake · Databricks · Apache Airflow · Python · SQL · Power BI · Kafka · MCP

[![LinkedIn](https://img.shields.io/badge/LinkedIn-shaiktaha-0A66C2?style=flat-square&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/shaiktaha)
[![GitHub](https://img.shields.io/badge/GitHub-ShaikTaha1-181717?style=flat-square&logo=github&logoColor=white)](https://github.com/ShaikTaha1)
[![Portfolio](https://img.shields.io/badge/Portfolio-Visit-2563EB?style=flat-square&logo=googlechrome&logoColor=white)](https://taha-shaik-it-04x5bjn.gamma.site)

---

### About Me

I design reliable cloud data pipelines, lakehouse architectures, data governance tooling, and practical AI agents with human-in-the-loop guardrails. Every showcase project below runs locally with **zero third-party runtime dependencies**, includes unit tests, and is verified by **GitHub Actions CI**.

---

### 10 Featured Engineering Showcase Projects

#### 1. Lakehouse, Streaming & Warehouse Engineering

| Project | Focus & Highlights | CI |
| --- | --- | --- |
| [**`medallion-lakehouse-data-quality`**](https://github.com/ShaikTaha1/medallion-lakehouse-data-quality) | End-to-end **Bronze → Silver → Gold** pipeline with SHA-256 idempotent ingestion, schema-drift logging, dead-letter quarantine, SCD Type 2 history, 6 DQ gates, star schema marts, and Airflow DAG. | [![CI](https://github.com/ShaikTaha1/medallion-lakehouse-data-quality/actions/workflows/ci.yml/badge.svg)](https://github.com/ShaikTaha1/medallion-lakehouse-data-quality/actions) |
| [**`cdc-event-stream-processor`**](https://github.com/ShaikTaha1/cdc-event-stream-processor) | Kafka/Debezium-style **CDC stream materializer** with LSN ordering guards, `DELETE` tombstones, dead-letter queue (DLQ), offset checkpointing, and idempotent replay. | [![CI](https://github.com/ShaikTaha1/cdc-event-stream-processor/actions/workflows/ci.yml/badge.svg)](https://github.com/ShaikTaha1/cdc-event-stream-processor/actions) |
| [**`sql-lineage-column-tracer`**](https://github.com/ShaikTaha1/sql-lineage-column-tracer) | Static SQL parser extracting **CTE-aware table & column-level lineage**, upstream/downstream blast-radius tracing, JSON graph export, and Mermaid diagrams. | [![CI](https://github.com/ShaikTaha1/sql-lineage-column-tracer/actions/workflows/ci.yml/badge.svg)](https://github.com/ShaikTaha1/sql-lineage-column-tracer/actions) |
| [**`snowflake-cost-guard`**](https://github.com/ShaikTaha1/snowflake-cost-guard) | **Warehouse FinOps analyzer** estimating credit & dollar burn from `QUERY_HISTORY`, flagging `SELECT *`, `CROSS JOIN`, poor partition pruning, disk spilling, and oversized warehouses. | [![CI](https://github.com/ShaikTaha1/snowflake-cost-guard/actions/workflows/ci.yml/badge.svg)](https://github.com/ShaikTaha1/snowflake-cost-guard/actions) |

#### 2. AI Agents, RAG & Model Context Protocol (MCP)

| Project | Focus & Highlights | CI |
| --- | --- | --- |
| [**`data-ops-ai-agent`**](https://github.com/ShaikTaha1/data-ops-ai-agent) | Transparent Python **tool-calling AI agent** for pipeline incident triage & SQL diagnostics with read-only tools, **human-in-the-loop approval gates**, 6-point evaluator-optimizer rubric, and JSONL audit logs. | [![CI](https://github.com/ShaikTaha1/data-ops-ai-agent/actions/workflows/ci.yml/badge.svg)](https://github.com/ShaikTaha1/data-ops-ai-agent/actions) |
| [**`mcp-warehouse-tool-server`**](https://github.com/ShaikTaha1/ShaikTaha1/tree/main/projects/mcp-warehouse-tool-server) | Minimal **MCP JSON-RPC 2.0 stdio server** exposing guarded read-only SQL warehouse tools (`list_tables`, `describe_table`, `preview_rows`, `run_readonly_select`) with injection/mutation blocking & row caps. | [![CI](https://github.com/ShaikTaha1/ShaikTaha1/actions/workflows/ci.yml/badge.svg)](https://github.com/ShaikTaha1/ShaikTaha1/actions) |
| [**`rag-eval-harness`**](https://github.com/ShaikTaha1/rag-eval-harness) | Offline **RAG retrieval benchmark** comparing TF-overlap, BM25, and title-boosted BM25 with **Precision@K, Recall@K, MRR, NDCG@K**, and faithfulness token-overlap reports. | [![CI](https://github.com/ShaikTaha1/rag-eval-harness/actions/workflows/ci.yml/badge.svg)](https://github.com/ShaikTaha1/rag-eval-harness/actions) |

#### 3. Data Governance, Orchestration & Cloud Migration

| Project | Focus & Highlights | CI |
| --- | --- | --- |
| [**`data-contract-validator`**](https://github.com/ShaikTaha1/data-contract-validator) | Declarative **data contract engine** validating CSV/JSONL feeds for types, nullability, uniqueness, enums, regex rules, bounds, and breaking vs. non-breaking schema evolution. | [![CI](https://github.com/ShaikTaha1/data-contract-validator/actions/workflows/ci.yml/badge.svg)](https://github.com/ShaikTaha1/data-contract-validator/actions) |
| [**`airflow-dag-static-auditor`**](https://github.com/ShaikTaha1/ShaikTaha1/tree/main/projects/airflow-dag-static-auditor) | Safe **AST static linter for Apache Airflow DAGs** (no Airflow runtime required) catching `catchup=True`, dynamic `start_date`, missing retries/tags, duplicate `task_id`s, top-level I/O, and hardcoded secrets. | [![CI](https://github.com/ShaikTaha1/ShaikTaha1/actions/workflows/ci.yml/badge.svg)](https://github.com/ShaikTaha1/ShaikTaha1/actions) |
| [**`azure-databricks-migration-toolkit`**](https://github.com/ShaikTaha1/ShaikTaha1/tree/main/projects/azure-databricks-migration-toolkit) | Legacy **T-SQL / Oracle compatibility scanner** producing migration readiness scores (0–100) and target rewrite guidance for **Databricks Spark SQL** and **Snowflake**. | [![CI](https://github.com/ShaikTaha1/ShaikTaha1/actions/workflows/ci.yml/badge.svg)](https://github.com/ShaikTaha1/ShaikTaha1/actions) |

---

### Additional Cloud, Warehouse & Applied AI Projects

| Project | Stack | Summary |
| --- | --- | --- |
| [**`Cricket_Analytics`**](https://github.com/ShaikTaha1/Cricket_Analytics) | Snowflake · SQL | End-to-end Snowflake pipeline moving raw cricket match data through clean, DQ, and star-schema fact/dimension layers. |
| [**`PizzaSalesAnalysis`**](https://github.com/ShaikTaha1/PizzaSalesAnalysis) | Azure · Databricks | Azure Databricks sales analytics notebook pipeline with processed KPI datasets and visual dashboard. |
| [**`project3`**](https://github.com/ShaikTaha1/project3) | Azure · Databricks | Multi-stage Databricks notebooks covering cloud storage mounting and Bronze → Silver → Gold transformations. |
| [**`TravelItenaryChatbot`**](https://github.com/ShaikTaha1/TravelItenaryChatbot) | Python · Weaviate · Streamlit | RAG-backed itinerary chatbot combining vector retrieval, LLM fallback, and Precision/Recall/F1 metrics. |
| [**`LLMDeploymentLocally`**](https://github.com/ShaikTaha1/LLMDeploymentLocally) | Ollama · Transformers | Local LLM inference experiments using Ollama and Hugging Face GPT-2. |

---

### Tech Stack

![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![SQL](https://img.shields.io/badge/SQL-4479A1?style=flat-square&logo=postgresql&logoColor=white)
![Apache Airflow](https://img.shields.io/badge/Apache%20Airflow-017CEE?style=flat-square&logo=apacheairflow&logoColor=white)
![Snowflake](https://img.shields.io/badge/Snowflake-29B5E8?style=flat-square&logo=snowflake&logoColor=white)
![Databricks](https://img.shields.io/badge/Databricks-FF3621?style=flat-square&logo=databricks&logoColor=white)
![Microsoft Azure](https://img.shields.io/badge/Azure-0078D4?style=flat-square&logo=microsoftazure&logoColor=white)
![AWS](https://img.shields.io/badge/AWS-232F3E?style=flat-square&logo=amazonaws&logoColor=white)
![Kafka](https://img.shields.io/badge/Kafka%20%2F%20CDC-231F20?style=flat-square&logo=apachekafka&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-2496ED?style=flat-square&logo=docker&logoColor=white)
![Terraform](https://img.shields.io/badge/Terraform-844FBA?style=flat-square&logo=terraform&logoColor=white)
![GitHub Actions](https://img.shields.io/badge/GitHub%20Actions-2088FF?style=flat-square&logo=githubactions&logoColor=white)

---

### Education & Connect

- **M.S. in Information Systems** — Northeastern University, Toronto, ON
- Open to collaborating on Data Engineering, Lakehouse Platforms, Data Observability, and Applied AI Agent / MCP systems.
- Connect on [LinkedIn](https://www.linkedin.com/in/shaiktaha).
