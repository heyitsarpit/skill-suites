export function assign(jobs, workers, idleTimeoutMs = 100) {
  return jobs.map((job, index) => index % workers);
}
