import { Group } from './shared.mjs';
const requests = new Group();
const payments = new Group();
export function lookup(key, load, signal) {
  // Current API ignores signal; cancellation is a proposed extension.
  return requests.do(key, load);
}
export function settlePayment(key, commit) {
  // No request signal or request Group crosses this payment boundary.
  return payments.do(key, commit);
}
