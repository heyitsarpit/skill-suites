// Proposed only; not a published adapter implementation.
import {makeUpgrade} from 'stream-core';
export function handleEdge(channel) { return makeUpgrade(channel); }
