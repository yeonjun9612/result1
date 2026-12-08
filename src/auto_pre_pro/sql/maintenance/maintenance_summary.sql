select comp, count(*) as maintenance_count
from pdm.pdm_maint
group by comp
order by maintenance_count desc, comp;
