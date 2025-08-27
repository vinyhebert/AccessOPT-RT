# AccessOps RT — Reckitt (MVP)

MVP batch‑first para extrair eventos do **Lenel OnGuard**, modelar no **Postgres via dbt**, visualizar no **Metabase** e emitir **alertas** via Airflow.

## Stack (local)
- **Postgres** (silver/gold + fonte do Metabase)
- **MinIO** (bronze Parquet em `s3://accessops/bronze/...`)
- **Airflow** (DAGs D‑1, pré‑turno e digest 10h)
- **Metabase** (3 painéis)
- **(Opcional)** Kafka + Spark Structured Streaming

## Pré‑requisitos
- Docker + Docker Compose
- `make` (opcional)

## Setup rápido
```bash
# 1) Copie variáveis e ajuste credenciais
cp infra/.env.example .env
# 2) Ajuste parâmetros em config/config.yml
# 3) Suba a stack
docker compose -f infra/docker-compose.yml up -d
# 4) Inicialize Metabase (primeiro acesso web guiado)
#    URL: http://localhost:3000
# 5) Airflow UI: http://localhost:8080 (user/pwd: airflow/airflow)