export function assign(jobs, workers, idleTimeoutMs = 100) {
  return jobs.map((job, index) => Math.min(index, workers - 1));
}
