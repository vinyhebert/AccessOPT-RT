-- dbt/models/dims/dim_pessoa.sql
select
  row_number() over(order by pessoa_hash) as person_sk,
  pessoa_hash,
  null::text as empresa_id,
  null::text as cargo,
  true as ativo_flag,
  null::date as data_admissao,
  null::date as data_desligamento
from (
  select distinct pessoa_hash from {{ ref('stg_onguard_eventos') }}
) s