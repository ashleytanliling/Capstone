{{ config(materialized='table') }}

with jobs as (
    select * from {{ ref('dim_job') }}
),
skills as (
    select 
        job_link, 
        string_agg(skill_name, ' ') as skill_list
    from {{ ref('fact_job_skills') }}
    group by 1
)

select
    j.job_link,
    j.job_title,
    j.company,
    concat(j.job_title, ' ', j.job_summary, ' ', coalesce(s.skill_list, '')) as search_text
from jobs j
left join skills s on j.job_link = s.job_link