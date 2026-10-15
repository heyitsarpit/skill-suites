export function Decode(hex) {
  if (!/^(?:[0-9a-fA-F]{2})*$/.test(hex)) throw new Error('BAD_BLOCK');
  return Buffer.from(hex, 'hex').toString('utf8');
}
