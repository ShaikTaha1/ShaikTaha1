<p align="center">
  <img src="./assets/hero-banner.svg?v=5" alt="Taha Shaik — Data Platform & AI Systems Engineer (45 Systems)" width="100%" />
</p>

<p align="center">
  <a href="https://www.linkedin.com/in/shaiktaha"><img src="https://img.shields.io/badge/LinkedIn-shaiktaha-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white" alt="LinkedIn" /></a>
  <a href="https://github.com/ShaikTaha1"><img src="https://img.shields.io/badge/GitHub-ShaikTaha1-111827?style=for-the-badge&logo=github&logoColor=white" alt="GitHub" /></a>
  <a href="https://shaiktaha1.github.io"><img src="https://img.shields.io/badge/7%20Live%20Labs-shaiktaha1.github.io-0284C7?style=for-the-badge&logo=googlechrome&logoColor=white" alt="Portfolio" /></a>
</p>

<p align="center">
  <img src="./assets/divider.svg" alt="" width="100%" />
</p>

## Reference Platform Architecture (45 CI-Verified Systems)

All **45 open-source systems** run locally with **zero third-party runtime dependencies**, unit tests, `ADR-001` records, `SECURITY.md`, `CONTRIBUTING.md`, **10/10 standalone `v1.0.0` releases**, and **11/11 green GitHub Actions CI workflows** (10 standalone repos + 35 modular systems inside `projects/`). Try **7 live client-side engineering labs** at **[shaiktaha1.github.io](https://shaiktaha1.github.io/#playground)**.

<p align="center">
  <img src="./assets/platform-architecture.svg?v=6" alt="Reference Data Platform and AI Systems Architecture (45 Systems)" width="100%" />
</p>

<p align="center">
  <img src="./assets/divider.svg" alt="" width="100%" />
</p>

## Flagship Performance & Safety Verification

<p align="center">
  <img src="./assets/benchmark-throughput.svg?v=3" alt="Measured Medallion Lakehouse Pipeline Throughput and Latency" width="100%" />
</p>

- **Lakehouse (`v1.0.0`):** [`medallion-lakehouse-data-quality`](https://github.com/ShaikTaha1/medallion-lakehouse-data-quality) — `13,589 rows/s` measured, OpenLineage emitter, `Dockerfile`, **Azure / AWS / GCP Terraform**, `SQLite WAL` benchmark, `ADR-001`, Python `3.11–3.13` matrix CI (**8/8 tests**).
- **CDC (`v1.0.0`):** [`cdc-event-stream-processor`](https://github.com/ShaikTaha1/cdc-event-stream-processor) — `76,374 events/s` measured (`10,000` events in `130.9 ms`), monotonic LSN & tombstones, `ADR-001`, custom SVG (**3/3 tests**).

<p align="center">
  <img src="./assets/agent-safety-flow.svg?v=3" alt="DataOps AI Agent Defense-in-Depth and HITL Safety Boundary" width="100%" />
</p>

- **AI Agent (`v1.0.0`):** [`data-ops-ai-agent`](https://github.com/ShaikTaha1/data-ops-ai-agent) — `RFC-001`, integrated firewall + entropy secret check + cost router + numeric grounding + sandboxed AST math, HMAC-SHA256 HITL packets, `Dockerfile` (**14/14 tests**).

<p align="center">
  <img src="./assets/divider.svg" alt="" width="100%" />
</p>

## 10 Standalone Public Repositories (All CI Green)

| Layer | Repository | Highlights | CI |
| --- | --- | --- | --- |
| Lakehouse | [`medallion-lakehouse-data-quality`](https://github.com/ShaikTaha1/medallion-lakehouse-data-quality) | Bronze→Silver→Gold, SCD2, OpenLineage, Terraform, Docker (`v1.0.0`) | [![CI](https://github.com/ShaikTaha1/medallion-lakehouse-data-quality/actions/workflows/ci.yml/badge.svg)](https://github.com/ShaikTaha1/medallion-lakehouse-data-quality/actions) |
| Streaming | [`cdc-event-stream-processor`](https://github.com/ShaikTaha1/cdc-event-stream-processor) | LSN ordering, tombstones, DLQ, `76.4k events/s` (`v1.0.0`) | [![CI](https://github.com/ShaikTaha1/cdc-event-stream-processor/actions/workflows/ci.yml/badge.svg)](https://github.com/ShaikTaha1/cdc-event-stream-processor/actions) |
| AI Runtime | [`data-ops-ai-agent`](https://github.com/ShaikTaha1/data-ops-ai-agent) | HITL triage, HMAC approvals, RFC-001, Docker (`v1.0.0`) | [![CI](https://github.com/ShaikTaha1/data-ops-ai-agent/actions/workflows/ci.yml/badge.svg)](https://github.com/ShaikTaha1/data-ops-ai-agent/actions) |
| Lineage | [`sql-lineage-column-tracer`](https://github.com/ShaikTaha1/sql-lineage-column-tracer) | CTE-aware column lineage, BFS impact, Mermaid (`v1.0.0`) | [![CI](https://github.com/ShaikTaha1/sql-lineage-column-tracer/actions/workflows/ci.yml/badge.svg)](https://github.com/ShaikTaha1/sql-lineage-column-tracer/actions) |
| FinOps | [`snowflake-cost-guard`](https://github.com/ShaikTaha1/snowflake-cost-guard) | `QUERY_HISTORY` credit burn, spilling, `--max-usd` gate (`v1.0.0`) | [![CI](https://github.com/ShaikTaha1/snowflake-cost-guard/actions/workflows/ci.yml/badge.svg)](https://github.com/ShaikTaha1/snowflake-cost-guard/actions) |
| RAG Evals | [`rag-eval-harness`](https://github.com/ShaikTaha1/rag-eval-harness) | BM25 & title-boost benchmarks: P@K, R@K, MRR, NDCG@K (`v1.0.0`) | [![CI](https://github.com/ShaikTaha1/rag-eval-harness/actions/workflows/ci.yml/badge.svg)](https://github.com/ShaikTaha1/rag-eval-harness/actions) |
| Contracts | [`data-contract-validator`](https://github.com/ShaikTaha1/data-contract-validator) | Declarative JSON contracts & breaking schema drift gate | [![CI](https://github.com/ShaikTaha1/data-contract-validator/actions/workflows/ci.yml/badge.svg)](https://github.com/ShaikTaha1/data-contract-validator/actions) |
| MCP | [`mcp-warehouse-tool-server`](https://github.com/ShaikTaha1/mcp-warehouse-tool-server) | Guarded read-only MCP JSON-RPC 2.0 stdio SQL server | [![CI](https://github.com/ShaikTaha1/mcp-warehouse-tool-server/actions/workflows/ci.yml/badge.svg)](https://github.com/ShaikTaha1/mcp-warehouse-tool-server/actions) |
| Airflow | [`airflow-dag-static-auditor`](https://github.com/ShaikTaha1/airflow-dag-static-auditor) | Zero-import AST linter for secrets, `catchup`, dup `task_id` | [![CI](https://github.com/ShaikTaha1/airflow-dag-static-auditor/actions/workflows/ci.yml/badge.svg)](https://github.com/ShaikTaha1/airflow-dag-static-auditor/actions) |
| Migration | [`azure-databricks-migration-toolkit`](https://github.com/ShaikTaha1/azure-databricks-migration-toolkit) | T-SQL/Oracle → Databricks Spark SQL / Snowflake scorer | [![CI](https://github.com/ShaikTaha1/azure-databricks-migration-toolkit/actions/workflows/ci.yml/badge.svg)](https://github.com/ShaikTaha1/azure-databricks-migration-toolkit/actions) |

---

## 35 Modular Platform Systems (`projects/` — All Tested in CI)

### Governance, Compliance, ML Infra & AI Security (11–20)
[`schema-registry-compat-engine`](https://github.com/ShaikTaha1/ShaikTaha1/tree/main/projects/schema-registry-compat-engine) · [`pii-redaction-compliance-gate`](https://github.com/ShaikTaha1/ShaikTaha1/tree/main/projects/pii-redaction-compliance-gate) · [`dbt-model-complexity-profiler`](https://github.com/ShaikTaha1/ShaikTaha1/tree/main/projects/dbt-model-complexity-profiler) · [`query-plan-cost-estimator`](https://github.com/ShaikTaha1/ShaikTaha1/tree/main/projects/query-plan-cost-estimator) · [`incremental-watermark-orchestrator`](https://github.com/ShaikTaha1/ShaikTaha1/tree/main/projects/incremental-watermark-orchestrator) · [`llm-prompt-injection-firewall`](https://github.com/ShaikTaha1/ShaikTaha1/tree/main/projects/llm-prompt-injection-firewall) · [`semantic-cache-vector-store`](https://github.com/ShaikTaha1/ShaikTaha1/tree/main/projects/semantic-cache-vector-store) · [`feature-store-point-in-time`](https://github.com/ShaikTaha1/ShaikTaha1/tree/main/projects/feature-store-point-in-time) · [`llm-token-cost-router`](https://github.com/ShaikTaha1/ShaikTaha1/tree/main/projects/llm-token-cost-router) · [`data-anomaly-zscore-monitor`](https://github.com/ShaikTaha1/ShaikTaha1/tree/main/projects/data-anomaly-zscore-monitor)

### Distributed Systems & Storage Internals (21–25)
[`consistent-hash-ring`](https://github.com/ShaikTaha1/ShaikTaha1/tree/main/projects/consistent-hash-ring) · [`token-bucket-rate-limiter`](https://github.com/ShaikTaha1/ShaikTaha1/tree/main/projects/token-bucket-rate-limiter) · [`bloom-filter-dedup-engine`](https://github.com/ShaikTaha1/ShaikTaha1/tree/main/projects/bloom-filter-dedup-engine) · [`lsm-memtable-compactor`](https://github.com/ShaikTaha1/ShaikTaha1/tree/main/projects/lsm-memtable-compactor) · [`circuit-breaker-resilience`](https://github.com/ShaikTaha1/ShaikTaha1/tree/main/projects/circuit-breaker-resilience)

### Cloud Data Engineering & SQL Internals (26–30)
[`parquet-partition-compactor`](https://github.com/ShaikTaha1/ShaikTaha1/tree/main/projects/parquet-partition-compactor) · [`scd-type-strategy-engine`](https://github.com/ShaikTaha1/ShaikTaha1/tree/main/projects/scd-type-strategy-engine) · [`fx-multi-currency-normalizer`](https://github.com/ShaikTaha1/ShaikTaha1/tree/main/projects/fx-multi-currency-normalizer) · [`data-retention-gdpr-eraser`](https://github.com/ShaikTaha1/ShaikTaha1/tree/main/projects/data-retention-gdpr-eraser) · [`openlineage-event-validator`](https://github.com/ShaikTaha1/ShaikTaha1/tree/main/projects/openlineage-event-validator)

### Observability, SRE & FinOps (31–35)
[`slo-error-budget-tracker`](https://github.com/ShaikTaha1/ShaikTaha1/tree/main/projects/slo-error-budget-tracker) · [`prometheus-metrics-emitter`](https://github.com/ShaikTaha1/ShaikTaha1/tree/main/projects/prometheus-metrics-emitter) · [`incident-correlation-engine`](https://github.com/ShaikTaha1/ShaikTaha1/tree/main/projects/incident-correlation-engine) · [`psi-feature-drift-detector`](https://github.com/ShaikTaha1/ShaikTaha1/tree/main/projects/psi-feature-drift-detector) · [`snowflake-clustering-advisor`](https://github.com/ShaikTaha1/ShaikTaha1/tree/main/projects/snowflake-clustering-advisor)

### AI Infrastructure, Agents & Contracts (36–40)
[`hybrid-rrf-search-engine`](https://github.com/ShaikTaha1/ShaikTaha1/tree/main/projects/hybrid-rrf-search-engine) · [`chunking-ablation-bench`](https://github.com/ShaikTaha1/ShaikTaha1/tree/main/projects/chunking-ablation-bench) · [`agent-trace-replay-harness`](https://github.com/ShaikTaha1/ShaikTaha1/tree/main/projects/agent-trace-replay-harness) · [`citation-grounding-verifier`](https://github.com/ShaikTaha1/ShaikTaha1/tree/main/projects/citation-grounding-verifier) · [`yaml-odcs-contract-parser`](https://github.com/ShaikTaha1/ShaikTaha1/tree/main/projects/yaml-odcs-contract-parser)

### Consensus, Probabilistic & Transactional Reliability (41–45)
[`raft-leader-election`](https://github.com/ShaikTaha1/ShaikTaha1/tree/main/projects/raft-leader-election) · [`vector-clock-causality`](https://github.com/ShaikTaha1/ShaikTaha1/tree/main/projects/vector-clock-causality) · [`hyperloglog-cardinality`](https://github.com/ShaikTaha1/ShaikTaha1/tree/main/projects/hyperloglog-cardinality) · [`count-min-sketch`](https://github.com/ShaikTaha1/ShaikTaha1/tree/main/projects/count-min-sketch) · [`outbox-idempotency-engine`](https://github.com/ShaikTaha1/ShaikTaha1/tree/main/projects/outbox-idempotency-engine)

<p align="center">
  <img src="./assets/divider.svg" alt="" width="100%" />
</p>

## GitHub Projects & Reference Influences

Open-source ecosystems that directly influence the architectures, contracts, and reliability patterns across this portfolio:

| Ecosystem | Upstream Repository | How It Influences This Work |
| --- | --- | --- |
| Orchestration | [`apache/airflow`](https://github.com/apache/airflow) | DAG static auditing rules, idempotent task design, and backfill safety |
| Transformation | [`dbt-labs/dbt`](https://github.com/dbt-labs/dbt) | Layered warehouse modeling, DAG complexity profiling, and contract gates |
| Embedded OLAP | [`duckdb/duckdb`](https://github.com/duckdb/duckdb) | Columnar execution benchmarks (`3.9×` faster `GROUP BY` vs SQLite at 25k rows) |
| Lakehouse Format | [`apache/iceberg`](https://github.com/apache/iceberg) | Partition evolution, compaction trade-offs, and snapshot isolation patterns |
| Streaming & CDC | [`apache/kafka`](https://github.com/apache/kafka) | Offset checkpointing, monotonic LSN ordering, tombstones, and DLQ replay |
| Lineage Standard | [`OpenLineage/OpenLineage`](https://github.com/OpenLineage/OpenLineage) | Run/Job/Dataset event envelopes emitted from `medallion-lakehouse-data-quality` |
| SQL AST Parsing | [`tobymao/sqlglot`](https://github.com/tobymao/sqlglot) | Reference AST parser (`30.41.0`) cross-checking `sql-lineage-column-tracer` (`100%` parity) |
| Python EL | [`dlt-hub/dlt`](https://github.com/dlt-hub/dlt) | Schema-aware incremental loading — active issue pitch on [`#4828`](https://github.com/dlt-hub/dlt/issues/4828#issuecomment-8070954738) |
| Tool Protocol | [`modelcontextprotocol/python-sdk`](https://github.com/modelcontextprotocol/python-sdk) | Least-privilege, read-only JSON-RPC 2.0 stdio design in `mcp-warehouse-tool-server` |
| LLM Serving | [`vllm-project/vllm`](https://github.com/vllm-project/vllm) | Token-cost routing, latency-aware inference budgets, and serving trade-offs |

<p align="center">
  <img src="./assets/divider.svg" alt="" width="100%" />
</p>

## Engineering Verification Matrix (45/45 Complete)

<p align="center">
  <img src="./assets/coverage-matrix.svg?v=5" alt="45-System Engineering Verification Matrix" width="100%" />
</p>

**Education:** M.S. in Information Systems — Northeastern University, Toronto, ON · **Contact:** [linkedin.com/in/shaiktaha](https://www.linkedin.com/in/shaiktaha) · **Portfolio:** [shaiktaha1.github.io](https://shaiktaha1.github.io)
