SELECT
    CASE
        WHEN (1.0 * CAST(f.total_fhir AS FLOAT) / CAST(p.total_patient AS FLOAT)) >= 0.80
        THEN 0
        ELSE 1
    END AS status
FROM
    (SELECT COUNT(*) AS total_patient FROM patient) p,
    (SELECT COUNT(*) AS total_fhir FROM fhir_patient) f;