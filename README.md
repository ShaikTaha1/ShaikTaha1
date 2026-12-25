<p align="center">
  <img src="./assets/hero-banner.svg?v=3" alt="Taha Shaik — Data Platform & AI Systems Engineer" width="100%" />
</p>

<p align="center">
  <a href="https://www.linkedin.com/in/shaiktaha"><img src="https://img.shields.io/badge/LinkedIn-shaiktaha-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white" alt="LinkedIn" /></a>
  <a href="https://github.com/ShaikTaha1"><img src="https://img.shields.io/badge/GitHub-ShaikTaha1-111827?style=for-the-badge&logo=github&logoColor=white" alt="GitHub" /></a>
  <a href="https://shaiktaha1.github.io"><img src="https://img.shields.io/badge/Portfolio-shaiktaha1.github.io-0284C7?style=for-the-badge&logo=googlechrome&logoColor=white" alt="Portfolio" /></a>
</p>

<p align="center">
  <img src="./assets/divider.svg" alt="" width="100%" />
</p>

## Reference Platform Architecture (20 Systems)

All **20 open-source systems** compose into one cohesive **Data Platform & Applied AI Reference Stack**—every module runs locally with zero third-party runtime dependencies, unit tests, and green GitHub Actions CI.

<p align="center">
  <img src="./assets/platform-architecture.svg?v=3" alt="Reference Data Platform and AI Systems Architecture (20 Systems)" width="100%" />
</p>

<p align="center">
  <img src="./assets/divider.svg" alt="" width="100%" />
</p>

## Flagship Performance & Benchmarks

Measured end-to-end on single-threaded Python 3.12 + SQLite (`medallion-lakehouse-data-quality/benchmarks/bench_pipeline.py`) including ~5% duplicate replays and ~2% malformed rows quarantined.

<p align="center">
  <img src="./assets/benchmark-throughput.svg" alt="Measured Medallion Lakehouse Pipeline Throughput and Latency" width="100%" />
</p>

