SELECT count(*)
FROM patient
WHERE birth_date IS NULL
   OR birth_date = ''
   OR birth_date NOT LIKE '____-__-__'
   OR date(birth_date) IS NULL;