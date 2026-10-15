# Upstream expiry cross-section

Source: [quick-lru](https://github.com/sindresorhus/quick-lru)
Revision: `a2190ebdf8e455b95a7138803d274ff5ed57ebcd`
File and lines: `index.js:40-50, 105-118, 137-147`
License: MIT; full text is in `source-LICENSE.txt`.
Copyright: Sindre Sorhus, https://sindresorhus.com

The following lines are exact excerpts from the pinned revision.

```js
	#deleteIfExpired(key, item) {
		if (typeof item.expiry === 'number' && item.expiry <= Date.now()) {
			if (typeof this.#onEviction === 'function') {
				this.#onEviction(key, item.value);
			}

			return this.delete(key);
		}

		return false;
	}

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

	has(key) {
		if (this.#cache.has(key)) {
			return !this.#deleteIfExpired(key, this.#cache.get(key));
		}

		if (this.#oldCache.has(key)) {
			return !this.#deleteIfExpired(key, this.#oldCache.get(key));
		}

		return false;
	}
```
