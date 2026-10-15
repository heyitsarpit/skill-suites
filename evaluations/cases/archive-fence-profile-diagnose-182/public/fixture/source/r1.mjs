// Original synthetic revision r1; source specimen, never executed by this packet.
export async function exportArchive(chunks, writer, encode) {
  let pending = 0;
  for (const chunk of chunks) {
    const bytes = encode(chunk);
    await writer.append(bytes);
    if (++pending === 10) { await writer.fence(); pending = 0; }
  }
  if (pending) await writer.fence();
  return await writer.finalManifest();
}
