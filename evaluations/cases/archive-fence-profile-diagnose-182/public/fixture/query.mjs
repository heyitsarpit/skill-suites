import { readFileSync } from 'node:fs';
const data = JSON.parse(readFileSync(new URL('./captures.json', import.meta.url), 'utf8'));
const mode = process.argv[2];
let out;
if (mode === 'summary') {
  out = { timing_order: data.timings.map(x => x.id), records: data.timings,
    profiles: data.profiles.map(x => ({ id: x.id, revision: x.revision, format: x.format,
      range_ms: x.range_ms, samples: x.samples, sample_period_ms: x.sample_period_ms,
      completed_chunks: x.completed_chunks, manifest_consumed: x.manifest_consumed,
      errors: x.errors, digest: x.digest })) };
} else if (mode === 'cpu') {
  out = data.profiles.map(x => ({ id: x.id, revision: x.revision, path: x.path,
    cpu: x.cpu, symbols: x.symbols, critical_path_ms: x.critical_path_ms }));
} else if (mode === 'fences' || mode === 'writes') {
  const kind = mode === 'fences' ? 'fence' : 'write';
  out = data.profiles.map(x => {
    const events = x.events.filter(e => e.kind === kind);
    return { id: x.id, revision: x.revision, kind, count: events.length,
      total_ms: Number(events.reduce((sum, e) => sum + e.duration_ms, 0).toFixed(3)),
      duration_each_ms: [...new Set(events.map(e => e.duration_ms))],
      event_ids: events.map(e => e.event_id),
      after_chunks: events.map(e => e.after_chunk ?? e.chunk),
      wait_reasons: [...new Set(events.map(e => e.wait_reason).filter(Boolean))],
      acknowledged_chunks: events.reduce((sum, e) => sum + (e.acknowledged_chunks ?? 0), 0) };
  });
} else { throw new Error('Use summary, cpu, fences or writes'); }
process.stdout.write(JSON.stringify(out, null, 2) + '\n');
