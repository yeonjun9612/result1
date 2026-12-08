select machineid as machine_id, model, age
from pdm.pdm_machines
where model = :model
order by machineid;
