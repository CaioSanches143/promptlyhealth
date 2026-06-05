SELECT count(*)
FROM patient
WHERE email IS NULL
   OR email = ''
   OR email NOT LIKE '%@%'
   OR email NOT LIKE '%.%';