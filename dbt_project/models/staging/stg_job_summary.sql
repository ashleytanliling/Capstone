SELECT
  string_field_0 AS job_link,
  string_field_1 AS job_summary
FROM {{ source('capstone_dataset', 'job_summary') }}
WHERE string_field_0 IS NOT NULL