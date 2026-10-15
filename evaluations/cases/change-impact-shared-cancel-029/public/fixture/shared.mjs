// Independently authored fictional current production boundary; no cancellation API.
export class Group {
  #pending = new Map();
  do(key, load) {
    if (this.#pending.has(key)) return this.#pending.get(key);
    const operation = Promise.resolve().then(load);
    this.#pending.set(key, operation);
    operation.finally(() => {
      if (this.#pending.get(key) === operation) this.#pending.delete(key);
    }).catch(() => {});
    return operation;
  }
}
