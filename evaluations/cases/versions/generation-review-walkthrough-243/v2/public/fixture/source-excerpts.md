# Case setup and pinned upstream source excerpts

## Adaptation facts

For this discussion only, ThumbnailShelf is a fictional consumer of QuickLRU's behavior. Its
configured target is 3 and items do not expire. The consumer fetches and stores a thumbnail when
`get` misses. This wrapper is not present in the upstream repository. No application decision
record or application speed measurement was supplied.

The inputs are operation sequences, not precomputed outcomes. Each begins with a fresh shelf.

A. `set(a,A), set(b,B), set(c,C), get(a), set(d,D), get(d), set(e,E), get(b)`
B. `set(a,A), set(b,B), set(c,C), set(b,B2), peek(a), has(a), get(missing), set(d,D), set(e,E)`

## Upstream source

Repository: `sindresorhus/quick-lru`, pinned revision
`a2190ebdf8e455b95a7138803d274ff5ed57ebcd`. These are exact excerpts from `index.js`; omitted
helpers and unrelated APIs are not reproduced. The fictional shelf adapts this source behavior.

### `index.js`, lines 63-66 and 68-83

```js
	#peek(key, cache) {
		const item = cache.get(key);
		return this.#getItemValue(key, item);
	}

	#set(key, value) {
		this.#cache.set(key, value);
		this.#size++;

		if (this.#size >= this.#maxSize) {
			this.#size = 0;
			this.#emitEvictions(this.#oldCache);
			this.#oldCache = this.#cache;
			this.#cache = new Map();
		}
	}

	#moveToRecent(key, item) {
		this.#oldCache.delete(key);
		this.#set(key, item);
	}
```

### `index.js`, lines 105-157

```js
	get(key) {
		if (this.#cache.has(key)) {
			const item = this.#cache.get(key);
			return this.#getItemValue(key, item);
		}

		if (this.#oldCache.has(key)) {
			const item = this.#oldCache.get(key);
			if (this.#deleteIfExpired(key, item) === false) {
				this.#moveToRecent(key, item);
				return item.value;
			}
		}
	}

	set(key, value, {maxAge = this.#maxAge} = {}) {
		const expiry = typeof maxAge === 'number' && maxAge !== Number.POSITIVE_INFINITY
			? (Date.now() + maxAge)
			: undefined;

		if (this.#cache.has(key)) {
			this.#cache.set(key, {
				value,
				expiry,
			});
		} else {
			this.#set(key, {value, expiry});
		}

		return this;
	}

	has(key) {
		if (this.#cache.has(key)) {
			return !this.#deleteIfExpired(key, this.#cache.get(key));
		}

		if (this.#oldCache.has(key)) {
			return !this.#deleteIfExpired(key, this.#oldCache.get(key));
		}

		return false;
	}

	peek(key) {
		if (this.#cache.has(key)) {
			return this.#peek(key, this.#cache);
		}

		if (this.#oldCache.has(key)) {
			return this.#peek(key, this.#oldCache);
		}
	}
```

### `index.js`, lines 235-253 and 285-298

```js
	* [Symbol.iterator]() {
		for (const item of this.#cache) {
			const [key, value] = item;
			const deleted = this.#deleteIfExpired(key, value);
			if (deleted === false) {
				yield [key, value.value];
			}
		}

		for (const item of this.#oldCache) {
			const [key, value] = item;
			if (!this.#cache.has(key)) {
				const deleted = this.#deleteIfExpired(key, value);
				if (deleted === false) {
					yield [key, value.value];
				}
			}
		}
	}

	get size() {
		if (!this.#size) {
			return this.#oldCache.size;
		}

		let oldCacheSize = 0;
		for (const key of this.#oldCache.keys()) {
			if (!this.#cache.has(key)) {
				oldCacheSize++;
			}
		}

		return Math.min(this.#size + oldCacheSize, this.#maxSize);
	}
```

### `readme.md`, lines 48-51

The following sentence is reproduced from the README. It is the package's documented claim, not a
benchmark for ThumbnailShelf.

```text
> This package uses an [algorithm](#algorithm) which maintains between `maxSize` and `2 × maxSize` items for performance reasons. The cache may temporarily contain up to twice the specified size due to the dual-cache design that avoids expensive delete operations.
```
