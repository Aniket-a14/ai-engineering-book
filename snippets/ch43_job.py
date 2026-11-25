from dataclasses import dataclass

@dataclass
class Job:
    job_id: str
    status: str

job = Job("j-104", "queued")
print(f"202 accepted job={job.job_id}")
print(f"status={job.status}")
print(f"poll=/jobs/{job.job_id}")
