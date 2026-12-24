export function closeTarget({ hasCard, isPanelOpen, mode }) {
  if (hasCard) {
    return 'card';
  }

  if (isPanelOpen) {
    return 'panel';
  }

  return mode === 'map' ? 'map' : null;
}
