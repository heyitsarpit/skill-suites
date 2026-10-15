import {newline} from './dialect.mjs';
const input = JSON.parse(process.argv[2]);
process.stdout.write(input.rows.map(row => row + newline).join(''));
