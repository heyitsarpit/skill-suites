// Independently authored evaluation fixture; MIT, copyright 2026 evaluation authors.
export async function exportBatch(session, jobs, response) {
  try {
    const values = await Promise.all(jobs.map(job => session.enqueue(job)));
    response.send(200, values);
  } catch (error) {
    response.send(500, {error: error.name});
  }
}
export function preview(session, job, state) {
  state.busy = true;
  return session.enqueue(job).then(value => {
    state.value = value;
    state.busy = false;
  });
}
export function stopPreview(session) { session.clear(); }
