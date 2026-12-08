select machineid as machine_id, count(*) as failure_count
from pdm.pdm_failures
group by machineid
order by failure_count desc, machineid;
