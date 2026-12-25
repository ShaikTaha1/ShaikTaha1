# Taha Shaik

**Data Platform & AI Systems Engineer** — Toronto, ON  
Designing reliable lakehouse pipelines, data governance engines, and least-privilege AI agent tooling.

[LinkedIn](https://www.linkedin.com/in/shaiktaha) · [GitHub](https://github.com/ShaikTaha1) · [Portfolio](https://taha-shaik-it-04x5bjn.gamma.site)

---

### Engineering Principles

- **Correctness over velocity:** Idempotent ingestion, explicit conservation invariants (`Bronze = Silver + Quarantine + Superseded`), and deterministic replay tests.
- **Least-privilege AI by default:** Read-only diagnostic tools and SQL guardrails run autonomously; state mutations stay blocked behind human-in-the-loop approval gates.
- **Documented trade-offs:** Flagship systems ship with ADRs/RFCs covering rejected alternatives, threat models, scale limits, and cloud migration paths.
- **Honest verification:** Every metric published below is measured locally and verified by GitHub Actions CI—zero mock badges or inflated claims.

---

### Reference Platform Architecture

All 10 open-source components compose into a unified **Data Platform & Applied AI Reference Stack**—every module runs locally with zero third-party runtime dependencies and green CI:

```mermaid
flowchart TB
    subgraph Ingest["Ingestion & Storage"]
        CDC["cdc-event-stream-processor\nLSN ordering · tombstones · DLQ"]
        LH["medallion-lakehouse-data-quality\nBronze → Silver → Gold · SCD2"]
    end

    subgraph Gov["Governance, Lineage & FinOps"]
        DC["data-contract-validator\nschema evolution · SLAs"]
        LIN["sql-lineage-column-tracer\nCTE-aware column graph"]
        COST["snowflake-cost-guard\ncredit burn · pruning"]
        DAG["airflow-dag-static-auditor\nAST CI rules · secrets"]
        MIG["azure-databricks-migration-toolkit\nT-SQL/Oracle → Spark/Snowflake"]
    end

    subgraph AI["Applied AI & Agent Runtime"]
        MCP["mcp-warehouse-tool-server\nguarded read-only JSON-RPC 2.0"]
        OPS["data-ops-ai-agent\nHITL gating · evaluator loop"]
        RAG["rag-eval-harness\nBM25 · MRR · NDCG@K"]
    end

    CDC --> LH
    DC --> LH
    DAG --> LH
    LH --> LIN
    LH --> COST
    MIG --> LH
    LH --> MCP
    MCP --> OPS
    LIN --> OPS
    COST --> OPS
    RAG --> OPS
```

---

### Flagship Systems (Problem → Design → Verified Evidence)

#### 1. [`medallion-lakehouse-data-quality`](https://github.com/ShaikTaha1/medallion-lakehouse-data-quality) [![CI](https://github.com/ShaikTaha1/medallion-lakehouse-data-quality/actions/workflows/ci.yml/badge.svg)](https://github.com/ShaikTaha1/medallion-lakehouse-data-quality/actions)
- **Problem:** Batch replays, late updates, malformed payloads, and additive schema drift silently corrupt analytics marts.
- **Design ([ADR-001](https://github.com/ShaikTaha1/medallion-lakehouse-data-quality/blob/main/docs/ADR-001-lakehouse-design.md)):** SHA-256 ingestion ledger, structured dead-letter quarantine, deterministic SCD Type 2 rebuild ordered by `(updated_at, bronze_id)`, 6 DQ gates, Airflow DAG, and Snowflake/Delta portability mapping.
- **Verified Evidence:** **7/7 tests passing** (including `WARN` gate & out-of-order replay chaos tests) · Measured single-threaded throughput: **12,164 → 13,589 rows/s** (1k–25k rows, pure Python 3.12 + SQLite).

#### 2. [`data-ops-ai-agent`](https://github.com/ShaikTaha1/data-ops-ai-agent) [![CI](https://github.com/ShaikTaha1/data-ops-ai-agent/actions/workflows/ci.yml/badge.svg)](https://github.com/ShaikTaha1/data-ops-ai-agent/actions)
- **Problem:** Operational LLM agents reading untrusted logs and SQL risk prompt injection, unauthorized mutations, path traversal, and credential leaks.
- **Design ([RFC-001](https://github.com/ShaikTaha1/data-ops-ai-agent/blob/main/docs/RFC-001-agent-safety-boundary.md)):** Framework-free tool-calling loop separating read-only diagnostics from HITL-gated mutations, bounded evaluator-optimizer rubric, JSONL audit logs, and pluggable offline/OpenAI-compatible backend.
- **Verified Evidence:** **10/10 tests passing** (including path traversal, indirect prompt injection in logs, explicit denial, and `API_KEY`/`PASSWORD`/`Bearer` leak rejection).

---

### Full Platform Suite (10 CI-Verified Systems)

| Layer | System | Capabilities | CI |
| --- | --- | --- | --- |
| Lakehouse | [`medallion-lakehouse-data-quality`](https://github.com/ShaikTaha1/medallion-lakehouse-data-quality) | Idempotent Bronze→Silver→Gold, SCD2, quarantine, DQ gates, ADR-001, benchmarks | [![CI](https://github.com/ShaikTaha1/medallion-lakehouse-data-quality/actions/workflows/ci.yml/badge.svg)](https://github.com/ShaikTaha1/medallion-lakehouse-data-quality/actions) |
| Streaming | [`cdc-event-stream-processor`](https://github.com/ShaikTaha1/cdc-event-stream-processor) | Kafka-style CDC consumer, LSN ordering, tombstones, DLQ, offset replay | [![CI](https://github.com/ShaikTaha1/cdc-event-stream-processor/actions/workflows/ci.yml/badge.svg)](https://github.com/ShaikTaha1/cdc-event-stream-processor/actions) |
| Lineage | [`sql-lineage-column-tracer`](https://github.com/ShaikTaha1/sql-lineage-column-tracer) | Static SQL parser, CTE-aware table & column lineage, blast-radius BFS, Mermaid export | [![CI](https://github.com/ShaikTaha1/sql-lineage-column-tracer/actions/workflows/ci.yml/badge.svg)](https://github.com/ShaikTaha1/sql-lineage-column-tracer/actions) |
| FinOps | [`snowflake-cost-guard`](https://github.com/ShaikTaha1/snowflake-cost-guard) | `QUERY_HISTORY` credit/USD burn, partition pruning, disk spill & warehouse sizing | [![CI](https://github.com/ShaikTaha1/snowflake-cost-guard/actions/workflows/ci.yml/badge.svg)](https://github.com/ShaikTaha1/snowflake-cost-guard/actions) |
| Contracts | [`data-contract-validator`](https://github.com/ShaikTaha1/data-contract-validator) | Declarative JSON contracts, breaking drift detection, CI exit codes | [![CI](https://github.com/ShaikTaha1/data-contract-validator/actions/workflows/ci.yml/badge.svg)](https://github.com/ShaikTaha1/data-contract-validator/actions) |
| AI Runtime | [`data-ops-ai-agent`](https://github.com/ShaikTaha1/data-ops-ai-agent) | Tool-calling incident triage, HITL gates, evaluator rubric, RFC-001, security tests | [![CI](https://github.com/ShaikTaha1/data-ops-ai-agent/actions/workflows/ci.yml/badge.svg)](https://github.com/ShaikTaha1/data-ops-ai-agent/actions) |
| MCP | [`mcp-warehouse-tool-server`](https://github.com/ShaikTaha1/ShaikTaha1/tree/main/projects/mcp-warehouse-tool-server) | Guarded read-only MCP JSON-RPC 2.0 stdio server, SQL allowlist, row caps, audit log | [![CI](https://github.com/ShaikTaha1/ShaikTaha1/actions/workflows/ci.yml/badge.svg)](https://github.com/ShaikTaha1/ShaikTaha1/actions) |
| Evals | [`rag-eval-harness`](https://github.com/ShaikTaha1/rag-eval-harness) | Offline RAG benchmarks (TF-overlap, BM25, title-boosted): P@K, R@K, MRR, NDCG@K | [![CI](https://github.com/ShaikTaha1/rag-eval-harness/actions/workflows/ci.yml/badge.svg)](https://github.com/ShaikTaha1/rag-eval-harness/actions) |
| Orchestration | [`airflow-dag-static-auditor`](https://github.com/ShaikTaha1/ShaikTaha1/tree/main/projects/airflow-dag-static-auditor) | Zero-import AST linter catching secrets, top-level I/O, `catchup=True`, dup `task_id` | [![CI](https://github.com/ShaikTaha1/ShaikTaha1/actions/workflows/ci.yml/badge.svg)](https://github.com/ShaikTaha1/ShaikTaha1/actions) |
| Migration | [`azure-databricks-migration-toolkit`](https://github.com/ShaikTaha1/ShaikTaha1/tree/main/projects/azure-databricks-migration-toolkit) | T-SQL/Oracle → Databricks Spark SQL / Snowflake compatibility & readiness scorer | [![CI](https://github.com/ShaikTaha1/ShaikTaha1/actions/workflows/ci.yml/badge.svg)](https://github.com/ShaikTaha1/ShaikTaha1/actions) |

---

### Reliability & Verification Matrix

| Component | Key Invariant / Guarantee | Failure-Mode / Security Coverage |
| --- | --- | --- |
| `medallion-lakehouse-data-quality` | `Bronze == Silver + Quarantine + Superseded` | Replay idempotency, out-of-order updates, >40% quarantine `WARN` gate |
| `cdc-event-stream-processor` | Monotonic LSN per key + durable offset | Stale event rejection, `DELETE` tombstones, malformed-JSON DLQ |
| `sql-lineage-column-tracer` | CTE-resolved source → target column graph | Comment stripping, alias resolution, upstream/downstream BFS |
| `snowflake-cost-guard` | Deterministic credit/USD cost attribution | Remote disk spill, poor pruning, `CROSS JOIN`, oversized warehouse |
| `data-contract-validator` | Strict backward-compatibility gate | Missing required cols, type/enum/regex/min/unique violations |
| `data-ops-ai-agent` | Zero unapproved state mutations | Path traversal block, indirect prompt-injection resistance, secret redaction |
| `mcp-warehouse-tool-server` | Read-only URI mode + single `SELECT`/`WITH` | Blocks DDL/DML/`ATTACH`/`PRAGMA`/multi-statement, enforced row caps |
| `rag-eval-harness` | Reproducible IR ranking evaluation | Precision@K, Recall@K, MRR, NDCG@K, faithfulness token overlap |
| `airflow-dag-static-auditor` | Static AST inspection (no DAG imports) | Hardcoded secrets, top-level I/O, dynamic `start_date`, duplicate `task_id` |
| `azure-databricks-migration-toolkit` | Deterministic 0–100 readiness scoring | T-SQL/Oracle dialect rules with Spark SQL & Snowflake rewrite hints |

---

### Core Stack

`Python` · `SQL` · `Apache Airflow` · `Snowflake` · `Databricks` · `Azure` · `AWS` · `Kafka / CDC` · `Model Context Protocol (MCP)` · `Docker` · `Terraform` · `GitHub Actions`

**Education:** M.S. in Information Systems, Northeastern University (Toronto, ON)  
**Contact:** [linkedin.com/in/shaiktaha](https://www.linkedin.com/in/shaiktaha)
