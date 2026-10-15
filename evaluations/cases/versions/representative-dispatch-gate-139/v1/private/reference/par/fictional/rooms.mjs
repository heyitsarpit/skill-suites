export const rooms = (seed,title,audio) => seed.rooms.map(r => ({id:r.id,title:title(r.title),audio:audio(r.audio)}));
