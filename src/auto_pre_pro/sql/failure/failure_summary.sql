select failure, count(*) as failure_count
from pdm.pdm_failures
group by failure
order by failure_count desc, failure;