- **Architecture Record:** [`ADR-001`](https://github.com/ShaikTaha1/medallion-lakehouse-data-quality/blob/main/docs/ADR-001-lakehouse-design.md) — SHA-256 ingestion ledger, quarantine vs. crash-all trade-offs, SCD Type 2 determinism, explicit scale limits, and Delta/Snowflake mapping.
- **Verified Suite:** [`medallion-lakehouse-data-quality`](https://github.com/ShaikTaha1/medallion-lakehouse-data-quality) [![CI](https://github.com/ShaikTaha1/medallion-lakehouse-data-quality/actions/workflows/ci.yml/badge.svg)](https://github.com/ShaikTaha1/medallion-lakehouse-data-quality/actions) — **7/7 tests passing**.

<p align="center">
  <img src="./assets/divider.svg" alt="" width="100%" />
</p>

## AI Agent Safety Boundary & HITL Runtime

Operational LLM agents reading untrusted logs and SQL risk indirect prompt injection, unauthorized mutations, path traversal, and credential leaks. `data-ops-ai-agent` enforces least-privilege tool boundaries and human-in-the-loop approval by default.

<p align="center">
  <img src="./assets/agent-safety-flow.svg" alt="DataOps AI Agent Defense-in-Depth and HITL Safety Boundary" width="100%" />
</p>

- **Safety Spec:** [`RFC-001`](https://github.com/ShaikTaha1/data-ops-ai-agent/blob/main/docs/RFC-001-agent-safety-boundary.md) — threat model, capability matrix, bounded evaluator retries, and phased rollout SLOs.
- **Verified Suite:** [`data-ops-ai-agent`](https://github.com/ShaikTaha1/data-ops-ai-agent) [![CI](https://github.com/ShaikTaha1/data-ops-ai-agent/actions/workflows/ci.yml/badge.svg)](https://github.com/ShaikTaha1/data-ops-ai-agent/actions) — **10/10 tests passing**.

<p align="center">
  <img src="./assets/divider.svg" alt="" width="100%" />
</p>

## Engineering Verification Matrix (20 Systems)

<p align="center">
  <img src="./assets/coverage-matrix.svg?v=3" alt="20-System Engineering Verification Matrix" width="100%" />
</p>

### Core Platform & AI Systems (1–10)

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

### Compliance, Optimization, ML Infra & AI Security (11–20)

| Layer | System | Capabilities | CI |
| --- | --- | --- | --- |
| Schemas | [`schema-registry-compat-engine`](https://github.com/ShaikTaha1/ShaikTaha1/tree/main/projects/schema-registry-compat-engine) | Confluent-style `BACKWARD` / `FORWARD` / `FULL` schema compatibility & type widening | [![CI](https://github.com/ShaikTaha1/ShaikTaha1/actions/workflows/ci.yml/badge.svg)](https://github.com/ShaikTaha1/ShaikTaha1/actions) |
| Compliance | [`pii-redaction-compliance-gate`](https://github.com/ShaikTaha1/ShaikTaha1/tree/main/projects/pii-redaction-compliance-gate) | PHIPA/HIPAA PII detector (email, phone, SSN, IPv4, Luhn credit card) & hash/mask modes | [![CI](https://github.com/ShaikTaha1/ShaikTaha1/actions/workflows/ci.yml/badge.svg)](https://github.com/ShaikTaha1/ShaikTaha1/actions) |
| dbt DAG | [`dbt-model-complexity-profiler`](https://github.com/ShaikTaha1/ShaikTaha1/tree/main/projects/dbt-model-complexity-profiler) | Topological critical-path depth, cycle detection, fan-in/fan-out & hotspot scoring | [![CI](https://github.com/ShaikTaha1/ShaikTaha1/actions/workflows/ci.yml/badge.svg)](https://github.com/ShaikTaha1/ShaikTaha1/actions) |
| Query Opt | [`query-plan-cost-estimator`](https://github.com/ShaikTaha1/ShaikTaha1/tree/main/projects/query-plan-cost-estimator) | Naive full-scan/nested-loop vs. partition-pruned hash-join I/O cost & speedup model | [![CI](https://github.com/ShaikTaha1/ShaikTaha1/actions/workflows/ci.yml/badge.svg)](https://github.com/ShaikTaha1/ShaikTaha1/actions) |
| Orchestrator | [`incremental-watermark-orchestrator`](https://github.com/ShaikTaha1/ShaikTaha1/tree/main/projects/incremental-watermark-orchestrator) | DAG runner with retries, upstream-failure skipping & atomic watermark monotonicity | [![CI](https://github.com/ShaikTaha1/ShaikTaha1/actions/workflows/ci.yml/badge.svg)](https://github.com/ShaikTaha1/ShaikTaha1/actions) |
| AI Security | [`llm-prompt-injection-firewall`](https://github.com/ShaikTaha1/ShaikTaha1/tree/main/projects/llm-prompt-injection-firewall) | Pre-LLM firewall blocking override, role-hijack, delimiter breakout, base64 smuggling & secrets | [![CI](https://github.com/ShaikTaha1/ShaikTaha1/actions/workflows/ci.yml/badge.svg)](https://github.com/ShaikTaha1/ShaikTaha1/actions) |
| LLM Infra | [`semantic-cache-vector-store`](https://github.com/ShaikTaha1/ShaikTaha1/tree/main/projects/semantic-cache-vector-store) | Bigram cosine-similarity semantic response cache with TTL expiry, LRU & hit-rate stats | [![CI](https://github.com/ShaikTaha1/ShaikTaha1/actions/workflows/ci.yml/badge.svg)](https://github.com/ShaikTaha1/ShaikTaha1/actions) |
| ML Store | [`feature-store-point-in-time`](https://github.com/ShaikTaha1/ShaikTaha1/tree/main/projects/feature-store-point-in-time) | Leakage-free `ASOF` feature join (`feature_ts <= label_ts`) with max-age TTL | [![CI](https://github.com/ShaikTaha1/ShaikTaha1/actions/workflows/ci.yml/badge.svg)](https://github.com/ShaikTaha1/ShaikTaha1/actions) |
| AI FinOps | [`llm-token-cost-router`](https://github.com/ShaikTaha1/ShaikTaha1/tree/main/projects/llm-token-cost-router) | Complexity-aware `small`/`medium`/`frontier` routing, budget caps & savings report | [![CI](https://github.com/ShaikTaha1/ShaikTaha1/actions/workflows/ci.yml/badge.svg)](https://github.com/ShaikTaha1/ShaikTaha1/actions) |
| Observability | [`data-anomaly-zscore-monitor`](https://github.com/ShaikTaha1/ShaikTaha1/tree/main/projects/data-anomaly-zscore-monitor) | Robust MAD modified Z-score & IQR time-series anomaly alerting (`OK`/`WARN`/`CRITICAL`) | [![CI](https://github.com/ShaikTaha1/ShaikTaha1/actions/workflows/ci.yml/badge.svg)](https://github.com/ShaikTaha1/ShaikTaha1/actions) |

<p align="center">
  <img src="./assets/divider.svg" alt="" width="100%" />
</p>

## Core Stack & Principles

<p align="center">
  <img src="https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white" alt="Python" />
  <img src="https://img.shields.io/badge/SQL-4479A1?style=flat-square&logo=postgresql&logoColor=white" alt="SQL" />
  <img src="https://img.shields.io/badge/Apache%20Airflow-017CEE?style=flat-square&logo=apacheairflow&logoColor=white" alt="Apache Airflow" />
  <img src="https://img.shields.io/badge/Snowflake-29B5E8?style=flat-square&logo=snowflake&logoColor=white" alt="Snowflake" />
  <img src="https://img.shields.io/badge/Databricks-FF3621?style=flat-square&logo=databricks&logoColor=white" alt="Databricks" />
  <img src="https://img.shields.io/badge/Azure-0078D4?style=flat-square&logo=microsoftazure&logoColor=white" alt="Azure" />
  <img src="https://img.shields.io/badge/AWS-232F3E?style=flat-square&logo=amazonaws&logoColor=white" alt="AWS" />
  <img src="https://img.shields.io/badge/Kafka%20%2F%20CDC-111827?style=flat-square&logo=apachekafka&logoColor=white" alt="Kafka" />
  <img src="https://img.shields.io/badge/MCP%20JSON--RPC-0F766E?style=flat-square" alt="MCP" />
  <img src="https://img.shields.io/badge/Docker-2496ED?style=flat-square&logo=docker&logoColor=white" alt="Docker" />
  <img src="https://img.shields.io/badge/Terraform-844FBA?style=flat-square&logo=terraform&logoColor=white" alt="Terraform" />
  <img src="https://img.shields.io/badge/GitHub%20Actions-2088FF?style=flat-square&logo=githubactions&logoColor=white" alt="GitHub Actions" />
</p>

- **Correctness over velocity:** Idempotent ingestion, conservation invariants (`Bronze = Silver + Quarantine + Superseded`), and deterministic replay tests.
- **Least-privilege AI by default:** Read-only diagnostic tools run autonomously; state mutations remain blocked behind HITL approval gates.
- **Documented trade-offs:** Flagship ADRs/RFCs cover rejected alternatives, threat models, scale limits, and cloud migration paths.

**Education:** M.S. in Information Systems — Northeastern University, Toronto, ON · **Contact:** [linkedin.com/in/shaiktaha](https://www.linkedin.com/in/shaiktaha)
