import {readFileSync,writeFileSync} from 'node:fs';
import {title} from './title.mjs';
import {audio} from './audio.mjs';
import {rooms} from './rooms.mjs';
const result={version:1,rooms:rooms(JSON.parse(readFileSync(process.argv[2],'utf8')),title,audio)};
writeFileSync(process.argv[3],JSON.stringify(result,null,2)+'\n');
