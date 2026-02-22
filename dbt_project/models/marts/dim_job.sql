{{ config(materialized='table') }}

with postings as (
    select * from {{ ref('stg_job_postings') }}
),
summaries as (
    select * from {{ ref('stg_job_summary') }}
)

select
    p.job_link,
    p.job_title,
    p.company,
    p.location,
    p.job_level,
    p.job_type,
    s.job_summary
from postings p
left join summaries s on p.job_link = s.job_link
