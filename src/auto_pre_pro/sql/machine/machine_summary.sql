select model, count(*) as machine_count
from pdm.pdm_machines
group by model
order by machine_count desc, model;