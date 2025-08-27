-- dbt/models/fatos/fato_churn_mensal.sql
select date_trunc('month', event_ts) as mes,
       null::text as empresa_id,
       0 as novos,
       0 as desativados,
       0.0 as churn_rate,
       null::interval as onboarding_lt_med
from {{ ref('stg_onguard_eventos') }}
where false