const TICK_GAP = 8;

export function gaugeReading({ situation, height, depth }) {
  if (situation === 'fly') {
    return { value: Math.max(0, height), name: 'm up' };
  }

  return { value: Math.max(0, depth), name: 'm deep' };
}

const inWords = (value) => (value < 10 ? value.toFixed(1) : String(Math.round(value)));

export function createLiftGauge(box) {
  const [ruler, value, name] = box.querySelector('#gauge').children;

  return {
    show({ situation, height, depth }) {
      box.hidden = situation !== 'fly' && situation !== 'swim';

      if (box.hidden) {
        return;
      }

      const reading = gaugeReading({ situation, height, depth });
      const slide = situation === 'fly' ? reading.value : -reading.value;
      value.textContent = inWords(reading.value);
      name.textContent = reading.name;
      ruler.style.setProperty('--slide', `${slide * TICK_GAP}px`);
    },
  };
}
