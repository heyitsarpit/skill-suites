// Pseudocode; operations inside locked sections are atomic.
join(token, load):
  locked: if active.has(token): return awaitResult(active.get(token))
  locked: ticket = reserve(token)
  result = load()
  publish(ticket, result)
  locked: active.remove(token)
  return result

forgetSaved(token):
  savedValues.remove(token)
