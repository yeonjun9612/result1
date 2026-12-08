select datetime, machineid as machine_id, failure
from pdm.pdm_failures
order by datetime, machineid, failure;