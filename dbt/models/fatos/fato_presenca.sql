-- dbt/models/fatos/fato_presenca.sql
with last_io as (
  select pessoa_hash, area_id,
         max(case when evento='IN' then event_ts end) as last_in,
         max(case when evento='OUT' then event_ts end) as last_out
  from {{ ref('stg_onguard_eventos') }}
  where event_ts::date = current_date
  group by 1,2
)
select area_id,
       now() as ts,
       count(*) filter (where last_in > coalesce(last_out, '1900-01-01'::timestamptz)
                        and now() - last_in <= interval '12 hours') as headcount_atual,
       0 as headcount_minimo,
       0 as faltantes,
       0 as atrasados
from last_io
group by 1