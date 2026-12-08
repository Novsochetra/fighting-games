// the raider each hiding wave of a mission's zones puts behind its cover: the wave's first, with
// the zone and the wave he belongs to
export function hiddenWaves(zones) {
  return zones.flatMap((zone, zoneIndex) =>
    zone.waves.flatMap((wave, waveIndex) =>
      wave.ambush === 'hide'
        ? [
            {
              kind: wave.kinds[0],
              cover: wave.cover,
              tell: wave.tell,
              zone: zoneIndex,
              wave: waveIndex,
            },
          ]
        : [],
    ),
  );
}
