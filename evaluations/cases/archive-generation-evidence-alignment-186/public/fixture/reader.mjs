export function pageRequest(page, workers) {
  return workers[page % workers.length].fetch(page);
}
// Each worker is a separate process; generation pin lives in its local heap.
