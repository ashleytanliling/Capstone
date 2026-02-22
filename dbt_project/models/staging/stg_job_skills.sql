SELECT
  JSON_EXTRACT_SCALAR(data, '$.job_link') AS job_link,
  JSON_EXTRACT_SCALAR(data, '$.job_skills') AS job_skills
FROM {{ source('capstone_dataset', 'job_skills') }}
WHERE JSON_EXTRACT_SCALAR(data, '$.job_link') IS NOT NULL
  AND JSON_EXTRACT_SCALAR(data, '$.job_skills') IS NOT NULL
