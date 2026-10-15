# p-limit `index.js` excerpt

Source: [sindresorhus/p-limit](https://github.com/sindresorhus/p-limit), revision
`a8a6fbec4e0e866d6d779b10889bb4f5567e70eb`. Exact source lines 32–48 and 77–89 are
reproduced under the MIT license; see [`../SOURCE-LICENSE.txt`](../SOURCE-LICENSE.txt).
Copyright (c) Sindre Sorhus <sindresorhus@gmail.com>.

`index.js` lines 32–48:

```js
	const run = async (function_, resolve, arguments_) => {
		// Execute the function and capture the result promise
		const result = (async () => function_(...arguments_))();

		// Resolve immediately with the promise (don't wait for completion)
		resolve(result);

		// Wait for the function to complete (success or failure)
		// We catch errors here to prevent unhandled rejections,
		// but the original promise rejection is preserved for the caller
		try {
			await result;
		} catch {}

		// Decrement active count and process next queued function
		next();
	};
```

`index.js` lines 77–89:

```js
		clearQueue: {
			value() {
				if (!rejectOnClear) {
					queue.clear();
					return;
				}

				const abortError = AbortSignal.abort().reason;

				while (queue.size > 0) {
					queue.dequeue().reject(abortError);
				}
			},
```
