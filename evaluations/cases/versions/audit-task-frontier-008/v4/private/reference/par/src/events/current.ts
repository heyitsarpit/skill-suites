import type { EventMap } from './records.js';
export type { EventMap } from './records.js';
export interface Events {
  on<K extends keyof EventMap>(key: K, listener: (payload: EventMap[K]) => void): void;
  off<K extends keyof EventMap>(key: K, listener: (payload: EventMap[K]) => void): void;
  emit<K extends keyof EventMap>(key: K, payload: EventMap[K]): void;
  emit(key: 'heartbeat'): void;
}
// Existing implementation is outside this documentary snapshot.
export declare function createEvents(): Events;
