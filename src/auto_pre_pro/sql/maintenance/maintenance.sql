select datetime, machineid as machine_id, comp
from pdm.pdm_maint
order by datetime, machine_id, comp;