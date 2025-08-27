-- dbt/models/staging/stg_pessoas.sql
-- (placeholder) Se existir fonte mestre de pessoas, modele aqui
select distinct pessoa_hash, person_id as person_sk
from raw_onguard_eventos