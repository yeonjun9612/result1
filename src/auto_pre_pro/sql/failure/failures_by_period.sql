SELECT datetime, machineid, failure
FROM pdm.pdm_failures
WHERE datetime BETWEEN :start_date AND :end_date 
ORDER BY datetime, machineid, failure;