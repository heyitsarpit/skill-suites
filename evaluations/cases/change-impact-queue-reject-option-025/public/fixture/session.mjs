// Independently authored evaluation fixture; MIT, copyright 2026 evaluation authors.
import {makeQueue} from './queue.mjs';
export function openSession() {
  const queue = makeQueue({slots: 1});
  return {enqueue: job => queue.submit(job), clear: () => queue.clear()};
}
