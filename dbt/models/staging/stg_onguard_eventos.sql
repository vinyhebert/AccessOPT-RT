-- dbt/models/staging/stg_onguard_eventos.sql
select
  event_ts,
  pessoa_hash,
  person_id,
  door_id,
  area_id,
  upper(evento) as evento,
  reason_code
from raw_onguard_events