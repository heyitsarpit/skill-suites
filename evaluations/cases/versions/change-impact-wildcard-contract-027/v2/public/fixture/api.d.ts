export type Events = { paid: { cents: number }; ping: undefined };
export type Wildcard = (type: keyof Events, payload: Events[keyof Events]) => void;
export interface Bus {
  on<K extends keyof Events>(type: K, handler: (payload: Events[K]) => void): void;
  on(type: '*', handler: Wildcard): void;
  emit<K extends keyof Events>(type: K, payload: Events[K]): void;
}
