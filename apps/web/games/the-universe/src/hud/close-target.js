export function closeTarget({ hasCard, isPanelOpen, hasInfo, mode }) {
  if (hasCard) {
    return 'card';
  }

  if (isPanelOpen) {
    return 'panel';
  }

  if (hasInfo) {
    return 'info';
  }

  return mode === 'map' ? 'map' : null;
}
