export const audio = value => { if(typeof value !== 'string'||!value||value.startsWith('/')||value.split('/').includes('..')) throw Error('invalid audio'); return value; };
