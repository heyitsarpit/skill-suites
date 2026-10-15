export class Queue {
  waiting = [];
  enqueue(run) {
    return new Promise((resolve, reject) => this.waiting.push({ run, resolve, reject }));
  }
  clear(reason = new Error("queue cleared")) {
    const removed = this.waiting;
    this.waiting = [];
    for (const job of removed) job.reject(reason);
  }
  async drainOne() {
    const job = this.waiting.shift();
    if (!job) return;
    try { job.resolve(await job.run()); } catch (error) { job.reject(error); }
  }
}
