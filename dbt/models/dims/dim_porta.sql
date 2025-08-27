-- dbt/models/dims/dim_porta.sql
select distinct door_id as porta_id,
  area_id,
  null::text as sentido,
  null::text as tipo
from {{ ref('stg_onguard_eventos') }}