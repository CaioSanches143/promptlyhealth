INSERT INTO fhir_patient (
    id,
    full_name,
    birth_date,
    gender,
    address,
    telecom,
    marital_status,
    insurance_number,
    nationality
)
SELECT
    lower(
      hex(
        randomblob(
          length(first_name || last_name || birth_date || gender || email)
        )
      )
    ) AS id,
    first_name || ' ' || last_name AS full_name,
    birth_date,
    gender,
    address,
    json_object(
        'phone', phone_number,
        'email', email
    ) AS telecom,
    marital_status,
    insurance_number,
    nationality
FROM patient
WHERE     
    birth_date IS NOT NULL
    AND birth_date != ''
    AND date(birth_date) IS NOT NULL
    AND email IS NOT NULL
    AND email != ''
    AND email LIKE '%@%'
    AND email LIKE '%.%';


