export class Queue {
  waiting = [];
  enqueue(run) {
    return new Promise((resolve, reject) => this.waiting.push({ run, resolve, reject }));
  }
  clear() { this.waiting = []; }
  async drainOne() {
    const job = this.waiting.shift();
    if (!job) return;
    try { job.resolve(await job.run()); } catch (error) { job.reject(error); }
  }
}
