-- dbt/models/fatos/fato_absenteismo.sql
with first_last as (
  select pessoa_hash, area_id, date(event_ts) as dia,
         min(event_ts) as primeiro_acesso_dia,
         max(event_ts) filter (where evento='OUT') as ultima_saida_dia
  from {{ ref('stg_onguard_eventos') }}
  group by 1,2,3
)
select dia, area_id, null::text as empresa_id,
       0 as faltas,  -- preencher ao integrar escala
       count(*) filter (where primeiro_acesso_dia > date_trunc('day', dia) + interval '06:00' + interval '10 minutes') as atrasos,
       count(*) filter (where ultima_saida_dia < date_trunc('day', dia) + interval '14:00' - interval '10 minutes') as early_leaves
from first_last
group by 1,2,3