const input = JSON.parse(process.argv[2]);
const slots = input.jobs.map((job, i) => i % input.workers);
console.log(JSON.stringify({slots}));
