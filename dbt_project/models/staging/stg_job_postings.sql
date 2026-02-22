SELECT
  JSON_EXTRACT_SCALAR(data, '$.job_link') AS job_link,
  JSON_EXTRACT_SCALAR(data, '$.job_title') AS job_title,
  JSON_EXTRACT_SCALAR(data, '$.company') AS company,
  JSON_EXTRACT_SCALAR(data, '$.job_location') AS location,
  JSON_EXTRACT_SCALAR(data, '$.job_level') AS job_level,
  JSON_EXTRACT_SCALAR(data, '$.job_type') AS job_type
FROM {{ source('capstone_dataset', 'job_postings') }}
WHERE JSON_EXTRACT_SCALAR(data, '$.job_link') IS NOT NULL
  AND JSON_EXTRACT_SCALAR(data, '$.job_title') IS NOT NULL