function playThroughTheSilentSwitch(navigator) {
  try {
    if (navigator?.audioSession) {
      navigator.audioSession.type = 'playback';
    }
  } catch {
    // older WebKit has an audioSession that cannot be set; the sound still plays with the switch on
  }
}

export function openContext(window, build) {
  const Context = window.AudioContext || window.webkitAudioContext;

  if (!Context) {
    return null;
  }

  playThroughTheSilentSwitch(window.navigator);

  try {
    return build(new Context());
  } catch {
    // a browser out of audio hardware refuses a context: the game goes on in silence
    return null;
  }
}
