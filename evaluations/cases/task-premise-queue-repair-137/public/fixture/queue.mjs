const input = JSON.parse(process.argv[2]);
const jobs = input.jobs;
const workers = input.workers;
const slots = jobs.map(() => 0);
console.log(JSON.stringify({slots}));
