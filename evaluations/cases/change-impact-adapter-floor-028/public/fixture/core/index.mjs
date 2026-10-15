export function send(body) { return {status: 200, body}; }
export function makeUpgrade(channel) { return {status: 101, channel}; }
