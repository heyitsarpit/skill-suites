// Independently authored proposal sketch; not copied upstream code.
// Missing ownership and admission implementation are deliberate design inputs.
export type Job<T> = () => T | PromiseLike<T>;
export type Schedule = (callback: () => void) => void;
export interface QueueSketch {
  submit<T>(job: Job<T>): Promise<T>;
  observe(): Readonly<{active: number; pending: number}>;
}
export function invoke<T>(job: Job<T>): Promise<T> {
  return Promise.resolve().then(job);
}
// The caller may adopt invoke(job)'s result immediately.
// Admission must independently retain its reservation until that result settles.
