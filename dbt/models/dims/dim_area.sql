-- dbt/models/dims/dim_area.sql
select distinct
  area_id,
  null::text as planta,
  null::text as setor,
  null::text as criticidade
from {{ ref('stg_onguard_eventos') }}