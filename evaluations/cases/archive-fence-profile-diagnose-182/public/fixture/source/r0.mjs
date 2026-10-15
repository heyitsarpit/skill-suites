// Original synthetic revision r0; source specimen, never executed by this packet.
export async function exportArchive(chunks, writer, encode) {
  for (const chunk of chunks) {
    const bytes = encode(chunk);
    await writer.append(bytes);
    await writer.fence();
  }
  return await writer.finalManifest();
}
