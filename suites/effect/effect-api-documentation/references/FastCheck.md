# `FastCheck`

Source: [Effect v4 `FastCheck` API](https://www.effect.website/docs/v4/api/effect/testing/FastCheck). `FastCheck` is imported from `effect/testing` and re-exports the `fast-check` package.

`FastCheck` exposes property-based generators and assertions so pure laws and boundary cases can be tested across many generated inputs.

## API index

1. [FastCheck.FastCheck](#fastcheckfastcheck)

### Additional known APIs (not expanded)

`property`, `assert`, `check`, `integer`, `float`, `boolean`, `string`, `array`, `tuple`, `record`, `oneof`, `constant`

### [FastCheck.FastCheck](https://github.com/Effect-TS/effect-smol/blob/3a1128c7684e04d34d9f541f77adaac38a513056/packages/effect/src/testing/FastCheck.ts#L89)

Re-exports `fast-check` for property-based tests that generate many inputs and shrink failures to small counterexamples.

```ts
const property = FastCheck.property(
  FastCheck.array(FastCheck.integer()),
  (values) => values.slice().reverse().reverse().join() === values.join(),
);
FastCheck.assert(property);
```
