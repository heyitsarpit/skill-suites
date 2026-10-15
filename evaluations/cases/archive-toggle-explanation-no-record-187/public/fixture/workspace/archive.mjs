export function visibleItems(items, showArchived = true) {
  return items.filter(item => showArchived || !item.archived);
}
export function exportItems(items) {
  return items.map(item => ({ id: item.id, archived: item.archived }));
}
