select 
    m.machineid as machine_id,
    m.model,
    m.age,
    f.datetime,
    f.failure
from pdm.pdm_machines as m
inner join pdm.pdm_failures as f
    on m.machineid = f.machineid
order by m.machineid, f.datetime, f.failure;
