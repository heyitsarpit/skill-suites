import {assign} from './assignment.mjs';

const input = JSON.parse(process.argv[2]);
console.log(JSON.stringify({slots: assign(input.jobs, input.workers,
  input.idleTimeoutMs)}));
