export async function collect(queue, run) {
  try { return { value: await queue.enqueue(run) }; }
  catch (error) { return { cancelled: error.message }; }
}
