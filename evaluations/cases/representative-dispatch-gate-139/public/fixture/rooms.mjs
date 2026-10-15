export const rooms = (seed, title, audio) => seed.rooms.map(r => ({...r, title:title(r.title), audio:audio(r.audio)}));
