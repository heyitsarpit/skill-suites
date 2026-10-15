export const flush = Symbol('flush');
export type EventMap = {
  saved: { id: string };
  heartbeat: undefined;
  [flush]: { count: number };
};
export type EventRecord = {
  [K in keyof EventMap]: { key: K; payload: EventMap[K] }
}[keyof EventMap];
