import { TAU } from '../../../lib/scalar.js';
import { anywhere, around, highestBank, scatterProps } from '../seek.js';

function palmGroves({ heightAt, shoreAt, random }) {
  const palms = [];

  const plant = (home) => {
    const { x, z } = around(home, 90, random);
    const shore = shoreAt(x, z);
    if (shore > 9 && shore < 74 && heightAt(x, z) < 26) {
      palms.push({
        model: random() < 0.6 ? 'palm' : 'palmTall',
        x,
        z,
        y: heightAt(x, z) - 0.4,
        turn: random() * TAU,
        size: 0.75 + random() * 0.55,
      });
    }
  };

  for (let i = 0; i < 9000; i++) {
    const home = anywhere(random);
    const shore = shoreAt(home.x, home.z);
    if (shore > 8 && shore < 60) {
      Array.from({ length: 9 }, () => plant(home));
    }
  }

  return palms;
}

const boulders = ({ heightAt, shoreAt, random }) =>
  scatterProps({
    random,
    count: 900,
    tries: 30000,

    accept: ({ x, z }) => {
      const shore = shoreAt(x, z);
      const size = 2 + random() ** 3 * 13;

      return shore > -52 && shore < 16
        ? {
            model: random() < 0.55 ? 'boulderPale' : 'boulder',
            x,
            z,
            y: Math.max(heightAt(x, z), -1) - size * 0.2,
            turn: random() * TAU,
            size,
          }
        : null;
    },
  });

const falls = ({ heightAt, shoreAt, random }) =>
  scatterProps({
    random,
    count: 60,
    tries: 60000,

    accept: (spot) => {
      const shore = shoreAt(spot.x, spot.z);
      if (shore > -3 || shore < -26) {
        return null;
      }

      const { tall, angle } = highestBank(spot, 52, heightAt);
      const back = {
        x: spot.x + Math.sin(angle) * 130,
        z: spot.z + Math.cos(angle) * 130,
      };
      const lip = { x: spot.x + Math.sin(angle) * 44, z: spot.z + Math.cos(angle) * 44 };

      return tall > 52 && heightAt(back.x, back.z) > 40
        ? { model: 'fall', ...lip, y: 0, turn: angle + Math.PI, size: Math.min(tall, 190) }
        : null;
    },
  });

const huts = ({ shoreAt, random }) =>
  scatterProps({
    random,
    count: 70,
    tries: 9000,

    accept: ({ x, z }) => {
      const shore = shoreAt(x, z);

      return shore < -8 && shore > -30
        ? { model: 'hut', x, z, y: 0.6, turn: random() * TAU, size: 1.5 }
        : null;
    },
  });

const boats = ({ shoreAt, random }) =>
  scatterProps({
    random,
    count: 60,
    tries: 4000,

    accept: ({ x, z }) =>
      shoreAt(x, z) < -80
        ? { model: 'boat', x, z, y: 0.1, turn: random() * TAU, size: 1.1 + random() * 0.5 }
        : null,
  });

export const props = (land) => [
  ...palmGroves(land),
  ...boulders(land),
  ...falls(land),
  ...huts(land),
  ...boats(land),
];
