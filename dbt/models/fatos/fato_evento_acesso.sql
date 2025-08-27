-- dbt/models/fatos/fato_evento_acesso.sql
select event_ts,
       d.person_sk,
       e.door_id as porta_id,
       e.area_id,
       e.evento,
       e.reason_code
from {{ ref('stg_onguard_eventos') }} e
left join {{ ref('dim_pessoa') }} d using(pessoa_hash)