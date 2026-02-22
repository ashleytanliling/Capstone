{{ config(materialized='table') }}

with raw_skills as (
    select 
        job_link,
        -- Assuming job_skills is a string like "Python, SQL, AWS"
        -- We split by comma and unnest into individual rows
        trim(skill) as skill_name
    from {{ ref('stg_job_skills') }},
    unnest(split(job_skills, ',')) as skill
)

select * 
from raw_skills
where skill_name != ''