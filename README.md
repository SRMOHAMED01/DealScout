# DealScout — M&A & Investment Intelligence Platform

[![CI](https://github.com/SRMOHAMED01/DealScout/actions/workflows/ci.yml/badge.svg)](https://github.com/SRMOHAMED01/DealScout/actions)
[![FastAPI](https://img.shields.io/badge/FastAPI-1.0.0-009688.svg?logo=fastapi)](https://fastapi.tiangolo.com)
[![React](https://img.shields.io/badge/React-18-61DAFB.svg?logo=react)](https://react.dev)
[![Python](https://img.shields.io/badge/Python-3.10%2B-blue.svg?logo=python)](https://www.python.org)
[![Docker](https://img.shields.io/badge/Docker-Compose-2496ED.svg?logo=docker)](https://www.docker.com)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

**DealScout** is a production-grade **M&A and Private Equity Investment Intelligence Lakehouse**. It enables investment analysts, corporate development teams, and venture funds to detect, screen, evaluate, and rank acquisition targets using automated multi-criteria financial scoring and explainable Machine Learning (SHAP).

---

## 🏛️ System Architecture

```
                    DATA SOURCES
        ┌─────────────────────────────────────┐
        │  Financial APIs  •  News Sentiment  │
        │  Web Scraper     •  Company DB      │
        └──────────────────┬──────────────────┘
                           │
                     Apache Kafka
       (topics: companies, financial, news)
                           │
                     BRONZE LAYER
               Raw Data Lake — MinIO / JSON
             Partitioned: year/month/day
                           │
                     SILVER LAYER
              Apache Spark / PyArrow Parquet
           Cleaned, Deduplicated, Normalized
                           │
                      GOLD LAYER
           dbt Models & Contracts (PostgreSQL)
        company_360 • investment_targets • market_analysis
                           │
                   INTELLIGENCE LAYER
        ┌──────────────────┴──────────────────┐
        │  Deterministic Scoring (Rules v1)   │
        │  Predictive Model (XGBoost + SHAP)  │
        └──────────────────┬──────────────────┘
                           │
                    FastAPI Backend
          REST API • JWT Auth • Prometheus Metrics
                           │
                   React 18 Dashboard
        KPIs • Multi-Criteria Search • SHAP Charts
```

---

## 🚀 Key Technical Highlights

1. **Multi-Source Ingestion & Streaming (Palier A)**:
   - Resilient Kafka envelope pattern with Dead-Letter Queue (DLQ) support and seamless fallback (`InMemoryKafkaBus`).
   - Partitioned Bronze lakehouse storage (`year=YYYY/month=MM/day=DD`).

2. **Data Transformation & Lakehouse Processing (Palier B & C)**:
   - Spark/PyArrow deduplication, country normalization, financial ratio computing, and news sentiment aggregation.
   - dbt SQL models with data contracts (`company_360`, `investment_targets`, `market_analysis`) and automated SQL unit tests.

3. **Hybrid Intelligence (Palier D & E)**:
   - **Deterministic Rules Engine**: Normalized 0–100 score (Growth 30%, Revenue 20%, Profitability 20%, Market 15%, Innovation 10%, Global 5%).
   - **Predictive Model (XGBoost)**: Acquisition likelihood scoring (0.81 ROC-AUC).
   - **Explainability (SHAP TreeExplainer)**: Factor-level attribution for transparent investment committee decisions.

4. **Production Backend & Frontend (Palier F & G)**:
   - FastAPI with modern `lifespan` handler, PostgreSQL ORM with Parquet storage fallback, and JWT authentication.
   - React 18 SPA built with Vite, Tailwind CSS, TanStack React Query, and Lucide icons.

5. **DevOps, Observability & Governance (Palier H)**:
   - Airflow DAG for automated daily pipeline orchestration.
   - Prometheus metrics scraping + pre-provisioned Grafana dashboards (Business & Technical).
   - OpenMetadata lineage specifications and Great Expectations validation suites.

---

## 🛠️ Quick Start

### Prerequisites
- **Python 3.10+**
- **Node.js 18+** & npm
- **Docker & Docker Compose** (optional for local multi-service launch)

### 1. Run the Test Suite (47 automated tests)
```bash
cd dealscout
python -m pytest -q
```

### 2. Launch the Backend API
```bash
cd dealscout
python -m uvicorn backend.app.main:app --host 0.0.0.0 --port 8000 --reload
```
- Interactive API documentation (Swagger UI): `http://localhost:8000/docs`
- Prometheus Metrics endpoint: `http://localhost:8000/metrics`

### 3. Launch the Frontend Application
```bash
cd dealscout/frontend
npm install
npm run dev
```
- Open `http://localhost:5173` in your browser.

### 4. Run the Full Stack via Docker Compose
```bash
cd dealscout
docker compose up -d
```

---

## 🧪 Automated Testing

| Component | Test File | Verified Features |
|---|---|---|
| Ingestion & Kafka | `test_palier_a_e2e.py`, `test_kafka_producers.py` | Generator, connectors, envelope serialization, Bronze writer |
| Silver & Spark | `test_palier_b_silver.py`, `test_bronze_writer.py` | Entity dedup, ratio extraction, sentiment aggregation |
| Scoring Engine | `test_scoring_engine.py` | Min-max normalization, weighted scoring, risk/strength detection |
| Machine Learning | `test_ml_pipeline.py` | XGBoost training, inference, SHAP tree explainability |
| FastAPI Backend | `test_backend_api.py` | Health, companies, scoring, search, market-analysis, JWT auth |
| Daily Pipeline | `test_daily_pipeline.py` | End-to-end Airflow-compatible automated execution |

---

## 👤 Author

**Serrar Mohamed**  
[GitHub Profile](https://github.com/SRMOHAMED01) • [DealScout Repository](https://github.com/SRMOHAMED01/DealScout)
